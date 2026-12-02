# 聯發科(2454) 每日日報
產生時間：2026-12-02 11:55 (台北)　資料日：2026-12-01　收盤：4160.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 42% ／ 盤整 14% ／ 下跌 44%** → 方向不明（上漲−下跌 -2 個百分點），信心：低
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：+1.3
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：606；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**50.0%**(永遠猜最常見類別基準線：41.1%)
- 漲跌方向命中率(排除盤整日，共 495 天)：**61.2%**(永遠猜漲基準線：49.7%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 25 天；三分類命中 52.0%；方向命中 54.2%(n=24)

- 已驗證 25 天；三分類命中 13/25（52%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 22 次，命中 12 次（55%，95% 信賴區間 35%–73%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號不明，偏向「觀望」**（模型判斷「方向不明」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 42%／盤整 14%／下跌 44%，上漲減下跌為 -2 個百分點，判斷為「方向不明」。
  2. 模型的主要依據：推高上漲機率的是 費半（+0.72）、那斯達克（+0.27）、VIX變化（+0.16）；壓低的是 WTI油價（-0.31）、布林位置（-0.24）、布蘭特油價（-0.23）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 4160.0，單日 +4.13%、近 5 日 +2.7%，位於近 20 日高低區間的 100% 處；近 20 日日波動 6.6%，約為近一年平均的 1.5 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：-2,086 張；三大法人合計(依張數加總)：332 張。
  5. 規則化因子加權均分為 +1.3（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 61%（永遠猜漲 50%）；實盤有明確方向的判斷 12/22 次命中（55%，95% 區間 35%–73%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有明確優勢，通常不是追價或重壓的時點，觀望是常見選擇。
- 已經持有：維持原部位並確認自己的停損停利條件即可，沒有足夠理由因為這一天的預測而大幅調整。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/02（10 則報導 → 9 個事件）
- 12/02 10:33 台股大暴走！聯發科領逾1200家跳水 指數高點急殺逾1300點（自由時報） https://news.google.com/rss/articles/CBMiWEFVX3lxTE9HUnNNQkZrR2JneHlxamNQRENSQmJEX1JzVUJZUXhLeXNyZFdaWDdncXdpMEVselpGUi0xNVF1V1J4Xzg5VEhWYUNxNHh6YTZDSUNvWlczbE0?oc=5
- 12/02 10:30 【12/02 產業即時新聞】Wi-Fi 7與次世代無線傳輸族群走弱，權值龍頭聯發科重挫拖累整體表現（×2：CMoney、CMoney投資網誌） https://news.google.com/rss/articles/CBMiWEFVX3lxTFA5dzBwNWZoY1l0U1dNU1Nhd2xidWtMZDRUWEtWOXpJUFNGcVFBNXRFakpzR2VDYm84Q0tlSTA4MzRwMlJ6b3lFSkVpaFNJcWxZZEg2SVJjRzI?oc=5
- 12/02 09:11 台股重返4萬2！台積電開高60元、聯發科大漲140元 16檔個股開盤強攻漲停板（Yahoo股市） https://news.google.com/rss/articles/CBMirwNBVV95cUxNR210ZFhOZTJCZjJ0Z3BlWVd6ZjRYU0oyR05TeXhONmFIV2tYODFNeFJDVzVIcmR6VWExQkJRSnNZeWdUdWlGSnFWOTYwZWNjYWhQZGpWVy04di1tODFJVXFKTHhsWV9CX3ZURzFJay1pLVFqaXByU1hqSHUxN3J4MTZvZnEwMWtsN1I0dUxvSThQUFZzajc2MDl6SGJnQTd5N2xINm1VLXduY1dEcTlla3ZROVViaUxFbWt5aS13YWpWU1dJREFWRnVLajlxUU1iLXZmdUN6d1ZhLXdOYTR3R1lFWi0weGlTOFRHdnJPb1ZfeFVUNU9MQWtPTUZDd2ZlMV81RmFIdmxNVEVDenY3OUo2bkRLRE5ZV2ROZUhkTXUxdEJIUjRmN1kwTkdUSGxLdVJKWUYzYnFwMWtzaGY2TEIzSGp4WUowbkhITVJqZFRuMVZsa1RzYlhZWkt4MnRCNHN6VkdNX2NWSmdMOHBtNVdCbmRGcW9vUHlJX3RhcVZFaFVsWGkxZHk3R3NIZExHazFVU21HeTkwdjJmb3VXS1J4dVBjUjkzVnowdzBQSQ?oc=5
- 12/02 08:09 OnePlus Pad Go 2r Spotted on Geekbench with MediaTek Helio G99, 6GB RAM, and Android 17（Wazzuptechph） https://news.google.com/rss/articles/CBMisAFBVV95cUxOZUpvVXdpdDdvbUpiUzVGQnJSQUl6WTZodkdsQnZ2cmhPVjNZWDBPb05PWk9qRVR0cDhlNmxCenl5VWU1eVdOVUV3YkpmMWdRRGFibjROVnBvOGdiNzhMZDFXZDN2Z2t0Y2ZTUjZfcHcwTUdvcmJ0SmVxNU9NaWxJT1hmUkZHWWh3QjFUUDlzSEdLWFlYNDJtNUQxNE5wWnBLTENtR1ltX3QxMnVkQ1I0VQ?oc=5
- 12/02 07:35 《自營商賣超29-13》聯發科(134)、S&P正2(133)、道瓊銅(118)（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxQVjZnd3BDQzZvQmRmV1h4Nzh2OXp4SGNEZmE4MzZkbEFKWmw3Yk1DRmZhVzhhUkJsNWdlT0dSMTNPeXh1OFlaTkpkTldBTEY2VnFJQjlqTUZXVHllUGFGV1VUUWRhWWdfaHU4SHczRnh0SVFBdm9wOEZBSXVVRHFfeWJsSlNNZ21u?oc=5
- 12/02 07:03 個股：皇翔(2545)12/1取得聯發科股票110張，每股均價4,163.68元（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxQZHFTMTB4VkdvNE9kYXJsT3U1QkFWWUFNTEZDWmhSQmlCMXB5WjlSa3hnaXc0R014akkwTk1vSDVEcVQ0d1NQV2JheXg5dEwyVk9sa3I2SnN6d01Gd2dCRGZLSUhKOGVfcGRXRUlIUGtGN3BqcS0xUi1ZTGZYNHEwU2djSkR2aUlW?oc=5
- 12/02 06:15 MediaTek custom AI-chip loan: reported talks continue（NeoTeo） https://news.google.com/rss/articles/CBMigwFBVV95cUxOY0Q1QUpFN3hqdGZLZGFUamhEdmxJSWZINVh0ZXBCdmhnZ0ZwZS1lTml5LTQwb2FkY290VWliR3VMT1RVZFFzYlh2NDNiVVdGaFQ0eTJuSkFVelFSaE9KWDRCeG9UaFowVVNvTlFXalp3SENrYUxDRHBnampqLWYzU3cxdw?oc=5
- 12/02 02:15 手機晶片出貨續衰退 高通、聯發科與蘋果轉向平台競爭（DIGITIMES） https://news.google.com/rss/articles/CBMia0FVX3lxTFBRZlE0S0gwdXpLNzR3OXJFbl93NEJPdEZXVzNvR3U3alpQc2llOUZ5dWZhUzFwQkJtNThkTlZhb3ktS3FCZFJfWmRhSlV6TjhuV1h2ZlV1bW9Vd2tDek1PVUt1QmxDcXJyWkNV?oc=5
- 12/02 01:07 MediaTek has not canceled Dimensity 9700, but the chip may reuse its predecessor's design（Mezha） https://news.google.com/rss/articles/CBMiZ0FVX3lxTE00dXRvdzg4dHNvd2o1RWJTMGRvT25feTM3T2l3TDV0T0h6dkE3bi04bkhSeWhVbkFUNWlvWFY3LVhKcEFSZVNPOUd5VXg4QThYb0ZuTHM2bTdsYzZOSDNCWHpoNVBiTlnSAWxBVV95cUxNdFBrRDZkRDVKNXpVYVdITi05YXVIOVlBZkJPM0h4bHJ2Q1hHZklUaXFhaGpvYnVudE9UODNudXFOVFMtaVNYVm9rYnNGMS1mLUZrN0pYVmRXSVNmYXFwcnBjLTRZYjRMVkRlSEw?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-01 19:11）
- 預測機率：上漲 25%→42%（+17 個百分點）／盤整 19%→14%／下跌 56%→44%
- 規則分數變動較大：美元指數/美債10年 +2→-8、國際油價(WTI/布蘭特) +4→-1、美股四大指數(前一美股日) +0→+4、VIX恐慌指數 +3→+7、費半與台積電 +0→+4、Google(GOOGL)正規盤收盤漲跌 +0→+4
- 新出現的新聞標題：
  - [烏俄] 澤倫斯基讓步：願沿目前戰線停火與俄轉向外交談判| 中東戰火連綿| 全球 - UDN（11/30）
  - [美伊] 【即時新聞】中東衝突推升國際油價大漲逾4%，荷莫茲海峽油輪遇襲引發能源供應危機！ - CMoney投資網誌（12/01）
  - [美伊] 我們離第三次世界大戰比想像中更近嗎？ - The New York Times（12/01）
  - [美伊] 三戰比想像中更靠近？《紐時》：台海衝突恐把全世界捲入戰爭- 國際 - 工商時報（12/01）
  - [美伊] 【中東戰局】川普：已無意與伊朗達成協議| 國際 - 鉅亨號（12/02）
  - [美伊] 消息人士：以色列欲襲伊朗遭美方勸阻 - 中國評論新聞（12/02）
  - [美伊] 第三次世界大戰比想像中更近？二戰也是從區域衝突開始，《紐時》 為何點名台海成關鍵變數 - 風傳媒（12/02）
  - [美伊] 伊朗最高安全官員接受CNN專訪警告：若美國重起衝突將引發「經濟危機」 - Newtalk新聞（11/30）
  - [美伊] 美伊衝突升溫、全球石油庫存處低檔 未來庫存回補需求可望支撐油價 | 民視新聞網 - LINE TODAY（11/30）
  - [美伊] 伊朗威脅打擊美企在中東的數據中心(圖) - 看中国网（11/30）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**8/10**（共 14 次即時執行，同一天多次取機率平均；待驗證 1 筆）
- 滿 10 個交易日後顯示初步比對。任何時間手動執行都會被記錄。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 299.96 → 最新 297.76（-0.73%，盤後，12/02 08:59 台北）
- 博通(AVGO)：正規盤收 342.35 → 最新 341.07（-0.37%，盤後，12/02 08:59 台北）
- 高通(QCOM)：正規盤收 170.59 → 最新 170.65（+0.04%，盤後，12/02 08:58 台北）
- 已套用：Google +1.63%→+0.89%、博通 +5.41%→+5.02%、高通 -0.04%→+0.00%
- 標準版預測(不含即時資料)：上漲 42% ／ 盤整 14% ／ 下跌 44%

## 參考價位(情境，以目前價位 4160.0 計)
- 上漲情境：4300.0（+3.37%）／盤整：4162.0（+0.05%）／下跌：4057.1（-2.47%）
- 機率加權預期價：**4174.2（+0.34%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：費半(+0.72)、那斯達克(+0.27)、VIX變化(+0.16)、投信5日買賣超(+0.14)、美債殖利率變化(+0.11)
- 壓低「上漲」最多：WTI油價(-0.31)、布林位置(-0.24)、布蘭特油價(-0.23)、美元指數(-0.19)、20日區間位置(-0.14)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | -2,086 張 | -2 | -0.01 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | 2,873 張 | +2 | +0.14 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | -455 張 | +0 | +0.01 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 332 張 | +0 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.57%（5日 -0.16 個百分點） | -2 | -0.01 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,547 張（5日 -14.36%）／融券 45 張（5日 -28.57%） | +9 | -0.02 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.84x | +0 | -0.08 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 2/3 條之上 | +4 | -0.07 | 模型 |
| 9 | 技術 | RSI(14) | 54.9 | +1 | -0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=72, MACD柱=+1.37% | +6 | +0.14 | 模型 |
| 11 | 技術 | 布林通道位置 | +0.84 | +4 | -0.24 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 93% (0=低點,100=高點) | -4 | -0.14 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.22% / +0.81% / +1.31% / +4.71% | +4 | +0.25 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 19.3 (-12.30%) | +7 | +0.14 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | +0.73% | +3 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.33% / 10Y +0.131 | -8 | -0.08 | 模型 |
| 17 | 國際 | 美元兌新台幣 | -0.35% | +6 | +0.00 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX +4.71% / 台積電 +0.00% | +4 | +0.71 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | -0.04% / +5.41% / -1.42% / -0.82% | +1 | -0.09 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 8 則｜邊緣AI需求轉向本地運算 40 TOPS成市場分水嶺 - DIGITIMES（12/01） ｜ 慧榮科技加入NVIDIA MGX AI工廠生態系，為新一代AI基礎設施提供高可靠度開機儲存 - iThome（12/01） | +0 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 9 則｜聯發科（2454）做什麼？股價成功重返4000元，Q3財報優於預期，AI ASIC成長動能完整解析｜豐雲學堂2026 年 12 月 - 永豐金證券（12/01） ｜ EPS達標，股價卻跳水？用AI聽出法說會裡的「語氣溫差」 - 財訊（11/30） | +1 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +1.63% | +4 | -0.04 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 299.96 → 最新 297.76（-0.73%，12/02 08:59 台北） | -2 | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 19 則｜Google第10代TPU傳採客製HBM5聯發科被點名為底層晶片設計候選 - 鉅亨網（11/28） ｜ Google 攜手聯發科推進新 TPU 客製化 HBM5 基礎晶片，韓國憂心主導權弱化 - TechNews 科技新報（11/28） | +0 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 9 則｜Broadcom slides as Google reportedly trims TPU orders - Crypto Briefing（11/26） ｜ MediaTek Inc. (2454.TW) stock price, news, quote and history - Yahoo Finance Australia（11/30） | +0 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 無資料 | — | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | +5.15% / -3.37% | -1 | -0.54 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 10 則｜澤倫斯基稱願沿現有前線停戰美特使指蒲亭停火意願低｜20261130 公視晚間新聞｜ 公視新聞PNN - 公視新聞（11/30） ｜ 喊就地停火談判 澤倫斯基罕見妥協 / 中華日報 - LINE TODAY（11/30） | +5 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 23 則｜第三次世界大戰不遠了？專家示警：川普執政下全球衝突可能擴大成三戰 - 鉅亨網（12/01） ｜ 【即時新聞】中東衝突推升國際油價大漲逾4%，荷莫茲海峽油輪遇襲引發能源供應危機！ - CMoney投資網誌（12/01） | -2 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 46 則｜【即時新聞】美收緊AI晶片管制引爆地緣政治風險，輝達(NVDA)股價逆勢上漲1.37%！ - CMoney投資網誌（12/01） ｜ 馬來西亞拒絕限制外國企業投資半導體　安華強調避免選邊站 - 經濟日報（12/01） | -2 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 31 則｜Fed明年恐再升息！多家機構押注1月動手 花旗逆勢估降3碼 - Yahoo股市（12/01） ｜ 升息聲浪中逆勢下注：4,000萬美元期權押注美聯準會2027年底掉頭降息 - BigGo 財經（12/01） | -2 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 13 則｜聯發科（2454）做什麼？股價成功重返4000元，Q3財報優於預期，AI ASIC成長動能完整解析｜豐雲學堂2026 年 12 月 - 永豐金證券（12/01） ｜ 目標價6000元！外資預估「這ASIC龍頭」EPS衝刺73.43元傳洽談450億元聯貸搶攻客製化AI晶片 - FTNN新聞（12/01） | +1 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | -0.08 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.03 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.04** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。