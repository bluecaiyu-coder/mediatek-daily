# 聯發科(2454) 每日日報
產生時間：2026-12-23 13:34 (台北)　資料日：2026-12-22　收盤：3730.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 28% ／ 盤整 25% ／ 下跌 47%** → 略偏空（上漲−下跌 -19 個百分點），信心：中
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：+0.5
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：606；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**48.8%**(永遠猜最常見類別基準線：41.3%)
- 漲跌方向命中率(排除盤整日，共 499 天)：**62.1%**(永遠猜漲基準線：48.9%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 38 天；三分類命中 63.2%；方向命中 64.9%(n=37)

- 已驗證 38 天；三分類命中 24/38（63%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 33 次，命中 21 次（64%，95% 信賴區間 47%–78%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「略偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 28%／盤整 25%／下跌 47%，上漲減下跌為 -19 個百分點，判斷為「略偏空」。
  2. 模型的主要依據：推高上漲機率的是 當日漲跌（+0.10）、外資持股比例變化（+0.09）、K減D（+0.08）；壓低的是 5日漲跌（-0.24）、台積電（-0.22）、20日漲跌（-0.14）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3730.0，單日 -2.61%、近 5 日 +11.2%，位於近 20 日高低區間的 47% 處；近 20 日日波動 4.8%，約為近一年平均的 1.1 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：6,435 張；三大法人合計(依張數加總)：5,409 張。
  5. 規則化因子加權均分為 +0.5（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 62%（永遠猜漲 49%）；實盤有明確方向的判斷 21/33 次命中（64%，95% 區間 47%–78%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/23（13 則報導 → 13 個事件）
- 12/23 12:04 高股息ETF年終大換股！聯發科、日月光遭獲利了結 超馬芭樂揭法人對2027上半年的行情看法（鏡週刊Mirror Media） https://news.google.com/rss/articles/CBMiW0FVX3lxTFBRY0lLXzNiM3BmVFpBZDNXWjhXR242ai1IbFUycEpmTlBxUHJaTkNuaDRfTnJ0M0pyT2ZHN1VxRjdQUEZ5NTE4S3hfYjV1QzlQNEVRTS1iaFBEZUE?oc=5
- 12/23 12:03 昨天追高今1張最慘虧掉40萬元！聯發科盤中跌逾6% 分析師：別接刀（Yahoo股市） https://news.google.com/rss/articles/CBMipgNBVV95cUxQdURVbXlXLS04NmljUWZrUkhHTk43VktyaEJseDlwY29PNlRLbTV4bVp5N3Z4R2pWMGttdFRwNnFWNnhUbExReXJHMnA3anluaURDVV9lWVhIdVVIcHBuQzhwQmJJX1d0T1FNXzZ0UjJGMmVGNDUxN19hWWhVbDBGVGNCSGN5RWdFNkZ5WGVyYU1mZlFOekthZm8xOVpFVEkzTnZ4cXE2UW9WckUwdzhROG8zLVJJaEFudFpzVHo1c2x2aGZVYng1b2hYcmI2LW9tWjdUdzNUWlJYa3NmbnhzRHhwdTJsQVpIT2p5LVF1ZmZBanNFSWxxTzQ2SnRObnhsT3lMeEFaVm1PRjV4bHJ0bDRkdUgtTzB1U2dNY1BqYUVLOE1XbnJUZUFhWldVTHlyeWZMWmZ1TWJ4Q19fYmRlRDA4N2tNdFREQ3FxV2VKSERpNHNUQ1kzR0EwUzlWODRwcThmLWJoMVFxQ1RuWmRwT3VMckdobnhDdS1wTGd6Z293OUNoVTZQTThWTEZvTlNWM2tDSmRBNlpsV3BXN3NJRmVjYndvdw?oc=5
- 12/23 12:02 櫃買永續債今年度發行1300億元達標 聯發科明年有意願發債（壹蘋新聞網） https://news.google.com/rss/articles/CBMiggFBVV95cUxPd0Z4ZFJkVEttZXd1WU1sdUtpVDBnUUNLTHg2WDZRWW53Nl82NFFWYWszRlZYWl9JTVhOV0dVWU5EMGNhNHBhdlo1V19xZzJwRXp2Y1loWW5aLW9VdDNvcjVEUjB1czR5dFRSV0JuX0JJWmZ3bzhSSlcteUJBRm5qTFhn?oc=5
- 12/23 11:39 ASIC全員重挫！聯發科大跌5.5%狂炸181億元 世芯、創意同步跌停噴逾110億元（Yahoo股市） https://news.google.com/rss/articles/CBMioAJBVV95cUxQaG9JdHpuVEhBM09ycnpCZllJcU9CX3BGRGcyTmRGd3JqWHNfTlpBVlZRRVFZdmhkbnhJR0hJQUdEM0p3ZXhrMURFR2VNbE9tdnJvRlZ0MWlkQnY3aTRmUHpVa0c4eTJ4QzV5LWw5SVV1Q25mTW1va2JoSUZHQ2gxRTE0TDMtUExYVFI1QkdjZjB3a0x1TFR2bFF3QXVvUEpscEdhWkxCTldZdnhyZUJPSkdZT1JFSURfcXh3bVdFbDhWWWNBUDRDRFBPM3NDLXBVRGlYNHpOV0p3ZFB1R1dNcTJGb1lzLUpSdUN1UTYxclF0cmg3WjZVNDd4QndlU3dpTTdiaS1KTjl6eDRhSkF2eE9MVnQ5YVlaOEw2TWsyVlM?oc=5
- 12/23 11:24 台股年前能有行情？台積電聯發科、台達電欣興…14檔甜甜價浮現！名家喊話不該全然錯過：也別過度樂觀（Yahoo新聞） https://news.google.com/rss/articles/CBMi_wNBVV95cUxOakVTMGNMS0FjZWpNYnN5TGoyLXcyM1lfaTZTdW9xakhMem1tYTJyYnN4aWYwUmFjdVI4aWdKZW9yaGpNRnc2TXJhd1d2aVFpb3NFZEFtQkV0VGRqbkMzeXFnRmFlUEpGai1EU3lQN0t5OGtObTNWTHZmd21xZm1vLVAwc05kLXM0NXpNSk43V0V6OXZjMGJ0YVRJbm1ndlhGQkF0ZUpuWVduMm9MWFpsU0ZUSVdXQ0piZ1RSVUNJcGlISC1Wcl9sYXpEajZZLXQ2NUszZmhrOFlaOUhDSUhpTmozb0xJT3VHWUhSWkxzOGFpcFpJODJyWG1lbjZLWnJGTk9MV0ZRNmlmSlNsNHdTWnFQZEV6dW9MSm5nUWlHdXE5anBvTVdiUW5DNURWRThFSGhZRksySS1FODFfa3otUDIwRzQxYmtfT1ROM2MtX2VsTmY5bjVfcUIwOFBfWlJqZ0R2NS1RYkdCT3QtV1dUTEw0S2tOSkl0Q0MwVW84RlRUbnB2elZJYm5OYjhWYTd4a3Vvazl0dlozMG96eVY5Nk4xV3J1cGctTlV0YUVnamhyc0pqcXZTVFFueWFsaDJqTm1SZEdqRW5zNE9BbUg2RDVRZFN3aUprdUozMVpxREdrWjEwUzRuVWM2SDRJd0FLaDNiUDdKSks1QS1Pd0NN?oc=5
- 12/23 10:52 台積電、聯發科、台光電…定期定額買這6檔龍頭股！PCB女王揭2027年存股攻略：為何金融股先別碰？（今周刊） https://news.google.com/rss/articles/CBMigAFBVV95cUxPa1NJVThpSUU1SkR2SDF6ZlpXZlpOZE5sS2pNOW1RYW5ob21GS1RzZW5uVGZGYVhfenFCVDVXdEkzYVJvN00zSmRZOWVxSmN3bUg1alJ6SWJpTzAyQ2p5cnNvbzNxUzYzQ1BTM1MtRVFVaFFEb2dvR2NtNW9USU1IUQ?oc=5
- 12/23 10:48 聯發科在台要用債券籌資了！ 聯發科明年或首發公司債、永續債規劃中| 財經焦點（太報 TaiSounds） https://news.google.com/rss/articles/CBMiXEFVX3lxTE01SkNwaUtPc1dYRndOYkloNWZHTmxIMl9CMFp6VEtqWm80ZWZWNk55Y0RTZUNpSDFVTW5jUC1tYmN1RURkUE9jUXJmVnU4ZkcxUTVsNzgtLWxMRHNQ?oc=5
- 12/23 09:05 為什麼00918、00919不約而同砍掉聯發科？2027選股只看「3率3升」！9檔主動式ETF核心壓箱寶曝光（優分析 UAnalyze） https://news.google.com/rss/articles/CBMiVkFVX3lxTE1zVzR0cWkxUC1EaVZQUmtaUXRrUlFZMmJzMU9zV2RJbktUdzlSNmVQTl9vQ0hrNDBlZjdsbjVpZnFadDVFYXVvLXc1a3RXWjI5TXFpOGtB?oc=5
- 12/23 08:50 【別再只盯輝達！】ASIC超車GPU！聯發科、世芯、創意三大天王，誰是2027最大贏家？（鉅亨網） https://news.google.com/rss/articles/CBMiT0FVX3lxTE5Tcjh5ZlJxREVDQm9qa2lBYWJHQl9pcmhkWGtkam5GQVItMGVDdGZJZ2FmcVV4S3ZuTE5fSkhyQWs2VjZsV3BnSlhqYjZGYXM?oc=5
- 12/23 07:35 《投信賣超7-6》嘉基(369)、聯發科(358)、南茂(336)（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNMGdtcVVXY2p3SUtzeTZyNGNJekNXckJmV3NqQVVyV1BKNzlqVlZOOVlwRk8xdDl3WEhKaHdQQ2dLemszRFFERUZxZDhwZm9ZTEFXV3RfUHBpTnJLZ18zUFdDMEFCeGdFM1Z0QTRDaU1wejcxNlhlSzVEWTNscnNVVkJOaXZaSjNu?oc=5
- 12/23 05:17 2027年押寶誰？杜金龍點名8檔必抱潛力股世芯-KY、創意、聯發科…「千金組合包」通通買起來：哪隻漲就賣哪隻- 上市櫃（旺得富理財網） https://news.google.com/rss/articles/CBMiakFVX3lxTFBweldPeGFfQjFKREwwQnlxT3hXQnBtaFp2RmJ5TVkwNWotTU5SYjFnNERGVTV0cnJucVVCbFpHcVhjbE5rMElLQlRCa1NQamY0LVQ5bWd0UGVuVFV6YUIwRHZLSVlJV3QtMGc?oc=5
- 12/23 03:50 Taiwan’s Top 25 Brands Reach Record Value, Led by ASUS; MediaTek Rises to Second（International Business Times） https://news.google.com/rss/articles/CBMiakFVX3lxTFAxWVpObG1ZWHZGTF95Z0R5bTdCQnp0OEUwVkxZMG94cFQ1S3VETF9veXMzNDFZSVJMb0c1NjlzbzBucVRWRXp4dzRZSGZUMHFSLVlHN2V6akI1b29vMEk1VHRPa2kycnliSUE?oc=5
- 12/23 02:01 Redmi Note 18 and Note 18 Pro debut with bigger batteries, the Pro switches to MediaTek - GSMArena.com news（GSMArena.com） https://news.google.com/rss/articles/CBMixAFBVV95cUxQTm9TS2kxOFRua21UUXRLVDNybmpWaXF3ZXBOUGJIV29DWjI2dGNWNHZWY0tnMWxpWVJ4X09zU3p1Y0RCLVhrZjF4ZnVuZXZsaGlZcUhqa1k1SllIUWpZdTU2NGxUVlhoVVVTOEZBRXdOUGtSX2w0M25McUpERjdRQkdUUTFKcFM0c0Z2bkJtUzdCdzdzbkd5ei0tS2ZFMlpnQTE5SGJVSFkyaTQtRVo2U1hsSFNzMTMtY1I3VWxjdmpLcWds0gHAAUFVX3lxTE5ScVhVZ3MzZ2t4M0dnMUJEa3AtN19JcjdGeGhsakhmOHFNMjVlNzN5SmEzVzQtdTl4eGdzb3NUYnh5RWJESVNBU0dFeDdpZjFacGZPMXAtM0oyV3p3UVpXNHd1WGZpeXFoTDJpRVBKVnhWNnZvX1hBd2lRUUx3NWlDdUFYNVpKNS1iQ1ZUb3Bpc1dXTkdKRDkwNUJiZVhZQzFLaXBwdUNqcmQ2b2NmUFNHbTE3RWVTMWlvcFVKZHE3Vg?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-23 10:53）
- 預測機率：上漲 13%→28%（+15 個百分點）／盤整 18%→25%／下跌 69%→47%
- 規則分數變動較大：那斯達克期貨(夜盤參考) -6→-1、費半與台積電 -6→-2、美股四大指數(前一美股日) -3→+0、國際油價(WTI/布蘭特) -2→-4
- 新出現的新聞標題：
  - [烏俄] 耶誕停火前攻勢加劇 俄軍襲基輔電廠、烏軍首度以FP-7飛彈擊中俄目標 - 寰宇新聞網（12/23）
  - [烏俄] 俄羅斯｜希望新年恢復三方會談 暗示未來歐盟參與 - 香港經濟日報HKET（12/23）
  - [烏俄] 庫許納：歐俄先談妥新安全框架 美國才考慮對烏克蘭提供戰後安全保證 - 品傳媒（12/23）
  - [烏俄] https://forum.hkgolden.com/thread/8115372/page/1 - HKGolden（12/23）
  - [烏俄] FOCUS全球新聞／戰場外包！俄誘騙東南亞移工參戰 以暗中扶植巴勒斯坦民兵 - TVBS新聞（12/22）
  - [美伊] 伊朗、葉門叛軍聯手升溫中東戰火！國際油價急彈逾3％ - 自由財經（12/23）
  - [美伊] 新時代戰略硬通貨：能源如何改寫國際秩序 - 海基會兩岸經貿網（12/21）
  - [美伊] 彭博：伊朗戰爭推升中國依賴 從美國進口乙烷暴增近8成 | 太報 - LINE TODAY（12/21）
  - [美伊] 中東局勢升溫擾亂航運 布蘭特原油單週飆漲10美元衝上94美元 - 商傳媒 - SUN MEDIA（12/22）
  - [美伊] 傳內唐亞胡下台前擬攻伊朗因華府與以軍不支持作罷| 中東戰火連綿| 全球 - udn（12/22）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**17/10**（共 24 次即時執行，同一天多次取機率平均；待驗證 2 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 17 | 47% | 47% | 0.872 |
| 標準版（同一次執行，不含即時資料） | 17 | 53% | 53% | 0.886 |
| 排程版（僅計同日有排程預測者） | 15 | 87% | 87% | 0.734 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 289.89 → 最新 292.12（+0.77%，盤後，12/23 08:59 台北）
- 博通(AVGO)：正規盤收 388.83 → 最新 390.02（+0.31%，盤後，12/23 08:59 台北）
- 高通(QCOM)：正規盤收 161.79 → 最新 162.34（+0.34%，盤後，12/23 08:35 台北）
- 已套用：目前無可套用的即時資料
- 標準版預測(不含即時資料)：上漲 28% ／ 盤整 25% ／ 下跌 47%

## 參考價位(情境，以目前價位 3730.0 計)
- 上漲情境：3856.6（+3.40%）／盤整：3731.8（+0.05%）／下跌：3634.7（-2.56%）
- 機率加權預期價：**3720.8（-0.25%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：當日漲跌(+0.10)、外資持股比例變化(+0.09)、K減D(+0.08)、KD-K值(+0.08)、60日均線乖離(+0.07)
- 壓低「上漲」最多：5日漲跌(-0.24)、台積電(-0.22)、20日漲跌(-0.14)、量比(-0.14)、瑞昱(-0.12)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | 6,435 張 | +5 | +0.05 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | -1,671 張 | -1 | -0.05 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | 646 張 | +1 | +0.00 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 5,409 張 | +4 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.75%（5日 +0.42 個百分點） | +5 | +0.09 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,569 張（5日 -3.61%）／融券 31 張（5日 +14.81%） | +2 | -0.01 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.75x | +0 | -0.14 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 2/3 條之上 | +0 | +0.05 | 模型 |
| 9 | 技術 | RSI(14) | 49.6 | +0 | -0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=66, MACD柱=+0.51% | +6 | +0.15 | 模型 |
| 11 | 技術 | 布林通道位置 | +0.02 | +0 | +0.03 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 50% (0=低點,100=高點) | +0 | +0.02 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.00% / +0.00% / +0.00% / +0.00% | +0 | -0.01 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 17.4 (+2.06%) | -1 | +0.01 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -0.44% | -1 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.00% / 10Y +0.001 | +0 | +0.00 | 模型 |
| 17 | 國際 | 美元兌新台幣 | -0.27% | +4 | -0.02 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX +0.00% / 台積電 -2.28% | -2 | -0.25 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | +0.00% / +0.00% / -0.67% / +9.96% | +2 | -0.11 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 7 則｜MIC：2027伺服器出貨增溫 AI競局轉向實體應用與資安攻防 - 電子工程專輯（12/23） ｜ 美加強AI晶片管制　鈺創：短期波動但不擔心會泡沫 - 經濟日報（12/22） | -1 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 17 則｜1表比》信驊法說後慘摔跌停！法人估明年獲利翻倍、目標價卻最低：關鍵在2028年 - 旺得富理財網（12/23） ｜ 台達電（2308）做什麼？營收創歷史新高，股價現在是合理價嗎？從電源龍頭到 AI 資料中心布局一次看｜股市話題 - 永豐金證券（12/22） | +1 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +0.00% | +0 | +0.01 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | n/a（盤後資料取得失敗） | — | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 28 則｜目標價喊上5980元！「這檔」通吃Google TPU大單 2028年EPS衝298.9元 - 三立新聞（12/19） ｜ 聯發科傳擬混搭台積CoWoS與英特爾EMIB！Google TPU v10有望率先試水溫 - 鉅亨網（12/17） | -1 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 10 則｜Google Leads the World in AI Compute - Bismarck Brief（12/16） ｜ Broadcom Earnings Review: Strong AI Chip Growth Drives 2027 Guidance Higher - Morningstar（12/17） | +0 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 14 則｜Google Stock Has a $515 Target in Sight as Investors Begin to Recognize Alphabet’s AI Potential - Barchart.com（12/19） ｜ Alphabet After The Selloff: Better AI, Still A Demanding Price (NASDAQ:GOOG) - Seeking Alpha（12/18） | +1 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | +2.93% / +0.00% | -4 | -0.01 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 24 則｜耶誕停火前夕烏克蘭反攻收復400平方公里，重挫俄軍攻勢，歐洲隱憂戰爭外溢 - TNL The News Lens 關鍵評論網（12/22） ｜ 耶誕停火前攻勢加劇 俄軍襲基輔電廠、烏軍首度以FP-7飛彈擊中俄目標 - 寰宇新聞網（12/23） | +1 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 43 則｜伊朗、葉門叛軍聯手升溫中東戰火！國際油價急彈逾3％ - 自由財經（12/23） ｜ 要聞解說 - 艾森科特將首唔特朗普 尋求加強以美“特殊關係” 聚焦多重中東議題 - RFI（12/22） | -1 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 40 則｜美國祭史上最嚴晶片管制！美中休兵恐只剩關稅 習近平會再打稀土牌？ - 鉅亨網（12/22） ｜ 美國祭史上最嚴晶片管制！美中休兵恐只剩關稅 習近平會再打稀土牌？ - AASTOCKS.com（12/22） | -7 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 36 則｜【展望 2027 系列八】全球升息循環接近終點？2027 全球央行大解析！ - MacroMicro（12/22） ｜ 聯準會明年若再升兩碼將不利於經濟 林建甫：台股留意三大AI關聯隱憂 - 經濟日報（12/22） | -1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 33 則｜再熬2年才翻身！大摩重砍面板雙虎群創、友達最新評等1次看：它目標價慘淪「1字頭」 - 上市櫃 - 旺得富理財網（12/23） ｜ 友達股價被喊「1字頭」、群創目標價砍半…面板雙虎真有這麼爛？為何外資連4天賣它、卻加碼這檔2.3萬張 - 今周刊（12/23） | -1 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | -0.28 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.53** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。