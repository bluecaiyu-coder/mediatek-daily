#!/usr/bin/env python3
"""聯發科(2454) 每日因子日報 + 次日走勢機率預測

流程：
1. 下載價格資料(yfinance)與三大法人買賣超(TWSE T86，累積成本地快取)
2. 計算技術/國際市場特徵，用「滾動式樣本外回測」誠實回報歷史命中率
3. 以最近 N 日資料訓練，輸出次一交易日 漲/盤整/跌 機率
4. 抓新聞標題做關鍵字情緒(僅供參考，無歷史可回測，不進模型)
5. 輸出 26 項因子表 reports/YYYY-MM-DD.md，並可推播 Telegram

用法：python mediatek_daily.py [--backfill 250]
"""
import argparse
import difflib
import json
import re
import datetime as dt
import os
import time
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd
import requests
import yfinance as yf
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# ----------------------------- 設定 -----------------------------
CODE = "2454"
FLAT_BAND = 0.005          # 漲跌幅 ±0.5% 以內視為盤整
TRAIN_WINDOW = 500         # 訓練視窗(交易日)
TEST_STEP = 20             # 回測每次往前滾動天數
MIN_INST_ROWS = 250        # 法人快取至少累積這麼多天才納入模型
UA = {"User-Agent": "Mozilla/5.0 (mediatek-daily)"}
TZ_TW = dt.timezone(dt.timedelta(hours=8))

TW = {"mtk": "2454.TW", "tsmc": "2330.TW", "twii": "^TWII",
      "novatek": "3034.TW", "realtek": "2379.TW"}
OVERSEAS = {"sp500": "^GSPC", "nasdaq": "^IXIC", "dow": "^DJI", "sox": "^SOX",
            "vix": "^VIX", "wti": "CL=F", "brent": "BZ=F", "dxy": "DX-Y.NYB",
            "us10y": "^TNX", "usdtwd": "TWD=X", "qcom": "QCOM", "avgo": "AVGO", "googl": "GOOGL",
            "nq": "NQ=F"}

NEWS_QUERIES = {
    "ukraine": "烏克蘭 俄羅斯 戰爭 停火",
    "iran": "美國 伊朗 衝突 中東",
    "uschina": "美中 晶片 管制 關稅",
    "fed": "聯準會 利率 降息 升息",
    "analyst": "聯發科 外資 目標價 評等",
    "revenue": "聯發科 營收 法說會 財測",
    "demand": "智慧型手機 出貨 AI 邊緣 晶片 需求",
    "g_tw": ("Google TPU 聯發科", "zh", 7),
    "g_en": ("Google TPU MediaTek", "en", 7),
    "g_ai": ("Alphabet Google AI chip TPU capex", "en", 7),
}
POS = ["停火", "和談", "談判", "降息", "上修", "調升", "買進", "看好", "創高", "利多",
       "大漲", "突破", "緩和", "達成協議", "優於預期", "強勁", "回溫", "增持", "樂觀"]
NEG = ["升級", "攻擊", "轟炸", "制裁", "禁令", "管制", "升息", "下修", "調降", "賣出",
       "看壞", "重挫", "大跌", "衝突", "封鎖", "利空", "衰退", "不如預期", "警告", "加徵", "關稅"]


POS_EN = ["surge", "beat", "record", "partnership", "win", "deal", "expand", "order", "growth",
          "boost", "raise", "upgrade", "strong", "launch", "ramp", "demand"]
NEG_EN = ["delay", "cut", "ban", "probe", "lawsuit", "downgrade", "miss", "slump", "shortage",
          "cancel", "antitrust", "fall", "weak", "halt", "concern"]
NEWS_ITEMS = {}

# ----------------------------- 工具函式 -----------------------------
def pc(x):
    return "n/a" if x is None or pd.isna(x) else f"{x * 100:+.2f}%"


def cls(r, band=FLAT_BAND):
    return "up" if r > band else "down" if r < -band else "flat"


BAND_K = 0.25  # 盤整門檻＝近 20 日日波動的 0.25 倍，且不低於 ±0.5%(約讓盤整佔 16～20% 的交易日)


def adaptive_band(c):
    sd = c.pct_change().rolling(20, min_periods=10).std()
    return (sd * BAND_K).clip(lower=FLAT_BAND).fillna(FLAT_BAND)


def _row_band(row):
    try:
        b = float(row["band"])
        return b if b > 0 else FLAT_BAND
    except Exception:
        return FLAT_BAND


def clip_int(x):
    return int(np.clip(round(x), -10, 10))


def avg(*xs):
    xs = [x for x in xs if x is not None]
    return clip_int(np.mean(xs)) if xs else None


def zs(col, sign=1):
    """以最近一個值相對近 250 日標準差，轉成 -2~+2 分。"""
    s = col.dropna()
    if len(s) < 30:
        return None
    sd = s.tail(250).std()
    if not sd or pd.isna(sd):
        return None
    return clip_int(sign * s.iloc[-1] / sd * 5)


def rsi(c, n=14):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))


def align_prior(series, idx):
    """對每個台股交易日 t，取『日期嚴格早於 t』的最新海外資料(避免偷看未來)。"""
    s = series.dropna()
    left = pd.DataFrame({"date": pd.to_datetime(idx).astype("datetime64[ns]")})
    right = pd.DataFrame({"date": pd.to_datetime(s.index).astype("datetime64[ns]"),
                          "v": s.values})
    m = pd.merge_asof(left, right, on="date", direction="backward",
                      allow_exact_matches=False)
    return pd.Series(m["v"].values, index=idx)


def align_level(series, idx, cutoffs):
    """對每個台股交易日，取『下一個台股交易日之前』最新的海外收盤價(嚴格早於 cutoff)。"""
    s_ = series.dropna()
    left = pd.DataFrame({"date": pd.to_datetime(cutoffs).astype("datetime64[ns]")})
    right = pd.DataFrame({"date": pd.to_datetime(s_.index).astype("datetime64[ns]"), "v": s_.values})
    m = pd.merge_asof(left, right, on="date", direction="backward", allow_exact_matches=False)
    return pd.Series(m["v"].values, index=idx)


def _session(ts):
    e = ts.tz_convert("America/New_York")
    lm = e.hour * 60 + e.minute
    return "盤中" if 570 <= lm < 960 else "盤前" if 240 <= lm < 570 else "盤後" if 960 <= lm < 1200 else "休市"


def fetch_afterhours(tk):
    """美股正規盤收盤價與最新盤後(含盤前)價，來源 yfinance 1 分鐘資料(prepost)。"""
    h = yf.Ticker(tk).history(period="5d", interval="1m", prepost=True)
    if h is None or h.empty:
        return None
    et = h.index.tz_convert("America/New_York")
    mins = np.asarray(et.hour * 60 + et.minute)
    reg = h[(mins >= 570) & (mins < 960)]  # 09:30~16:00 ET
    if reg.empty:
        return None
    reg_close, last_px = float(reg["Close"].iloc[-1]), float(h["Close"].iloc[-1])
    return {"reg_close": reg_close, "last": last_px, "move": last_px / reg_close - 1,
            "reg_date": reg.index[-1].tz_convert("America/New_York").date(),
            "ts": h.index[-1].tz_convert(TZ_TW), "session": _session(h.index[-1])}


# ----------------------------- 資料下載 -----------------------------
def download():
    tk = {**TW, **OVERSEAS}
    raw = yf.download(list(tk.values()), period="5y", auto_adjust=True,
                      progress=False, group_by="column", threads=True)
    inv = {v: k for k, v in tk.items()}

    def field(name):
        df = raw[name].copy()
        df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
        return df.rename(columns=inv)

    return field("Close"), field("High"), field("Low"), field("Volume")


# ----------------------------- 三大法人 (TWSE T86) -----------------------------
def _find(fields, exact, contains=()):
    for i, f in enumerate(fields):
        if f.strip() == exact:
            return i
    for i, f in enumerate(fields):
        if all(k in f for k in contains):
            return i
    return None


def _num(x):
    return int(str(x).replace(",", "").strip())


def fetch_t86(d):
    r = requests.get("https://www.twse.com.tw/rwd/zh/fund/T86",
                     params={"date": d.strftime("%Y%m%d"), "selectType": "ALL",
                             "response": "json"}, headers=UA, timeout=30)
    j = r.json()
    if j.get("stat") != "OK":
        print(f"[warn] TWSE T86 {d.date()} stat={j.get('stat')!r}")
        return None
    fl = j["fields"]
    i_f = _find(fl, "外陸資買賣超股數(不含外資自營商)", ("外", "買賣超"))
    i_t = _find(fl, "投信買賣超股數", ("投信", "買賣超"))
    i_d = _find(fl, "自營商買賣超股數", ("自營商", "買賣超"))
    for row in j["data"]:
        if row[0].strip() == CODE:
            return {"foreign": _num(row[i_f]), "trust": _num(row[i_t]),
                    "dealer": _num(row[i_d])}
    print(f"[warn] TWSE T86 {d.date()} 找不到代號 {CODE}")
    return None


def fetch_finmind(start):
    """FinMind 公開 API：一次取得個股三大法人買賣超(單位：股)。"""
    r = requests.get("https://api.finmindtrade.com/api/v4/data",
                     params={"dataset": "TaiwanStockInstitutionalInvestorsBuySell",
                             "data_id": CODE, "start_date": start},
                     headers=UA, timeout=60)
    j = r.json()
    if j.get("status") != 200 or not j.get("data"):
        print(f"[warn] FinMind status={j.get('status')} msg={j.get('msg')}")
        return None
    df = pd.DataFrame(j["data"])
    df["net"] = df["buy"] - df["sell"]
    m = {"Foreign_Investor": "foreign", "Investment_Trust": "trust",
         "Dealer_self": "dealer", "Dealer_Hedging": "dealer"}
    df["k"] = df["name"].map(m)
    df = df.dropna(subset=["k"])
    if df.empty:
        print(f"[warn] FinMind 名稱未對應，實際名稱：{sorted(set(j['data'][0:1] and [x['name'] for x in j['data']]))}")
        return None
    out = df.pivot_table(index="date", columns="k", values="net", aggfunc="sum")
    out.index = pd.to_datetime(out.index)
    return out.reindex(columns=["foreign", "trust", "dealer"])


def update_inst_cache(trading_dates, backfill):
    path = "data/inst_flow.csv"
    cache = (pd.read_csv(path, index_col=0, parse_dates=True)
             if os.path.exists(path) else
             pd.DataFrame(columns=["foreign", "trust", "dealer"]))
    cache.index = pd.to_datetime(cache.index)
    lookback = max(60, backfill, 1300 if len(cache) < 1000 else 0)
    want = [d for d in trading_dates[-lookback:] if d not in cache.index]
    if want:
        fm = None
        try:
            fm = fetch_finmind(min(want).strftime("%Y-%m-%d"))
        except Exception as e:
            print(f"[warn] FinMind 失敗: {e}")
        if fm is not None:
            cache = pd.concat([cache, fm[~fm.index.isin(cache.index)]])
            print(f"[info] FinMind 取得 {len(fm)} 天法人資料")
        else:  # 備援：證交所逐日抓，連續失敗 3 次就放棄
            fails = 0
            for d in list(reversed(want))[:20]:
                try:
                    row = fetch_t86(d)
                except Exception as e:
                    print(f"[warn] T86 {d.date()} 例外: {e}")
                    row = None
                if row:
                    cache.loc[d] = row
                    fails = 0
                else:
                    fails += 1
                    if fails >= 3:
                        break
                time.sleep(3)
    cache = cache.sort_index()
    cache.index.name = "date"
    cache.to_csv(path)
    print(f"[info] 法人快取共 {len(cache)} 天")
    return cache


FINMIND = "https://api.finmindtrade.com/api/v4/data"


def fetch_finmind_raw(dataset, start):
    r = requests.get(FINMIND, params={"dataset": dataset, "data_id": CODE,
                                      "start_date": start}, headers=UA, timeout=60)
    j = r.json()
    if j.get("status") != 200 or not j.get("data"):
        print(f"[warn] FinMind {dataset} status={j.get('status')} msg={j.get('msg')}")
        return None
    df = pd.DataFrame(j["data"])
    df["date"] = pd.to_datetime(df["date"])
    return df.set_index("date").sort_index()


def update_chip_extra(asof):
    """外資持股比例(%)、融資餘額(張)、融券餘額(張)，快取於 data/chip_extra.csv。"""
    path = "data/chip_extra.csv"
    cols = ["foreign_ratio", "margin_bal", "short_bal"]
    cache = (pd.read_csv(path, index_col=0, parse_dates=True)
             if os.path.exists(path) else pd.DataFrame(columns=cols))
    cache.index = pd.to_datetime(cache.index)
    cache = cache.reindex(columns=cols).astype(float)
    start = ((asof - pd.Timedelta(days=1900)) if len(cache) < 1000
             else (cache.index.max() - pd.Timedelta(days=7))).strftime("%Y-%m-%d")
    plan = (("TaiwanStockShareholding", {"foreign_ratio": "ForeignInvestmentSharesRatio"}),
            ("TaiwanStockMarginPurchaseShortSale",
             {"margin_bal": "MarginPurchaseTodayBalance",
              "short_bal": "ShortSaleTodayBalance"}))
    parts = {}
    for ds, mapping in plan:
        try:
            raw = fetch_finmind_raw(ds, start)
        except Exception as e:
            print(f"[warn] FinMind {ds} 失敗: {e}")
            continue
        if raw is None:
            continue
        for name, src in mapping.items():
            if src in raw.columns:
                parts[name] = pd.to_numeric(raw[src], errors="coerce")
            else:
                print(f"[warn] {ds} 缺欄位 {src}，實際欄位：{list(raw.columns)}")
    if parts:
        new = pd.DataFrame(parts)
        new = new[~new.index.duplicated(keep="last")]
        cache = new.combine_first(cache)
    cache = cache.reindex(columns=cols).sort_index()
    cache.index.name = "date"
    cache.to_csv(path)
    print(f"[info] 籌碼補充快取共 {len(cache)} 天")
    return cache


# ----------------------------- 新聞情緒 (粗略) -----------------------------
def news_score(query, lang="zh", days=2):
    from email.utils import parsedate_to_datetime
    loc = ({"hl": "zh-TW", "gl": "TW", "ceid": "TW:zh-Hant"} if lang == "zh"
           else {"hl": "en-US", "gl": "US", "ceid": "US:en"})
    r = requests.get("https://news.google.com/rss/search",
                     params={"q": f"{query} when:{days}d", **loc}, headers=UA, timeout=30)
    items = ET.fromstring(r.content).findall(".//item")
    heat = len(items)  # 新聞熱度：期間內相關報導則數
    pos, neg = (POS, NEG) if lang == "zh" else (POS_EN, NEG_EN)
    rows = []
    for it in items:
        t = (it.findtext("title") or "").strip()
        try:
            d = parsedate_to_datetime(it.findtext("pubDate")).strftime("%m/%d")
        except Exception:
            d = ""
        rows.append((d, t, (it.findtext("link") or "").strip()))
    if not rows:
        return None, [], 0, []
    net = [sum(w in t.lower() for w in pos) - sum(w in t.lower() for w in neg) for _, t, _ in rows[:30]]
    amp = 0.5 + 0.5 * min(heat, 40) / 40  # 熱度越高，情緒分數放大越多
    return clip_int(np.mean(net) * 6 * amp), [f"{t}（{d}）" for d, t, _ in rows[:3]], heat, rows


# ----------------------------- 特徵工程 -----------------------------
def build_features(close, high, low, vol):
    idx = close["mtk"].dropna().index
    c, h, l, v = (close["mtk"].loc[idx], high["mtk"].loc[idx],
                  low["mtk"].loc[idx], vol["mtk"].loc[idx])
    f = pd.DataFrame(index=idx)
    f["ret1"], f["ret5"], f["ret20"] = c.pct_change(), c.pct_change(5), c.pct_change(20)
    for n in (5, 20, 60):
        f[f"ma{n}_gap"] = c / c.rolling(n).mean() - 1
    f["rsi14"] = rsi(c)
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    f["macd_hist"] = (macd - macd.ewm(span=9, adjust=False).mean()) / c
    rsv = (c - l.rolling(9).min()) / (h.rolling(9).max() - l.rolling(9).min()) * 100
    k = rsv.ewm(alpha=1 / 3, adjust=False).mean()
    f["kd_k"], f["kd_diff"] = k, k - k.ewm(alpha=1 / 3, adjust=False).mean()
    m20, s20 = c.rolling(20).mean(), c.rolling(20).std()
    f["bb_pos"] = (c - m20) / (2 * s20)
    f["vol_ratio"] = v / v.rolling(20).mean()
    f["range_pos"] = (c - l.rolling(20).min()) / (h.rolling(20).max() - l.rolling(20).min())

    # 台股同日資料(台股收盤後已知)
    for key in ("tsmc", "twii", "novatek", "realtek"):
        r = close[key].dropna().pct_change()
        f[f"{key}_ret"] = r.reindex(idx).fillna(0)
    # 海外資料：每個台股交易日 r，取下一個台股開盤前最新的美股收盤(涵蓋兩日間所有美股交易日)
    today = pd.Timestamp(dt.datetime.now(TZ_TW).date())
    cuts = list(idx[1:]) + [max(today, idx[-1] + pd.Timedelta(days=1))]

    def lvl(key):
        return align_level(close[key], idx, cuts)

    for key in ("sp500", "nasdaq", "dow", "sox", "qcom", "avgo",
                "wti", "brent", "dxy", "usdtwd", "googl"):
        f[f"{key}_ret"] = lvl(key).pct_change().fillna(0)
    v_ = lvl("vix")
    f["vix"], f["vix_chg"] = v_, v_.pct_change()
    f["us10y_chg"] = lvl("us10y").diff()

    f["nxt"] = c.pct_change().shift(-1)
    return f, c


# ----------------------------- 模型與回測 -----------------------------
def make_model():
    return make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=2000))


def proba(m, X):
    p = m.predict_proba(X)
    full = np.zeros((len(X), 3))
    full[:, m.classes_.astype(int)] = p
    return full


def walk_forward(data, cols, window):
    X, y = data[cols], data["y"].values
    rows = []
    for s in range(window, len(data), TEST_STEP):
        e = min(s + TEST_STEP, len(data))
        m = make_model().fit(X.iloc[s - window:s], y[s - window:s])
        p = proba(m, X.iloc[s:e])
        base = np.bincount(y[s - window:s], minlength=3).argmax()
        for k in range(e - s):
            rows.append((y[s + k], p[k].argmax(), p[k][2] > p[k][0], base))
    r = pd.DataFrame(rows, columns=["y", "pred", "up_side", "base"])
    nf = r[r.y != 1]
    return {
        "n": len(r),
        "acc": float((r.y == r.pred).mean()),
        "base_acc": float((r.y == r.base).mean()),
        "n_dir": len(nf),
        "dir_acc": float(((nf.y == 2) == nf.up_side).mean()) if len(nf) else float("nan"),
        "always_up": float((nf.y == 2).mean()) if len(nf) else float("nan"),
    }


FEAT_ZH = dict(x.split("=") for x in (
    "ret1=當日漲跌;ret5=5日漲跌;ret20=20日漲跌;ma5_gap=5日均線乖離;ma20_gap=20日均線乖離;ma60_gap=60日均線乖離;"
    "rsi14=RSI;macd_hist=MACD柱;kd_k=KD-K值;kd_diff=K減D;bb_pos=布林位置;vol_ratio=量比;range_pos=20日區間位置;"
    "tsmc_ret=台積電;twii_ret=加權指數;novatek_ret=聯詠;realtek_ret=瑞昱;sp500_ret=S&P500;nasdaq_ret=那斯達克;"
    "dow_ret=道瓊;sox_ret=費半;qcom_ret=高通;avgo_ret=博通;wti_ret=WTI油價;brent_ret=布蘭特油價;dxy_ret=美元指數;"
    "usdtwd_ret=美元兌台幣;googl_ret=Google股價;vix=VIX水準;vix_chg=VIX變化;us10y_chg=美債殖利率變化;"
    "foreign_5d=外資5日買賣超;trust_5d=投信5日買賣超;dealer_5d=自營商5日買賣超;"
    "foreign_ratio_chg5=外資持股比例變化;margin_chg5=融資餘額變化;short_chg5=融券餘額變化").split(";"))
MODEL_DRIVERS = {}
FACTOR_CONTRIB = {}
FACTOR_FEATS = {
    "外資近5日買賣超(聯發科)": ["foreign_5d"], "投信近5日買賣超(聯發科)": ["trust_5d"],
    "自營商近5日買賣超(聯發科)": ["dealer_5d"], "外資持股比例變化": ["foreign_ratio_chg5"],
    "融資融券餘額變化": ["margin_chg5", "short_chg5"], "成交量/20日均量": ["vol_ratio"],
    "相對5/20/60日均線": ["ma5_gap", "ma20_gap", "ma60_gap"], "RSI(14)": ["rsi14"],
    "KD與MACD": ["kd_k", "kd_diff", "macd_hist"], "布林通道位置": ["bb_pos"], "20日支撐/壓力位置": ["range_pos"],
    "美股四大指數(前一美股日)": ["dow_ret", "sp500_ret", "nasdaq_ret"], "VIX恐慌指數": ["vix", "vix_chg"],
    "美元指數/美債10年": ["dxy_ret", "us10y_chg"], "美元兌新台幣": ["usdtwd_ret"],
    "費半與台積電": ["sox_ret", "tsmc_ret"], "高通/博通/聯詠/瑞昱": ["qcom_ret", "avgo_ret", "novatek_ret", "realtek_ret"],
    "Google(GOOGL)正規盤收盤漲跌": ["googl_ret"], "國際油價(WTI/布蘭特)": ["wti_ret", "brent_ret"]}


def lean_label(p):
    d = float(p[2] - p[0])
    return ("明顯偏多" if d >= .20 else "略偏多" if d >= .08 else "方向不明" if d > -.08
            else "略偏空" if d > -.20 else "明顯偏空"), d

SCEN = {}
LIVE_QUOTES = []
LIVE_ADJ = []
STD_PRED = {}
RUN = {"mode": "scheduled", "label": "排程模式"}


def price_scenarios(data, window, p, px):
    """各情境價位 = 目前價位 × (1 + 訓練期該類別的平均次日報酬)；機率加權為期望值。"""
    d = data.tail(window)
    m = [float(d.loc[d["y"] == k, "nxt"].mean()) if (d["y"] == k).any() else 0.0 for k in (0, 1, 2)]
    er = float(np.dot(p, m))
    return {"rets": m, "px": [px * (1 + r) for r in m], "exp_r": er, "exp_px": px * (1 + er), "base": px}



def model_drivers(model, x_live, feat_cols, k=5):
    """各特徵對『上漲 vs 下跌』對數勝算的貢獻 = (係數差) × (標準化後數值)。"""
    sc_, lr = model.named_steps["standardscaler"], model.named_steps["logisticregression"]
    cl_ = list(lr.classes_.astype(int))
    if 0 not in cl_ or 2 not in cl_:
        return {}
    w = lr.coef_[cl_.index(2)] - lr.coef_[cl_.index(0)]
    con = pd.Series(w * (x_live.values[0] - sc_.mean_) / sc_.scale_, index=feat_cols).sort_values()
    fmt = lambda ser: [(FEAT_ZH.get(n, n), float(v)) for n, v in ser.items()]
    b = float(lr.intercept_[cl_.index(2)] - lr.intercept_[cl_.index(0)])
    return {"up": fmt(con.tail(k)[::-1]), "down": fmt(con.head(k)), "base": b,
            "contrib": con.to_dict(), "total": float(b + con.sum())}


def apply_live_quotes(x_live, quotes, close, f, googl_reg, data, feat_cols):
    """即時版：把最新盤後/盤中價換算成『收盤前價→最新價』的完整報酬，套進即時預測列。"""
    x2, adj = x_live.copy(), []
    for q in quotes:
        key = {"GOOGL": "googl", "AVGO": "avgo", "QCOM": "qcom"}.get(q["tk"])
        if not key or f"{key}_ret" not in x2.columns:
            continue
        gd_ = close[key].dropna()
        if not len(gd_) or q["reg_date"] != gd_.index[-1].date():
            continue
        reg_ = googl_reg if key == "googl" else float(f[f"{key}_ret"].iloc[-1])
        new_ = (1 + reg_) * (1 + q["move"]) - 1
        x2[f"{key}_ret"] = new_
        adj.append(f"{q['name']} {pc(reg_)}→{pc(new_)}")
    x2 = x2.clip(lower=data[feat_cols].quantile(0.005), upper=data[feat_cols].quantile(0.995), axis=1)
    return x2, adj


# ----------------------------- 方案比對：即時版 vs 標準版 vs 排程版 -----------------------------
LIVE_LOG = "data/predictions_live.csv"
MIN_COMPARE_DAYS = 10
COMPARE = {}


def update_live_log(c, asof, p_live, p_std, run_ts, write, band=FLAT_BAND):
    """記錄即時版每次預測(同時存當下的標準版機率)；隔天自動填入實際漲跌。"""
    cols = ["run_ts", "asof", "pl_down", "pl_flat", "pl_up", "ps_down", "ps_flat", "ps_up", "actual", "band"]
    df = (pd.read_csv(LIVE_LOG, dtype=object) if os.path.exists(LIVE_LOG)
          else pd.DataFrame(columns=cols))
    df = df.reindex(columns=cols)
    nxt = c.pct_change().shift(-1)
    recent = set(c.index[-10:])
    for i, row in df.iterrows():
        if pd.isna(row["actual"]) or row["actual"] == "" or pd.Timestamp(row["asof"]) in recent:
            d = pd.Timestamp(row["asof"])
            if d in nxt.index and pd.notna(nxt[d]):
                df.at[i, "actual"] = cls(nxt[d], _row_band(row))
    if write:
        df.loc[len(df)] = [run_ts, asof, *[f"{x:.4f}" for x in p_live], *[f"{x:.4f}" for x in p_std], np.nan, f"{band:.5f}"]
    if len(df):
        df.to_csv(LIVE_LOG, index=False)


def _metrics(P, y):
    nf = y != 1
    return {"n": len(y), "n_dir": int(nf.sum()),
            "dir_acc": float(((P[nf, 2] > P[nf, 0]) == (y[nf] == 2)).mean()) if nf.any() else float("nan"),
            "acc3": float((P.argmax(1) == y).mean()),
            "logloss": float(-np.log(np.clip(P[np.arange(len(y)), y], 1e-6, 1)).mean())}


def _sign_test_p(k, n):
    from math import comb
    return min(1.0, 2 * sum(comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n) if n else 1.0


def compare_methods():
    """主比較：即時版(B) vs 同一時點的標準版(C)，兩者來自同一次執行，只差有沒有套用即時資料。
    附帶：排程版(A)，僅在同一資料日有排程預測時才有。每個資料日只取最後一次即時執行。"""
    out = {"n": 0, "pending": 0, "ready": False}
    if not os.path.exists(LIVE_LOG):
        return out
    lv = pd.read_csv(LIVE_LOG, dtype=object)
    out["pending"] = int(lv["actual"].isna().sum())
    ok = lv.dropna(subset=["actual"]).copy()
    if ok.empty:
        return out
    nruns = len(ok)
    num = ["pl_down", "pl_flat", "pl_up", "ps_down", "ps_flat", "ps_up"]
    ok[num] = ok[num].astype(float)  # 同一資料日若執行多次，機率取平均，以「資料日」為獨立單位
    ok = ok.groupby("asof", as_index=False).agg({**{k_: "mean" for k_ in num}, "actual": "first"})
    y = ok["actual"].map({"down": 0, "flat": 1, "up": 2}).to_numpy()
    B = ok[["pl_down", "pl_flat", "pl_up"]].astype(float).to_numpy()
    C = ok[["ps_down", "ps_flat", "ps_up"]].astype(float).to_numpy()
    out.update(n=len(ok), runs=nruns, ready=len(ok) >= MIN_COMPARE_DAYS, B=_metrics(B, y), C=_metrics(C, y))
    nf = y != 1
    db, dc = B[:, 2] > B[:, 0], C[:, 2] > C[:, 0]
    dis = nf & (db != dc)
    bw = int((dis & (db == (y == 2))).sum())
    out.update(disagree=int(dis.sum()), B_wins=bw, C_wins=int(dis.sum()) - bw,
               p=_sign_test_p(bw, int(dis.sum())))
    if os.path.exists("data/predictions.csv"):
        sch = pd.read_csv("data/predictions.csv", dtype=object).dropna(subset=["actual"])
        m = sch.merge(ok[["asof"]], on="asof")
        if len(m):
            ya = m["actual"].map({"down": 0, "flat": 1, "up": 2}).to_numpy()
            out["A"] = _metrics(m[["p_down", "p_flat", "p_up"]].astype(float).to_numpy(), ya)
    return out


def compare_verdict(c_):
    if c_["disagree"] < 5:
        return "即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。"
    if c_["p"] < 0.10:
        better = "即時版" if c_["B_wins"] > c_["C_wins"] else "標準版"
        return f"初步傾向「{better}」較佳（符號檢定 p={c_['p']:.2f}），但樣本仍小，建議累積更多天數再下結論。"
    return f"差異在隨機波動範圍內（符號檢定 p={c_['p']:.2f}），目前無法判斷哪個方案較準。"


_CMP_ROWS = (("B", "即時版（套用即時資料）"), ("C", "標準版（同一次執行，不含即時資料）"), ("A", "排程版（僅計同日有排程預測者）"))


def compare_lines():
    c_ = COMPARE
    if not c_:
        return []
    L_ = ["", "## 方案比對：即時版 vs 標準版",
          f"- 已累積可比對交易日：**{c_['n']}/{MIN_COMPARE_DAYS}**（共 {c_.get('runs', 0)} 次即時執行，同一天多次取機率平均；待驗證 {c_['pending']} 筆）"]
    if not c_["ready"]:
        return L_ + [f"- 滿 {MIN_COMPARE_DAYS} 個交易日後顯示初步比對。任何時間手動執行都會被記錄。"]
    L_ += ["", "| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |", "|---|---|---|---|---|"]
    for k, nm in _CMP_ROWS:
        if k in c_:
            m_ = c_[k]
            L_.append(f"| {nm} | {m_['n']} | {m_['dir_acc']*100:.0f}% | {m_['acc3']*100:.0f}% | {m_['logloss']:.3f} |")
    return L_ + [f"- 即時版與標準版方向判斷不同的天數：{c_['disagree']}（即時版對 {c_['B_wins']}／標準版對 {c_['C_wins']}）",
                 f"- {compare_verdict(c_)}", "- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。"]


def compare_card():
    c_ = COMPARE
    if not c_:
        return ""
    pct = min(c_["n"] / MIN_COMPARE_DAYS, 1) * 100
    h = ('<div class="card"><h2>方案比對：即時版 vs 標準版</h2>'
         f'<div class="sub">已累積可比對交易日 <b>{c_["n"]}/{MIN_COMPARE_DAYS}</b>（共 {c_.get("runs", 0)} 次執行，同一天多次取平均；待驗證 {c_["pending"]} 筆）</div>'
         f'<div class="bar" style="margin:8px 0"><span style="width:{pct:.0f}%;background:var(--up)"></span></div>')
    if not c_["ready"]:
        return h + f'<p class="note">滿 {MIN_COMPARE_DAYS} 個交易日後顯示初步比對。任何時間手動執行都會被記錄。</p></div>'
    rows = "".join(
        f'<tr><td>{nm}</td><td>{c_[k]["n"]}</td><td>{c_[k]["dir_acc"] * 100:.0f}%</td><td>{c_[k]["acc3"] * 100:.0f}%</td><td>{c_[k]["logloss"]:.3f}</td></tr>'
        for k, nm in _CMP_ROWS if k in c_)
    return (h + '<div class="tw"><table><tr><th>方案</th><th>天數</th><th>方向命中率</th><th>三分類命中率</th><th>平均對數損失（低=好）</th></tr>'
            + rows + '</table></div>'
            + f'<p class="note">方向判斷不同的天數：{c_["disagree"]}（即時版對 {c_["B_wins"]}／標準版對 {c_["C_wins"]}）。{_e(compare_verdict(c_))}'
              '<br>標準版與即時版來自同一次執行，只差有沒有套用即時資料，所以能單獨看出即時資料的效果。樣本很小，僅供初步參考。</p></div>')


def wilson(k, n, z=1.96):
    from math import sqrt
    if not n:
        return float("nan"), float("nan")
    ph, d = k / n, 1 + z * z / n
    c_, a_ = ph + z * z / (2 * n), z * sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))
    return (c_ - a_) / d, (c_ + a_) / d


US_WARN = ("⚠ 模型此時看不到隔夜美股：美股四大指數與費半的特徵都是 0，代表自台股上次收盤以來沒有新的美股交易日（台股已收盤、美股尚未開盤），"
           "或美股資料缺漏。這份判斷可靠度明顯偏低；目前的實盤紀錄顯示，納入前一晚美股收盤的預測表現較好（樣本仍小）。建議在台灣時間約 05:30 到開盤前更新。")


def strength_tag(net):
    return ' <span class="bd">弱訊號・低信度，僅供參考</span>' if .08 <= abs(net) < .20 else ""


def hit_groups(path="data/predictions.csv"):
    """有明確方向的判斷，依機率差分成強(≥20 個百分點)、弱(8～20)兩組的命中次數。"""
    ks = ms = kw = mw = 0
    if os.path.exists(path):
        for _, r in pd.read_csv(path, dtype=object).dropna(subset=["actual"]).iterrows():
            _, gap = lean_label(np.array([float(r["p_down"]), float(r["p_flat"]), float(r["p_up"])]))
            if r["actual"] == "flat" or abs(gap) < .08:
                continue
            ok_ = int((gap > 0) == (r["actual"] == "up"))
            if abs(gap) >= .20:
                ms += 1
                ks += ok_
            else:
                mw += 1
                kw += ok_
    return ks, ms, kw, mw


def group_text(g):
    def f_(k, m):
        if not m:
            return "尚無資料"
        lo, hi = wilson(k, m)
        return f"{k}/{m} 次命中（{k / m:.0%}，95% 區間 {lo:.0%}–{hi:.0%}）"
    return f"強訊號（機率差≥20 個百分點）{f_(g[0], g[1])}；弱訊號（8～20 個百分點）{f_(g[2], g[3])}。"


def hit_summary(path="data/predictions.csv"):
    """實盤命中率摘要：只把『有明確方向』的判斷算進方向命中，並附 95% 信賴區間。"""
    if not os.path.exists(path):
        return ""
    df = pd.read_csv(path, dtype=object).dropna(subset=["actual"])
    if df.empty:
        return "尚無已驗證的預測。"
    k = m = hit3 = 0
    for _, r in df.iterrows():
        _, gap = lean_label(np.array([float(r["p_down"]), float(r["p_flat"]), float(r["p_up"])]))
        hit3 += int(r["pred"] == r["actual"])
        if abs(gap) >= .08 and r["actual"] != "flat":
            m += 1
            k += int((gap > 0) == (r["actual"] == "up"))
    n = len(df)
    s_ = f"已驗證 {n} 天；三分類命中 {hit3}/{n}（{hit3 / n:.0%}，純猜約 33%）。"
    if m:
        lo, hi = wilson(k, m)
        s_ += (f"有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 {m} 次，命中 {k} 次"
               f"（{k / m:.0%}，95% 信賴區間 {lo:.0%}–{hi:.0%}；純猜約 50%）。")
    else:
        s_ += "目前沒有符合條件的明確方向判斷。"
    return s_ + group_text(hit_groups(path)) + "樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。"


def cluster_news(items, thr=0.65):
    """相似標題歸為同一事件(字元相似度，非語意判斷)。"""
    cl = []
    for d, t, l in items:
        core, _, src = t.rpartition(" - ")
        core, src = (core, src) if core else (t, "")
        n = re.sub(r"[\W_]+", "", core.lower())
        for c_ in cl:
            if difflib.SequenceMatcher(None, n, c_["n"]).ratio() >= thr or (len(n) > 8 and (n in c_["n"] or c_["n"] in n)):
                c_["items"].append((d, t, l))
                c_["srcs"].add(src)
                break
        else:
            cl.append({"title": core, "n": n, "srcs": {src}, "items": [(d, t, l)]})
    return sorted(cl, key=lambda c_: -len(c_["items"]))


def news_card():
    rows = []
    for k, lab in NEWS_LABEL.items():
        its = NEWS_ITEMS.get(k) or []
        if its:
            rows.append(f"<tr><td>{_e(lab)}</td><td>{len(its)}</td><td>{len(cluster_news(its))}</td></tr>")
    if not rows:
        return ""
    return ('<div class="card"><h2>新聞議題總覽</h2><div class="tw"><table><tr><th>議題</th><th>報導則數</th><th>歸併後事件數</th></tr>'
            + "".join(rows) + '</table></div><p class="note">相似標題歸為同一事件，完整清單見 <a href="news.html">新聞總覽頁</a>。</p></div>')


def render_news_html(now):
    body = []
    for k, lab in NEWS_LABEL.items():
        its = NEWS_ITEMS.get(k) or []
        cl = cluster_news(its)
        lis = []
        for c_ in cl:
            d0, t0, l0 = c_["items"][0]
            more = "".join(f'<li><a href="{_e(l)}" target="_blank" rel="noopener">{_e(t)}</a> <span class="sub">{_e(d)}</span></li>'
                           for d, t, l in c_["items"][1:])
            det = (f'<details><summary class="sub">另 {len(c_["items"]) - 1} 篇相似報導</summary><ul>{more}</ul></details>'
                   if len(c_["items"]) > 1 else "")
            lis.append(f'<li><a href="{_e(l0)}" target="_blank" rel="noopener">{_e(c_["title"])}</a> <span class="bd">×{len(c_["items"])}</span> '
                       f'<span class="sub">{_e(d0)}｜{_e("、".join(sorted(x for x in c_["srcs"] if x)))}</span>{det}</li>')
        body.append(f'<div class="card"><h2>{_e(lab)}　<span class="sub">{len(its)} 則報導 → {len(cl)} 個事件</span></h2>'
                    + (f'<ul style="padding-left:18px;line-height:1.8">{"".join(lis)}</ul>' if lis else '<div class="sub">無資料</div>') + "</div>")
    return (f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>新聞總覽</title>{FONTS}<style>{CSS}</style></head><body><div class="wrap"><div class="top"><div><h1>新聞總覽（依議題歸併）</h1>'
            f'<div class="sub">更新 {_e(now)}（台北）｜ <a href="index.html">排程版</a> · <a href="live.html">即時版</a> · <a href="news.html">新聞總覽</a></div></div></div>'
            f'<div class="warn">相似標題以字元相似度歸為同一事件，不是語意判斷，可能漏併或誤併。範圍：每個議題 Google News 近 2 日'
            f'（Google／TPU 類近 7 日），單一關鍵字最多回傳約 100 則，超出者不會列出。</div>{"".join(body)}</div></body></html>')


MTK_NEWS = {}
_MTK_KW = ("聯發科", "發哥", "2454", "mediatek")


def fetch_mtk_news_today(now_tw):
    """即時版：列出台北時間『今日』發布、標題含聯發科的報導，相似標題歸併為同一事件。"""
    from email.utils import parsedate_to_datetime
    rows = []
    for q, loc in (("聯發科 OR 2454", {"hl": "zh-TW", "gl": "TW", "ceid": "TW:zh-Hant"}),
                   ("MediaTek", {"hl": "en-US", "gl": "US", "ceid": "US:en"})):
        try:
            r = requests.get("https://news.google.com/rss/search", params={"q": q + " when:2d", **loc}, headers=UA, timeout=30)
            for it in ET.fromstring(r.content).findall(".//item"):
                t = (it.findtext("title") or "").strip()
                if not any(k in t.lower() for k in _MTK_KW):
                    continue
                try:
                    ts = parsedate_to_datetime(it.findtext("pubDate")).astimezone(TZ_TW)
                except Exception:
                    continue
                rows.append((ts, t, (it.findtext("link") or "").strip()))
        except Exception as e:
            print(f"[warn] 聯發科新聞 {q}: {e}")
    seen_ = set()  # 同一則報導可能同時出現在中、英文搜尋結果，依連結去重
    rows = [x for x in rows if not (x[2] in seen_ or seen_.add(x[2]))]
    rows.sort(key=lambda x: x[0], reverse=True)
    today = now_tw.date()
    day = [x for x in rows if x[0].date() == today]
    label = f"今日 {today:%m/%d}"
    if not day:
        day = [x for x in rows if x[0] >= now_tw - dt.timedelta(hours=24)]
        label = "近 24 小時（今日尚無相符報導）"
    items = [(f"{ts:%m/%d %H:%M}", t, l) for ts, t, l in day]
    cl = cluster_news(items)
    cl.sort(key=lambda c_: c_["items"][0][0], reverse=True)
    return {"label": label, "clusters": cl, "total": len(items)}


_MTK_NOTE = "僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。"


def mtk_news_card():
    n = MTK_NEWS
    if not n:
        return ""
    lis = []
    for c_ in n["clusters"]:
        d0, t0, l0 = c_["items"][0]
        more = "".join(f'<li><a href="{_e(l)}" target="_blank" rel="noopener">{_e(t)}</a> <span class="sub">{_e(d)}</span></li>'
                       for d, t, l in c_["items"][1:])
        det = (f'<details><summary class="sub">另 {len(c_["items"]) - 1} 篇相似報導</summary><ul>{more}</ul></details>'
               if len(c_["items"]) > 1 else "")
        lis.append(f'<li><span class="sub">{_e(d0)}</span> <a href="{_e(l0)}" target="_blank" rel="noopener">{_e(c_["title"])}</a> '
                   f'<span class="bd">×{len(c_["items"])}</span> <span class="sub">{_e("、".join(sorted(x for x in c_["srcs"] if x)))}</span>{det}</li>')
    body = (f'<ul style="padding-left:18px;line-height:1.8">{"".join(lis)}</ul>' if lis else '<div class="sub">目前沒有相符的報導</div>')
    return (f'<div class="card"><h2>聯發科新聞：{_e(n["label"])}　<span class="sub">{n["total"]} 則報導 → {len(n["clusters"])} 個事件</span></h2>'
            f'{body}<p class="note">{_e(_MTK_NOTE)}</p></div>')


def mtk_news_lines():
    n = MTK_NEWS
    if not n:
        return []
    L_ = ["", f"## 聯發科新聞：{n['label']}（{n['total']} 則報導 → {len(n['clusters'])} 個事件）"]
    for c_ in n["clusters"]:
        d0, t0, l0 = c_["items"][0]
        srcs = "、".join(sorted(x for x in c_["srcs"] if x))
        L_.append(f"- {d0} {c_['title']}" + (f"（×{len(c_['items'])}：{srcs}）" if len(c_["items"]) > 1 else f"（{srcs}）") + f" {l0}")
    if not n["clusters"]:
        L_.append("- 目前沒有相符的報導")
    return L_ + [f"- 註：{_MTK_NOTE}"]


def hit_numbers(path="data/predictions.csv"):
    if not os.path.exists(path):
        return 0, 0, float("nan"), float("nan")
    df = pd.read_csv(path, dtype=object).dropna(subset=["actual"])
    k = m = 0
    for _, r in df.iterrows():
        _, gap = lean_label(np.array([float(r["p_down"]), float(r["p_flat"]), float(r["p_up"])]))
        if abs(gap) >= .08 and r["actual"] != "flat":
            m += 1
            k += int((gap > 0) == (r["actual"] == "up"))
    lo, hi = wilson(k, m)
    return k, m, lo, hi


def build_advice(p, composite, bt, F):
    """依規則整理『買進／賣出情境說明』。這是資訊整理，不是投資建議。"""
    lab, net = lean_label(p)
    side = 1 if net >= .08 else -1 if net <= -.08 else 0
    reasons, extreme, c_ = [], False, CTX.get("c")
    reasons.append(f"模型機率：上漲 {p[2]*100:.0f}%／盤整 {p[1]*100:.0f}%／下跌 {p[0]*100:.0f}%，上漲減下跌為 {net*100:+.0f} 個百分點，判斷為「{lab}」。")
    us_stale = bool(CTX.get("us_stale"))
    if us_stale:
        reasons.insert(0, US_WARN)
    if MODEL_DRIVERS.get("up") is not None:
        up_ = "、".join(f"{n}（{v:+.2f}）" for n, v in MODEL_DRIVERS["up"][:3])
        dn_ = "、".join(f"{n}（{v:+.2f}）" for n, v in MODEL_DRIVERS["down"][:3])
        reasons.append(f"模型的主要依據：推高上漲機率的是 {up_}；壓低的是 {dn_}。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。")
    if c_ is not None and len(c_) > 30:
        r_ = c_.pct_change().dropna()
        r1, r5 = float(r_.iloc[-1]), float(c_.iloc[-1] / c_.iloc[-6] - 1)
        w_ = c_.tail(20)
        pos = float((c_.iloc[-1] - w_.min()) / ((w_.max() - w_.min()) or 1))
        v20, v250 = float(r_.tail(20).std()), float(r_.tail(250).std())
        extreme = abs(r1) >= .06 or abs(r5) >= .12 or (v250 > 0 and v20 >= 1.8 * v250)
        reasons.append(f"價格面：收盤 {c_.iloc[-1]:.1f}，單日 {r1*100:+.2f}%、近 5 日 {r5*100:+.1f}%，位於近 20 日高低區間的 {pos*100:.0f}% 處；近 20 日日波動 {v20*100:.1f}%，約為近一年平均的 {v20/v250:.1f} 倍" + ("，屬於波動異常放大的行情。" if extreme else "。"))
    chip_ = [f"{x[2]}：{x[3]}" for x in F if x[2].startswith(("外資近5日", "三大法人合計")) and x[3] != "n/a"]
    if chip_:
        reasons.append("籌碼面：" + "；".join(chip_) + "。")
    reasons.append(f"規則化因子加權均分為 {composite:+.1f}（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。")
    k, m, lo, hi = hit_numbers()
    rel = []
    if bt:
        rel.append(f"回測方向命中 {bt['dir_acc']*100:.0f}%（永遠猜漲 {bt['always_up']*100:.0f}%）")
    if m:
        rel.append(f"實盤有明確方向的判斷 {k}/{m} 次命中（{k/m:.0%}，95% 區間 {lo:.0%}–{hi:.0%}）")
    level = "低" if (m < 30 or not lo > .5 or extreme or us_stale) else "中"
    reasons.append("可靠度：" + "；".join(rel) + f"。實盤區間尚未明確高於 50%，所以判斷的可信度為「{level}」" + ("，且目前行情波動異常，可信度再打折。" if extreme else "。"))
    reasons.append("歷史分組：" + group_text(hit_groups()) + ("今天屬於弱訊號區間，歷史上這個區間的表現較差。" if .08 <= abs(net) < .20
                   else "今天屬於強訊號區間。" if abs(net) >= .20 else "今天方向不明。"))
    reasons.append("模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。")
    stance = ("訊號偏向「買進」方，但強度與可靠度有限" if side > 0 else "訊號偏向「賣出」方，但強度與可靠度有限" if side < 0
              else "訊號不明，偏向「觀望」")
    if .08 <= abs(net) < .20:
        stance += "（弱訊號，歷史上此區間命中偏低）"
    if side < 0:
        flat_t = "模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。"
        hold_t = "可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。"
    elif side > 0:
        flat_t = "訊號偏多但可信度有限。若想進場，常見的做法是分批、先決定停損位置與部位上限，不追價、不一次重壓。"
        hold_t = "可以持續持有觀察，並預先決定出場條件（例如跌破某個價位或基本面轉變），不要因為單日偏多就加碼到超出原本的風險上限。"
    else:
        flat_t = "模型沒有明確優勢，通常不是追價或重壓的時點，觀望是常見選擇。"
        hold_t = "維持原部位並確認自己的停損停利條件即可，沒有足夠理由因為這一天的預測而大幅調整。"
    inval = ["開盤後走勢與預測相反，且成交量明顯放大", "美股費半或台指期夜盤方向與預測相反", "法說會、財測、客戶訂單、出口管制等重大消息出現", "大盤出現單日異常波動或連續漲跌停"]
    return {"lab": lab, "net": net, "stance": stance, "level": level, "reasons": reasons, "flat": flat_t, "hold": hold_t, "inval": inval}


_ADV_NOTE = "本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。"


def advice_card(a):
    li = "".join(f"<li>{_e(x)}</li>" for x in a["reasons"])
    iv = "".join(f"<li>{_e(x)}</li>" for x in a["inval"])
    return (f'<div class="card adv"><h2>今日操作參考：買進／賣出情境說明</h2><div class="verdict">{_e(a["stance"])}</div>'
            f'<div class="sub">模型判斷「{_e(a["lab"])}」｜訊號可靠度「{_e(a["level"])}」</div><h3>完整理由</h3><ol>{li}</ol>'
            f'<div class="cols"><div><h3>目前空手</h3><p>{_e(a["flat"])}</p></div><div><h3>已經持有</h3><p>{_e(a["hold"])}</p></div></div>'
            f'<h3>出現這些情況，這個判斷就可能失效</h3><ul>{iv}</ul><p class="note">{_e(_ADV_NOTE)}</p></div>')


def advice_lines(a):
    return (["", "## 今日操作參考：買進／賣出情境說明", f"- **{a['stance']}**（模型判斷「{a['lab']}」，訊號可靠度「{a['level']}」）", "- 完整理由："]
            + [f"  {i}. {x}" for i, x in enumerate(a["reasons"], 1)]
            + [f"- 目前空手：{a['flat']}", f"- 已經持有：{a['hold']}", "- 出現這些情況，這個判斷就可能失效：" + "；".join(a["inval"]), f"- 註：{_ADV_NOTE}"])


# ----------------------------- 自上次執行以來的變化 -----------------------------
SNAP_PATH = "data/last_run.json"
DELTA = {}
NEWS_LABEL = {"ukraine": "烏俄", "iran": "美伊", "uschina": "美中", "fed": "聯準會", "analyst": "外資評等",
              "revenue": "營收法說", "demand": "產業需求", "g_tw": "Google TPU(中)", "g_en": "Google TPU(英)", "g_ai": "Alphabet AI"}
_MODE_ZH = {"scheduled": "排程版", "live": "即時版"}


def load_snapshot():
    try:
        with open(SNAP_PATH, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def build_snapshot(asof, p, F, run_ts):
    return {"run_ts": run_ts, "mode": RUN["mode"], "asof": asof, "p": [float(x) for x in p],
            "scores": {x[2]: x[4] for x in F if x[4] is not None},
            "heads": {k: [t for _, t, _ in v] for k, v in NEWS_ITEMS.items()},
            "quotes": {q["tk"]: q["move"] for q in LIVE_QUOTES}}


def build_delta(prev, cur):
    if not prev:
        return {}
    ch = sorted([(n, prev["scores"][n], v) for n, v in cur["scores"].items()
                 if n in prev["scores"] and abs(v - prev["scores"][n]) >= 2], key=lambda x: -abs(x[2] - x[1]))[:6]
    heads = []
    for k, items in NEWS_ITEMS.items():
        seen = set(prev.get("heads", {}).get(k, []))
        heads += [(NEWS_LABEL.get(k, k), d, t, l) for d, t, l in items if t not in seen]
    qs = [(q["name"], prev["quotes"][q["tk"]], q["move"]) for q in LIVE_QUOTES if q["tk"] in prev.get("quotes", {})]
    return {"prev_ts": prev["run_ts"], "prev_mode": _MODE_ZH.get(prev.get("mode"), ""),
            "same_asof": prev.get("asof") == cur["asof"], "p_prev": prev["p"], "p_cur": cur["p"],
            "changes": ch, "new_heads": heads[:10], "quotes": qs}


_NOTE_NEWS = "新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。"


def _pp(d):
    pc_ = lambda x: f"{x * 100:.0f}%"
    return (f"上漲 {pc_(d['p_prev'][2])}→{pc_(d['p_cur'][2])}（{(d['p_cur'][2] - d['p_prev'][2]) * 100:+.0f} 個百分點）／"
            f"盤整 {pc_(d['p_prev'][1])}→{pc_(d['p_cur'][1])}／下跌 {pc_(d['p_prev'][0])}→{pc_(d['p_cur'][0])}"
            + ("" if d["same_asof"] else "　※資料日已不同(新交易日)"))


def delta_lines():
    d = DELTA
    if not d:
        return []
    L_ = ["", f"## 自上次執行以來的變化（{d['prev_mode']}，{d['prev_ts']}）", f"- 預測機率：{_pp(d)}"]
    if d["changes"]:
        L_.append("- 規則分數變動較大：" + "、".join(f"{n} {a:+d}→{b:+d}" for n, a, b in d["changes"]))
    if d["quotes"]:
        L_.append("- 即時行情漲跌：" + "、".join(f"{n} {a*100:+.2f}%→{b*100:+.2f}%" for n, a, b in d["quotes"]))
    if d["new_heads"]:
        L_.append("- 新出現的新聞標題：")
        L_ += [f"  - [{lb}] {t}（{dd}）" for lb, dd, t, _ in d["new_heads"]]
    return L_ + [f"- 註：{_NOTE_NEWS}"]


def delta_card():
    d = DELTA
    if not d:
        return ""
    h = [f'<div class="card"><h2>自上次執行以來的變化</h2><div class="sub">對照：{_e(d["prev_mode"])}　{_e(d["prev_ts"])}</div>',
         f'<div style="margin:8px 0">預測機率：{_e(_pp(d))}</div>']
    if d["changes"]:
        h.append('<div class="sub">規則分數變動較大</div>' + "".join(
            f'<span class="chip {"s1" if b > a else "m1"}">{_e(n)} {a:+d}→{b:+d}</span>' for n, a, b in d["changes"]))
    if d["quotes"]:
        h.append('<div class="sub" style="margin-top:6px">即時行情漲跌：' + _e("、".join(
            f"{n} {a*100:+.2f}%→{b*100:+.2f}%" for n, a, b in d["quotes"])) + "</div>")
    if d["new_heads"]:
        h.append('<div class="sub" style="margin-top:6px">新出現的新聞標題</div><ul style="padding-left:18px;margin:4px 0;line-height:1.9">'
                 + "".join(f'<li><span class="bd">{_e(lb)}</span> <a href="{_e(l)}" target="_blank" rel="noopener">{_e(t)}</a> '
                           f'<span class="sub">{_e(dd)}</span></li>' for lb, dd, t, l in d["new_heads"]) + "</ul>")
    return "".join(h) + f'<p class="note">{_e(_NOTE_NEWS)}</p></div>'


# ----------------------------- 實盤預測追蹤 -----------------------------
def update_predictions(c, asof, p, write=True, band=FLAT_BAND):
    path = "data/predictions.csv"
    cols = ["asof", "p_down", "p_flat", "p_up", "pred", "actual", "band"]
    df = (pd.read_csv(path, dtype=object) if os.path.exists(path)
          else pd.DataFrame(columns=cols))
    df = df.reindex(columns=cols)
    nxt = c.pct_change().shift(-1)
    recent = set(c.index[-10:])
    for i, row in df.iterrows():
        if pd.isna(row["actual"]) or row["actual"] == "" or pd.Timestamp(row["asof"]) in recent:
            d = pd.Timestamp(row["asof"])
            if d in nxt.index and pd.notna(nxt[d]):
                df.at[i, "actual"] = cls(nxt[d], _row_band(row))
    if write:
        df = df[df["asof"] != asof]
        names = ["down", "flat", "up"]
        df.loc[len(df)] = [asof, f"{p[0]:.4f}", f"{p[1]:.4f}", f"{p[2]:.4f}",
                           names[int(np.argmax(p))], np.nan, f"{band:.5f}"]
        df.to_csv(path, index=False)
    done = df.dropna(subset=["actual"])
    if done.empty:
        return None
    acc = float((done["pred"] == done["actual"]).mean())
    nf = done[done["actual"] != "flat"]
    dir_acc = (float(((nf["actual"] == "up") ==
                      (nf["p_up"].astype(float) > nf["p_down"].astype(float))).mean())
               if len(nf) else None)
    return {"n": len(done), "acc": acc, "dir_acc": dir_acc, "n_dir": len(nf)}


# ----------------------------- 網頁儀表板 -----------------------------
import html as _html

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@700&display=swap">')
CSS = """
:root{--bg:#eef0f4;--card:#fff;--ink:#101a2c;--mute:#5b6678;--line:#dde2ea;--acc:#2f3f8f;--up:#cf3d3a;--down:#17895f;--flat:#8791a3;--wash:#f4f6fa}
@media(prefers-color-scheme:dark){:root{--bg:#0b1120;--card:#121a2e;--ink:#e7ecf6;--mute:#8d9ab0;--line:#223049;--acc:#8ea2ff;--up:#ff6f69;--down:#3fd19c;--flat:#74819a;--wash:#0f1729}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 "Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:1040px;margin:0 auto;padding:28px 18px 64px}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
a:focus-visible,summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:4px}
.sub{color:var(--mute);font-size:13px}
h1{font:700 30px/1.25 "Noto Serif TC",serif;margin:0 0 6px}
h2{font-size:15px;font-weight:700;margin:0 0 14px;padding-bottom:10px;border-bottom:1px solid var(--line)}
h3{font-size:13px;font-weight:700;color:var(--mute);margin:18px 0 6px}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:flex-end;margin-bottom:22px;padding-bottom:18px;border-bottom:2px solid var(--ink)}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:20px 22px;margin-bottom:16px}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.grid>.card{margin-bottom:0}
.big{font:700 40px/1.15 Inter,"Noto Sans TC",sans-serif;font-variant-numeric:tabular-nums}
.grid>.card:first-child .big{font:700 48px/1.15 "Noto Serif TC",serif;margin-bottom:2px}
.up{color:var(--up)}.down{color:var(--down)}.flat{color:var(--flat)}
.row{display:flex;align-items:center;gap:12px;margin:10px 0}.row b{width:44px;font-weight:700}.row i{width:48px;text-align:right;font:600 14px Inter,sans-serif;font-style:normal}
.bar{flex:1;height:10px;background:var(--wash);border:1px solid var(--line);border-radius:99px;overflow:hidden}
.bar span{display:block;height:100%;border-radius:99px;transform-origin:left;animation:grow .9s cubic-bezier(.2,.7,.2,1)}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@media(prefers-reduced-motion:reduce){.bar span{animation:none}}
.gauge{position:relative;height:8px;border-radius:99px;margin:16px 6px 8px;background:linear-gradient(90deg,var(--down),var(--line),var(--up))}
.gauge u{position:absolute;top:-6px;width:4px;height:20px;border-radius:2px;background:var(--ink);transform:translateX(-2px)}
.chip{display:inline-block;padding:2px 10px;border-radius:6px;font-size:12.5px;margin:3px 5px 3px 0;font-weight:600}
.stats{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.stat{border-left:2px solid var(--line);padding:2px 0 2px 12px}.stat small{color:var(--mute);display:block}.stat b{font:700 24px Inter,sans-serif}
.tw{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:10px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{color:var(--mute);font-weight:500;font-size:12.5px;white-space:nowrap}
tr:hover td{background:var(--wash)}tr.g td{background:var(--wash);font-weight:700;font-size:13px;color:var(--acc)}
.s{display:inline-block;min-width:36px;text-align:center;border-radius:6px;padding:1px 6px;font:700 13px Inter,sans-serif}
.s2{background:rgba(207,61,58,.18);color:var(--up)}.s1{background:rgba(207,61,58,.09);color:var(--up)}.s0,.sn{background:var(--wash);color:var(--mute)}
.m1{background:rgba(23,137,95,.11);color:var(--down)}.m2{background:rgba(23,137,95,.22);color:var(--down)}
.bd{font-size:11px;border:1px solid var(--line);border-radius:4px;padding:1px 6px;color:var(--mute);white-space:nowrap}
.note{color:var(--mute);font-size:12.5px;line-height:1.75}
.warn{border-left:3px solid var(--acc);background:var(--wash);padding:10px 14px;margin-bottom:16px;font-size:13px;border-radius:0 8px 8px 0}
details{margin-top:2px}summary{cursor:pointer}
.adv{border-left:4px solid var(--acc);border-radius:4px 14px 14px 4px;padding:24px 28px;background:linear-gradient(180deg,var(--card),var(--wash))}
.adv .verdict{font:700 26px/1.35 "Noto Serif TC",serif;margin:2px 0 4px}
.adv ol,.adv ul{padding-left:20px;margin:6px 0}.adv li{margin:5px 0}
.cols{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}.cols p{margin:0}
@media(max-width:560px){.wrap{padding:18px 12px 48px}h1{font-size:24px}.card{padding:16px}.grid>.card:first-child .big{font-size:40px}}
"""
_LBL = {"up": "漲", "flat": "盤", "down": "跌"}


def sclass(x):
    return "s2" if x >= 6 else "s1" if x >= 2 else "s0" if x > -2 else "m1" if x > -6 else "m2"


def _e(x):
    return _html.escape(str(x))


def render_html(asof, px, chg1, spark, p, top, conf, composite, F, bt, live, window,
                note, now, hist_path, sample=False):
    lean, net_ = lean_label(p)
    cl = "up" if net_ >= .08 else "down" if net_ <= -.08 else "flat"
    v = list(spark)
    lo, hi = min(v), max(v)
    pts = " ".join(f"{i * 316 / (len(v) - 1) + 2:.1f},{66 - (x - lo) / ((hi - lo) or 1) * 58:.1f}" for i, x in enumerate(v))
    spark_svg = (f'<svg viewBox="0 0 320 70" width="100%" height="70"><polyline fill="none" stroke="var(--{"up" if v[-1] >= v[0] else "down"})" '
                 f'stroke-width="2" points="{pts}"/></svg>')
    bars = "".join(
        f'<div class="row"><b>{n}</b><div class="bar"><span style="width:{q * 100:.0f}%;background:var(--{c_})"></span></div><i>{q * 100:.0f}%</i></div>'
        for n, q, c_ in (("上漲", p[2], "up"), ("盤整", p[1], "flat"), ("下跌", p[0], "down")))
    sc = [x for x in F if x[4] is not None]
    pos = sorted([x for x in sc if x[4] >= 3], key=lambda x: -x[4])[:4]
    neg = sorted([x for x in sc if x[4] <= -3], key=lambda x: x[4])[:4]
    chips = lambda L, k: "".join(f'<span class="chip {k}">{_e(x[2])} {x[4]:+d}</span>' for x in L) or '<span class="sub">無</span>'
    def fc(n):
        v_ = FACTOR_CONTRIB.get(n)
        return "—" if v_ is None else f'<span class="{"up" if v_ >= 0 else "down"}">{v_:+.2f}</span>'

    rows, g = [], None
    for i, grp, n, val, scr, src in F:
        if grp != g:
            g = grp
            rows.append(f'<tr class="g"><td colspan="6">{_e(grp)}</td></tr>')
        chip = f'<span class="s {sclass(scr)}">{scr:+d}</span>' if scr is not None else '<span class="s sn">—</span>'
        rows.append(f"<tr><td>{i}</td><td>{_e(n)}</td><td>{_e(val)}</td><td>{chip}</td><td>{fc(n)}</td><td><span class='bd'>{_e(src)}</span></td></tr>")
    if MODEL_DRIVERS:
        rows.append('<tr class="g"><td colspan="6">模型合計（對數勝算 ln(上漲 / 下跌)）</td></tr>')
        for lab_, v_ in (("其他特徵（近期漲跌、加權指數等）", FACTOR_CONTRIB.get("__other__", 0.0)),
                         ("基準傾向（截距：訓練期上漲日 vs 下跌日）", MODEL_DRIVERS["base"]),
                         ("合計", MODEL_DRIVERS["total"])):
            rows.append(f'<tr><td></td><td>{lab_}</td><td></td><td></td><td><b class="{"up" if v_ >= 0 else "down"}">{v_:+.2f}</b></td><td></td></tr>')
    stats = ""
    if bt:
        ok = bt["acc"] >= .9 or bt["dir_acc"] >= .9
        stats = (f'<div class="card"><h2>樣本外回測（滾動式，不偷看未來）</h2><div class="stats">'
                 f'<div class="stat"><small>漲跌方向命中率</small><b>{bt["dir_acc"] * 100:.1f}%</b><small>永遠猜漲：{bt["always_up"] * 100:.1f}%</small></div>'
                 f'<div class="stat"><small>三分類命中率</small><b>{bt["acc"] * 100:.1f}%</b><small>基準線：{bt["base_acc"] * 100:.1f}%</small></div>'
                 f'<div class="stat"><small>回測天數</small><b>{bt["n"]}</b><small>訓練視窗 {window} 日</small></div>'
                 f'<div class="stat"><small>達成 90% 目標</small><b>{"是" if ok else "否"}</b><small>超過 60% 已屬罕見</small></div></div>'
                 f'<p class="note">只有「高於基準線」才代表模型有價值。回測若出現 90% 以上，應先懷疑資料洩漏或過擬合。</p></div>')
    if live:
        da = "n/a" if live["dir_acc"] is None else f'{live["dir_acc"] * 100:.1f}%'
        stats += (f'<div class="card"><h2>實盤追蹤（本系統每日預測 vs 實際）</h2><div class="stats">'
                  f'<div class="stat"><small>已驗證天數</small><b>{live["n"]}</b></div>'
                  f'<div class="stat"><small>方向命中率</small><b>{da}</b><small>n={live["n_dir"]}</small></div>'
                  f'<div class="stat"><small>三分類命中率</small><b>{live["acc"] * 100:.1f}%</b></div></div></div>')
    hist = ""
    if os.path.exists(hist_path):
        h = pd.read_csv(hist_path, dtype=object).tail(15).iloc[::-1]
        hr = []
        for _, r in h.iterrows():
            act = r["actual"] if isinstance(r["actual"], str) and r["actual"] else None
            lab, gap = lean_label(np.array([float(r["p_down"]), float(r["p_flat"]), float(r["p_up"])]))
            mk = ("待驗證" if act is None else "不計（方向不明）" if abs(gap) < .08 else "不計（實際盤整）" if act == "flat"
                  else "✓" if (gap > 0) == (act == "up") else "✗")
            cc_, d0, tgt, rt = CTX.get("c"), pd.Timestamp(r["asof"]), "—", ""
            if cc_ is not None and d0 in cc_.index:
                ix_ = cc_.index.get_loc(d0)
                if ix_ + 1 < len(cc_):
                    tgt = f"{cc_.index[ix_ + 1]:%m/%d}"
                    rt = f"（{(cc_.iloc[ix_ + 1] / cc_.iloc[ix_] - 1) * 100:+.2f}%）"
                else:
                    tgt = f"{d0 + pd.offsets.BDay(1):%m/%d}（預計）"
            hr.append(f"<tr><td>{_e(r['asof'])}</td><td>{tgt}</td><td>{float(r['p_up']) * 100:.0f}% / {float(r['p_flat']) * 100:.0f}% / {float(r['p_down']) * 100:.0f}%</td>"
                      f"<td>{lab}</td><td>{_LBL.get(act, '—')}{rt}</td><td>{mk}</td></tr>")
        if hr:
            hist = ('<div class="card"><h2>近期預測紀錄</h2><div class="tw"><table><tr><th>資料日</th><th>預測對象日</th><th>漲 / 盤 / 跌</th><th>模型判斷</th><th>預測對象日的實際</th><th>結果</th></tr>'
                    + "".join(hr) + "</table></div>"
                    + '<p class="note">資料日＝預測所用資料的最後一個交易日；預測對象日＝資料日的下一個交易日，「實際」是該日相對前一日收盤的漲跌。</p>'
                    + f'<p class="note">{_e(hit_summary(hist_path))}</p></div>')
    gl = []
    for key, lab in (("g_tw", "中文"), ("g_en", "國際"), ("g_ai", "AI晶片")):
        for d_, t_, l_ in NEWS_ITEMS.get(key, [])[:5]:
            gl.append(f'<li><span class="bd">{lab}</span> <a href="{_e(l_)}" target="_blank" rel="noopener">{_e(t_)}</a> <span class="sub">{_e(d_)}</span></li>')
    gcard = ('<div class="card"><h2>Google / TPU 動態新聞</h2><ul style="padding-left:18px;margin:0;line-height:1.9">'
             + "".join(gl) + "</ul></div>") if gl else ""
    ps_ = STD_PRED.get("p")
    live_warn = ('<div class="warn">即時模式：預測值已套用最新盤後／盤中報酬（'
                 + (_e("、".join(LIVE_ADJ)) if LIVE_ADJ else "目前無可套用的即時資料")
                 + '），可能重複計入台股已反映的行情，僅供感受方向。'
                 + (f'標準版（不含即時資料）：上漲 {ps_[2] * 100:.0f}% ／ 盤整 {ps_[1] * 100:.0f}% ／ 下跌 {ps_[0] * 100:.0f}%。' if ps_ is not None else "")
                 + '排程版預測不受影響；本次結果不列入實盤命中率追蹤。</div>')
    cmpcard = compare_card()
    usbanner = f'<div class="warn">{_e(US_WARN)}</div>' if CTX.get("us_stale") else ""
    advcard = advice_card(build_advice(p, composite, bt, F))
    mtkcard = mtk_news_card()
    ncard = news_card()
    dcard = delta_card()
    lcard = ""
    if LIVE_QUOTES:
        lr_ = "".join(
            f'<tr><td>{_e(q["name"])} <span class="sub">{_e(q["tk"])}</span></td><td>{q["reg_close"]:.2f}</td>'
            f'<td>{q["last"]:.2f}</td><td class="{"up" if q["move"] >= 0 else "down"}">{q["move"] * 100:+.2f}%</td>'
            f'<td>{_e(q["session"])}</td><td class="sub">{q["ts"]:%m/%d %H:%M}</td></tr>' for q in LIVE_QUOTES)
        lcard = ('<div class="card"><h2>即時行情（即時版預測已套用）</h2><div class="tw"><table><tr><th>標的</th>'
                 '<th>正規盤收盤</th><th>最新價</th><th>漲跌</th><th>時段</th><th>時間（台北）</th></tr>' + lr_
                 + '</table></div><p class="note">資料來自 yfinance，可能延遲或缺漏；即時版的預測值已套用這些報酬，排程版不會。</p></div>')
    scard = ""
    if SCEN:
        t_ = lambda n, k: f'<div class="stat"><small>{n}</small><b class="{k}">{SCEN["px"][{"up": 2, "flat": 1, "down": 0}[k]]:.1f}</b><small>{SCEN["rets"][{"up": 2, "flat": 1, "down": 0}[k]] * 100:+.2f}%</small></div>'
        scard = ('<div class="card"><h2>參考價位（情境，以目前價位 %.1f 計）</h2><div class="stats">' % SCEN["base"]
                 + t_("上漲情境", "up") + t_("盤整情境", "flat") + t_("下跌情境", "down")
                 + f'<div class="stat"><small>機率加權預期價</small><b>{SCEN["exp_px"]:.1f}</b><small>{SCEN["exp_r"] * 100:+.2f}%</small></div></div>'
                 + '<p class="note">各情境＝目前價位套用訓練期該類別的平均次日報酬；加權預期價為機率期望值。僅為統計平均，非保證。</p></div>')
    mcard = ""
    if MODEL_DRIVERS:
        ch = lambda L_, k_: "".join(f'<span class="chip {k_}">{_e(n)} {v:+.2f}</span>' for n, v in L_)
        mcard = ('<div class="card"><h2>模型實際看法（真正決定機率的因子）</h2><div class="sub">推高上漲機率</div>'
                 + ch(MODEL_DRIVERS["up"], "s1") + '<div class="sub" style="margin-top:6px">壓低上漲機率</div>'
                 + ch(MODEL_DRIVERS["down"], "m1")
                 + f'<p class="note">基準傾向（模型截距，反映訓練期上漲日與下跌日的比例）：{MODEL_DRIVERS.get("base", 0):+.2f}；各因子貢獻加上基準傾向 ＝ ln(上漲/下跌) ＝ {MODEL_DRIVERS.get("total", 0):+.2f}。與規則分數無關，兩者可能不一致。</p></div>')
    banner = '<div class="warn">⚠ 這是範例資料，僅供預覽版面，並非真實預測。</div>' if sample else (live_warn if RUN["mode"] == "live" else "")
    return f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>聯發科 2454 每日預測</title>{FONTS}<style>{CSS}</style></head><body><div class="wrap">
<div class="top"><div><h1>聯發科 2454 · 每日預測儀表板</h1><div class="sub">資料日 {asof:%Y-%m-%d} ｜ 更新 {_e(now)}（台北）｜ 紅漲綠跌 ｜ {_e(RUN["label"])} ｜ <a href="index.html">排程版</a> · <a href="live.html">即時版</a></div></div>
<div style="text-align:right"><div class="big {'up' if chg1 >= 0 else 'down'}">{px:.1f}</div><div class="sub {'up' if chg1 >= 0 else 'down'}">{chg1 * 100:+.2f}%</div></div></div>{banner}{usbanner}
<div class="grid"><div class="card"><h2>下一交易日預測</h2><div class="big {cl}">{lean}</div><div class="sub">上漲 − 下跌 ＝ {net_ * 100:+.0f} 個百分點｜信心：{conf}{strength_tag(net_)}</div><div class="sub">盤整＝次日報酬在 ±{CTX.get("band", FLAT_BAND) * 100:.2f}% 內（依近 20 日波動調整）</div>{bars}</div>
<div class="card"><h2>模型多空傾向</h2><div class="big {cl}">{net_ * 10:+.1f}</div><div class="gauge"><u style="left:{(net_ * 10 + 10) / 20 * 100:.0f}%"></u></div>
<div class="sub" style="display:flex;justify-content:space-between"><span>−10 偏空</span><span>+10 偏多</span></div><div class="note" style="margin-top:8px">＝（上漲機率 − 下跌機率）×10，由預測模型直接算出。表格「規則分數」的均分為 {composite:+.1f}，是我訂的簡易規則，不是模型輸出，兩者不同很正常。</div><div style="margin-top:10px">{spark_svg}<div class="sub">近 60 日收盤</div></div></div></div>
{advcard}<div class="card"><h2>顯示分數最極端的因子（規則化評價，非模型）</h2><div class="sub">偏多</div>{chips(pos, "s1")}<div class="sub" style="margin-top:6px">偏空</div>{chips(neg, "m1")}</div>
{dcard}{mtkcard}{lcard}{scard}{mcard}{ncard}{gcard}{cmpcard}{stats}
<div class="card"><h2>{len(F)} 項因子明細</h2><div class="tw"><table><tr><th>#</th><th>因子</th><th>最新值</th><th>規則分數</th><th>模型貢獻</th><th>來源</th></tr>{"".join(rows)}</table></div>
<p class="note">分數為 −10（偏空）到 +10（偏多）的規則化評價，綜合分依來源加權（Google 類 1.5、新聞 0.5、其餘 1.0）；「新聞關鍵字」僅對標題做正負詞計數，無歷史可回測，不進模型。{_e(note)}</p></div>
{hist}
<p class="note">每日台北約 06:00 更新：美股為前一美股日完整收盤；盤後交易尚未結束，Google 盤後價為更新當下的最新價，無歷史資料、無法回測。本頁僅供參考，不構成投資建議。</p></div></body></html>"""


CTX = {}


def drop_partial_tw_bar(frames, now_tw):
    """台股尚未收盤(13:35 前)時，今日 K 棒不完整：台股欄位的今日資料一律不採用。"""
    if now_tw.time() >= dt.time(13, 35):
        return False
    today_ = pd.Timestamp(now_tw.date())
    for df_ in frames:
        cols_ = [k for k in TW if k in df_.columns]
        if today_ in df_.index and cols_:
            df_.loc[today_, cols_] = np.nan
    return True


# ----------------------------- 主程式 -----------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backfill", type=int, default=0, help="一次回補多少天法人資料")
    ap.add_argument("--mode", choices=["scheduled", "live"], default="scheduled",
                    help="scheduled=排程版(依設計推進)；live=手動即時版(納入全部最新資訊)")
    args = ap.parse_args()
    RUN["mode"] = args.mode
    RUN["label"] = "即時模式(手動)" if args.mode == "live" else "排程模式"
    live_mode = args.mode == "live"
    os.makedirs("data", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    close, high, low, vol = download()
    drop_partial_tw_bar((close, high, low, vol), dt.datetime.now(TZ_TW))
    f, c = build_features(close, high, low, vol)
    CTX["c"] = c
    CTX["us_stale"] = all(abs(float(f[f"{k_}_ret"].iloc[-1])) < 1e-12 for k_ in ("sp500", "nasdaq", "dow", "sox"))
    asof = f.index[-1]

    # Google 盤後價：歷史無法回測，僅併入即時預測列(正規盤漲跌 × 盤後漲跌)
    googl_reg = float(f["googl_ret"].iloc[-1])
    ah = None
    try:
        ah = fetch_afterhours("GOOGL")
    except Exception as e:
        print(f"[warn] GOOGL 盤後價失敗: {e}")
    gd = close["googl"].dropna()
    if not (ah and len(gd) and ah["reg_date"] == gd.index[-1].date()):
        ah = None
    ah_fresh = bool(ah and ah["ts"] > pd.Timestamp(f.index[-1]).tz_localize(TZ_TW) + pd.Timedelta(hours=13, minutes=30))
    if ah_fresh:
        f.loc[f.index[-1], "googl_ret"] = (1 + googl_reg) * (1 + ah["move"]) - 1
    if live_mode:  # 即時行情：僅供網頁顯示，完全不進模型
        for nm_, tk_ in (("Google", "GOOGL"), ("博通", "AVGO"), ("高通", "QCOM")):
            try:
                q_ = fetch_afterhours(tk_)
                if q_:
                    LIVE_QUOTES.append({"name": nm_, "tk": tk_, **q_})
            except Exception as e:
                print(f"[warn] {tk_} 即時行情失敗: {e}")

    # 法人籌碼：快取累積，量夠才進模型
    cache = update_inst_cache(list(f.index), args.backfill)
    inst_all = cache.astype(float) / 1000.0  # 股 -> 張
    roll = inst_all.rolling(5).sum()          # 以快取自身日期計算，不受最新一天尚未公布影響
    for k in ("foreign", "trust", "dealer"):
        f[f"{k}_5d"] = roll[k].reindex(f.index)
    inst_cols = ["foreign_5d", "trust_5d", "dealer_5d"]
    use_inst = f[inst_cols[0]].notna().sum() >= MIN_INST_ROWS
    # 即時預測列：最新一天法人資料若尚未公布，沿用最近一個可得值
    for col in inst_cols:
        if pd.isna(f[col].iloc[-1]):
            rs = roll[col.replace("_5d", "")].dropna()
            if len(rs):
                f.loc[f.index[-1], col] = rs.iloc[-1]

    # 外資持股比例、融資融券
    try:
        chip = update_chip_extra(asof)
    except Exception as e:  # 新增因子失敗時不拖垮整支腳本
        print(f"[warn] 籌碼補充資料失敗，略過: {e}")
        chip = pd.DataFrame(columns=["foreign_ratio", "margin_bal", "short_bal"],
                            index=pd.DatetimeIndex([])).astype(float)
    f["foreign_ratio_chg5"] = (chip["foreign_ratio"] - chip["foreign_ratio"].shift(5)).reindex(f.index)
    f["margin_chg5"] = chip["margin_bal"].pct_change(5, fill_method=None).reindex(f.index)
    f["short_chg5"] = chip["short_bal"].pct_change(5, fill_method=None).reindex(f.index)
    f = f.replace([np.inf, -np.inf], np.nan)  # 餘額為 0 會產生無限大，模型會報錯
    extra_cols = ["foreign_ratio_chg5", "margin_chg5", "short_chg5"]
    use_extra = all(f[c_].notna().sum() >= MIN_INST_ROWS for c_ in extra_cols)
    chip_chg = pd.DataFrame({
        "foreign_ratio_chg5": chip["foreign_ratio"] - chip["foreign_ratio"].shift(5),
        "margin_chg5": chip["margin_bal"].pct_change(5, fill_method=None),
        "short_chg5": chip["short_bal"].pct_change(5, fill_method=None)})
    chip_chg = chip_chg.replace([np.inf, -np.inf], np.nan)
    for col in extra_cols:  # 最新一天尚未公布時，即時預測列沿用最近可得值
        if pd.isna(f[col].iloc[-1]):
            rs = chip_chg[col].dropna()
            if len(rs):
                f.loc[f.index[-1], col] = rs.iloc[-1]

    base_cols = [x for x in f.columns if x not in ("nxt", *inst_cols, *extra_cols)]
    feat_cols = base_cols + (inst_cols if use_inst else []) + (extra_cols if use_extra else [])

    data = f.dropna(subset=feat_cols + ["nxt"]).copy()
    band_s = adaptive_band(c)
    band_now = float(band_s.iloc[-1])
    CTX["band"] = band_now
    data["y"] = pd.Series([cls(r_, b_) for r_, b_ in zip(data["nxt"], band_s.reindex(data.index))],
                          index=data.index).map({"down": 0, "flat": 1, "up": 2}).astype(int)
    window = min(TRAIN_WINDOW, int(len(data) * 0.6))
    bt = walk_forward(data, feat_cols, window) if len(data) > window + TEST_STEP else None

    live = make_model().fit(data[feat_cols].tail(window), data["y"].tail(window))
    x_live = f[feat_cols].iloc[[-1]].fillna(0)
    x_live = x_live.clip(lower=data[feat_cols].quantile(0.005), upper=data[feat_cols].quantile(0.995), axis=1)
    p_std = proba(live, x_live)[0]  # 標準版：不含即時資料(與排程版同規則)
    if live_mode:  # 即時版：預測值改用最新盤後/盤中資料重算
        x_live, adj_ = apply_live_quotes(x_live, LIVE_QUOTES, close, f, googl_reg, data, feat_cols)
        LIVE_ADJ.extend(adj_)
    p = proba(live, x_live)[0]
    STD_PRED["p"] = p_std
    names = ["下跌", "盤整", "上漲"]
    top = names[int(np.argmax(p))]
    conf = "低" if p.max() < 0.45 else "中" if p.max() < 0.60 else "高"
    if CTX.get("us_stale"):
        conf = "低"
    SCEN.update(price_scenarios(data, window, p, float(c.iloc[-1])))
    MODEL_DRIVERS.update(model_drivers(live, x_live, feat_cols))
    cb, used = MODEL_DRIVERS.get("contrib", {}), set()
    for nm_, ft_ in FACTOR_FEATS.items():
        fs_ = [x for x in ft_ if x in cb]
        if fs_:
            FACTOR_CONTRIB[nm_] = float(sum(cb[x] for x in fs_))
            used.update(fs_)
    FACTOR_CONTRIB["__other__"] = float(sum(v for k_, v in cb.items() if k_ not in used))
    live_stats = update_predictions(c, asof.strftime("%Y-%m-%d"), p, write=not live_mode, band=band_now)
    update_live_log(c, asof.strftime("%Y-%m-%d"), p, p_std, dt.datetime.now(TZ_TW).strftime("%Y-%m-%d %H:%M"), write=live_mode, band=band_now)
    COMPARE.update(compare_methods())

    # 新聞
    news = {}
    for k, q in NEWS_QUERIES.items():
        try:
            news[k] = news_score(*(q if isinstance(q, tuple) else (q,)))
        except Exception as e:
            print(f"[warn] news {k}: {e}")
            news[k] = (None, [], 0, [])
        NEWS_ITEMS[k] = news[k][3]

    if live_mode:  # 即時版：列出今日聯發科新聞(僅顯示)
        try:
            MTK_NEWS.update(fetch_mtk_news_today(dt.datetime.now(TZ_TW)))
        except Exception as e:
            print(f"[warn] 今日聯發科新聞失敗: {e}")

    # nq 夜盤期貨
    nq_ret = close["nq"].dropna().pct_change()

    # ---- 26 項因子 ----
    last = f.iloc[-1]
    F = []

    def add(grp, name, val, score, src):
        F.append((len(F) + 1, grp, name, val, score, src))

    tot = (roll["foreign"] + roll["trust"] + roll["dealer"]).dropna()
    S = tot.tail(250).std() if len(tot) >= 30 else float("nan")

    def inst_score(v, raw=None):  # 三者共用同一把尺：張數越大，分數越極端，不會被小額反向買賣抵銷
        if pd.isna(v) or pd.isna(S) or not S:
            return None
        return clip_int(v / S * 5)

    for key, nm in (("foreign", "外資"), ("trust", "投信"), ("dealer", "自營商")):
        rs = roll[key].dropna()
        v = rs.iloc[-1] if len(rs) else float("nan")
        txt = "n/a"
        if len(rs):
            txt = f"{v:,.0f} 張"
            if rs.index[-1] < asof:
                txt += f"（資料至 {rs.index[-1]:%m/%d}）"
        add("籌碼", f"{nm}近5日買賣超(聯發科)", txt,
            inst_score(v, inst_all[key]), "FinMind" + ("/模型" if use_inst else "/累積中"))
    tv = tot.iloc[-1] if len(tot) else float("nan")
    tx = "n/a" if pd.isna(tv) else f"{tv:,.0f} 張" + (f"（資料至 {tot.index[-1]:%m/%d}）" if tot.index[-1] < asof else "")
    add("籌碼", "三大法人合計(依張數加總)", tx, inst_score(tv), "FinMind" + ("/模型" if use_inst else "/累積中"))

    def lastv(series):
        x = series.dropna()
        return x.iloc[-1] if len(x) else float("nan")

    src_x = "FinMind" + ("/模型" if use_extra else "/累積中")
    fr, frc = lastv(chip["foreign_ratio"]), lastv(chip_chg["foreign_ratio_chg5"])
    add("籌碼", "外資持股比例變化",
        "n/a" if pd.isna(fr) else f"{fr:.2f}%（5日 {frc:+.2f} 個百分點）",
        zs(f["foreign_ratio_chg5"]), src_x)
    mb, sb = lastv(chip["margin_bal"]), lastv(chip["short_bal"])
    add("籌碼", "融資融券餘額變化",
        "n/a" if pd.isna(mb) else
        f"融資 {mb:,.0f} 張（5日 {pc(lastv(chip_chg['margin_chg5']))}）／"
        f"融券 {sb:,.0f} 張（5日 {pc(lastv(chip_chg['short_chg5']))}）",
        zs(f["margin_chg5"], -1), src_x)
    vr = last["vol_ratio"]
    add("籌碼", "成交量/20日均量", f"{vr:.2f}x",
        clip_int(np.sign(last["ret1"]) * max(vr - 1, 0) * 10), "模型")
    add("技術", "相對5/20/60日均線",
        f"{sum(last[f'ma{n}_gap'] > 0 for n in (5, 20, 60))}/3 條之上",
        avg(*[zs(f[f"ma{n}_gap"]) for n in (5, 20, 60)]), "模型")
    r = last["rsi14"]
    rs_ = (r - 50) / 20 * 5 if 30 <= r <= 70 else (5 - (r - 70) / 30 * 10 if r > 70 else -5 + (30 - r) / 30 * 10)
    add("技術", "RSI(14)", f"{r:.1f}", clip_int(rs_), "模型")
    add("技術", "KD與MACD", f"K={last['kd_k']:.0f}, MACD柱={last['macd_hist']*100:+.2f}%",
        avg(zs(f["kd_diff"]), zs(f["macd_hist"])), "模型")
    b = last["bb_pos"]
    bb_ = 5 * b if abs(b) <= 1 else np.sign(b) * 5 - (b - np.sign(b)) * 5
    add("技術", "布林通道位置", f"{b:+.2f}", clip_int(bb_), "模型")
    rp = last["range_pos"]
    add("技術", "20日支撐/壓力位置", f"{rp*100:.0f}% (0=低點,100=高點)", clip_int((0.5 - rp) * 10), "模型")

    z4 = [zs(f[f"{k}_ret"]) for k in ("dow", "sp500", "nasdaq", "sox")]
    add("國際", "美股四大指數(前一美股日)",
        " / ".join(pc(last[f"{k}_ret"]) for k in ("dow", "sp500", "nasdaq", "sox")), avg(*z4), "模型")
    add("國際", "VIX恐慌指數", f"{last['vix']:.1f} ({pc(last['vix_chg'])})", zs(f["vix_chg"], -1), "模型")
    add("國際", "那斯達克期貨(夜盤參考)", pc(nq_ret.iloc[-1]), zs(nq_ret), "僅參考")
    add("國際", "美元指數/美債10年", f"DXY {pc(last['dxy_ret'])} / 10Y {last['us10y_chg']:+.3f}",
        avg(zs(f["dxy_ret"], -1), zs(f["us10y_chg"], -1)), "模型")
    add("國際", "美元兌新台幣", pc(last["usdtwd_ret"]), zs(f["usdtwd_ret"], -1), "模型")

    add("產業", "費半與台積電", f"SOX {pc(last['sox_ret'])} / 台積電 {pc(last['tsmc_ret'])}",
        avg(zs(f["sox_ret"]), zs(f["tsmc_ret"])), "模型")
    add("產業", "高通/博通/聯詠/瑞昱",
        " / ".join(pc(last[f"{k}_ret"]) for k in ("qcom", "avgo", "novatek", "realtek")),
        avg(*[zs(f[f"{k}_ret"]) for k in ("qcom", "avgo", "novatek", "realtek")]), "模型")

    def nrow(grp, name, key):
        sc, t, heat, _ = news[key]
        txt = (f"熱度 {heat} 則｜" + " ｜ ".join(t[:2])) if t else "無資料"
        add(grp, name, txt, sc, "新聞關鍵字(粗略)")

    nrow("產業", "手機/AI邊緣晶片需求", "demand")
    nrow("產業", "月營收與法說指引", "revenue")
    sd_g = f["googl_ret"].tail(250).std()
    add("產業", "Google(GOOGL)正規盤收盤漲跌", pc(googl_reg),
        clip_int(googl_reg / sd_g * 5) if sd_g else None, "模型")
    add("產業", "Google(GOOGL)盤後最新價",
        (f"收盤 {ah['reg_close']:.2f} → 最新 {ah['last']:.2f}（{pc(ah['move'])}，{ah['ts']:%m/%d %H:%M} 台北）"
         + ("" if ah_fresh else "（即時版預測已套用）" if live_mode else "【已反映於台股今日走勢，未計入預測】") if ah else "n/a（盤後資料取得失敗）"),
        clip_int(ah["move"] / sd_g * 5) if ah_fresh and sd_g else None, "即時(yfinance)")
    nrow("產業", "Google TPU×聯發科新聞(中文)", "g_tw")
    nrow("產業", "Google TPU 國際新聞(英文)", "g_en")
    nrow("產業", "Alphabet AI晶片/資本支出動態", "g_ai")
    add("總經", "國際油價(WTI/布蘭特)", f"{pc(last['wti_ret'])} / {pc(last['brent_ret'])}",
        avg(zs(f["wti_ret"], -1), zs(f["brent_ret"], -1)), "模型")
    nrow("總經", "烏俄戰爭進度", "ukraine")
    nrow("總經", "美伊(中東)局勢", "iran")
    nrow("總經", "美中科技管制與關稅", "uschina")
    nrow("總經", "聯準會利率預期", "fed")
    nrow("總經", "外資券商目標價/評等", "analyst")

    def wt(x):
        return 1.5 if x[2].startswith(("Google", "Alphabet")) else 0.5 if "新聞" in x[5] else 1.0

    sc_w = [(x[4], wt(x)) for x in F if x[4] is not None]
    composite = (sum(a * w for a, w in sc_w) / sum(w for _, w in sc_w)) if sc_w else 0.0
    snap = build_snapshot(asof.strftime("%Y-%m-%d"), p, F, dt.datetime.now(TZ_TW).strftime("%Y-%m-%d %H:%M"))
    DELTA.update(build_delta(load_snapshot(), snap))
    with open(SNAP_PATH, "w", encoding="utf-8") as fh:
        json.dump(snap, fh, ensure_ascii=False)

    # ---- 報告 ----
    now = dt.datetime.now(TZ_TW).strftime("%Y-%m-%d %H:%M")
    L = [f"# 聯發科(2454) 每日日報", f"產生時間：{now} (台北)　資料日：{asof.date()}　收盤：{c.iloc[-1]:.1f}　模式：{RUN['label']}", ""]
    L += ["## 次一交易日預測",
          f"- **上漲 {p[2]*100:.0f}% ／ 盤整 {p[1]*100:.0f}% ／ 下跌 {p[0]*100:.0f}%** → {lean_label(p)[0]}（上漲−下跌 {lean_label(p)[1]*100:+.0f} 個百分點），信心：{conf}{'；弱訊號，歷史上此區間命中偏低，僅供參考' if .08 <= abs(lean_label(p)[1]) < .20 else ''}；盤整門檻 ±{band_now*100:.2f}%",
          f"- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：{composite:+.1f}",
          f"- 模型輸入：{len(feat_cols)} 個特徵" + ("(含法人籌碼)" if use_inst else f"(法人籌碼累積中：{len(cache)}/{MIN_INST_ROWS} 天)"),
          "", "## 樣本外回測(滾動式，不偷看未來)"]
    if bt:
        L += [f"- 回測天數：{bt['n']}；訓練視窗 {window} 日，每 {TEST_STEP} 日往前滾動",
              f"- 三分類命中率：**{bt['acc']*100:.1f}%**(永遠猜最常見類別基準線：{bt['base_acc']*100:.1f}%)",
              f"- 漲跌方向命中率(排除盤整日，共 {bt['n_dir']} 天)：**{bt['dir_acc']*100:.1f}%**(永遠猜漲基準線：{bt['always_up']*100:.1f}%)",
              f"- 是否達成 90% 目標：**{'是' if bt['acc'] >= .9 or bt['dir_acc'] >= .9 else '否'}**"
              "　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)"]
    else:
        L.append("- 資料量不足，無法回測")
    if live_stats:
        da = "n/a" if live_stats["dir_acc"] is None else f"{live_stats['dir_acc']*100:.1f}%"
        L += ["", "## 實盤追蹤(本腳本每日預測 vs 實際)",
              f"- 已驗證 {live_stats['n']} 天；三分類命中 {live_stats['acc']*100:.1f}%；方向命中 {da}(n={live_stats['n_dir']})"]
    if os.path.exists("data/predictions.csv"):
        L += ["", "- " + hit_summary()]
    if CTX.get("us_stale"):
        L += ["", "> " + US_WARN]
    L += advice_lines(build_advice(p, composite, bt, F))
    L += mtk_news_lines()
    L += delta_lines()
    L += compare_lines()
    if LIVE_QUOTES:
        L += ["", "## 即時行情(即時版預測已套用)"] + [
            f"- {q['name']}({q['tk']})：正規盤收 {q['reg_close']:.2f} → 最新 {q['last']:.2f}"
            f"（{pc(q['move'])}，{q['session']}，{q['ts']:%m/%d %H:%M} 台北）" for q in LIVE_QUOTES]
    if LIVE_QUOTES and STD_PRED:
        sp_ = STD_PRED["p"]
        L += [f"- 已套用：{'、'.join(LIVE_ADJ) or '目前無可套用的即時資料'}",
              f"- 標準版預測(不含即時資料)：上漲 {sp_[2]*100:.0f}% ／ 盤整 {sp_[1]*100:.0f}% ／ 下跌 {sp_[0]*100:.0f}%"]
    if SCEN:
        sn = SCEN
        L += ["", f"## 參考價位(情境，以目前價位 {sn['base']:.1f} 計)",
              f"- 上漲情境：{sn['px'][2]:.1f}（{sn['rets'][2]*100:+.2f}%）／盤整：{sn['px'][1]:.1f}（{sn['rets'][1]*100:+.2f}%）／下跌：{sn['px'][0]:.1f}（{sn['rets'][0]*100:+.2f}%）",
              f"- 機率加權預期價：**{sn['exp_px']:.1f}（{sn['exp_r']*100:+.2f}%）**　※訓練期各類別平均報酬的統計值，非保證"]
    if MODEL_DRIVERS:
        L += ["", "## 模型實際看法(與下表顯示分數無關)",
              "- 推高「上漲」最多：" + "、".join(f"{n}({v:+.2f})" for n, v in MODEL_DRIVERS["up"]),
              "- 壓低「上漲」最多：" + "、".join(f"{n}({v:+.2f})" for n, v in MODEL_DRIVERS["down"])]
    L += ["", f"## {len(F)} 項因子", "| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |", "|---|---|---|---|---|---|---|"]
    for i, g, n, v, s, src in F:
        L.append(f"| {i} | {g} | {n} | {str(v).replace('|', '/')} | {'—' if s is None else f'{s:+d}'} | {'—' if n not in FACTOR_CONTRIB else format(FACTOR_CONTRIB[n], '+.2f')} | {src} |")
    if MODEL_DRIVERS:
        L += [f"| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | {FACTOR_CONTRIB.get('__other__', 0):+.2f} | |",
              f"| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | {MODEL_DRIVERS['base']:+.2f} | |",
              f"| | | **合計 ln(上漲/下跌)** | | | **{MODEL_DRIVERS['total']:+.2f}** | |"]
    L += ["", "> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；"
              "融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。",
          "> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。",
          "> 本報告僅供參考，不構成投資建議。"]
    text = "\n".join(L)
    day = asof.strftime("%Y-%m-%d")
    for path in (["reports/live.md"] if live_mode else [f"reports/{day}.md", "reports/latest.md"]):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    try:
        os.makedirs("docs", exist_ok=True)
        note = (f"模型使用 {len(feat_cols)} 個特徵" + ("，含法人籌碼" if use_inst else "，法人籌碼累積中")
                + ("，含外資持股與融資融券。" if use_extra else "。"))
        page = render_html(asof, float(c.iloc[-1]), float(c.pct_change().iloc[-1]), c.tail(60), p, top, conf,
                           composite, F, bt, live_stats, window, note, now, "data/predictions.csv")
        with open("docs/live.html" if live_mode else "docs/index.html", "w", encoding="utf-8") as fh:
            fh.write(page)
        with open("docs/news.html", "w", encoding="utf-8") as fh2:
            fh2.write(render_news_html(now))
    except Exception:
        import traceback
        tb = traceback.format_exc()
        print("[warn] 產生網頁失敗:\n" + tb)
        with open("docs/live.html" if live_mode else "docs/index.html", "w", encoding="utf-8") as fh:
            fh.write("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
                     "<body style='font-family:sans-serif;padding:20px;max-width:900px;margin:auto'><h2>網頁產生失敗</h2>"
                     f"<p>{_html.escape(now)}：報告檔 reports/*.md 仍已更新。請把下方錯誤文字貼給開發者：</p>"
                     f"<pre style='white-space:pre-wrap;background:#f4f4f4;padding:12px'>{_html.escape(tb)}</pre>")

    # ---- 推播(可選) ----
    tok, chat = os.getenv("TELEGRAM_BOT_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if tok and chat:
        msg = "\n".join(L[:9])[:4000]
        try:
            requests.post(f"https://api.telegram.org/bot{tok}/sendMessage",
                          data={"chat_id": chat, "text": msg}, timeout=30)
        except Exception as e:
            print(f"[warn] telegram: {e}")


if __name__ == "__main__":
    main()
