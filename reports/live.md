# 聯發科(2454) 每日日報
產生時間：2026-12-09 15:35 (台北)　資料日：2026-12-09　收盤：3605.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 40% ／ 盤整 18% ／ 下跌 42%** → 方向不明（上漲−下跌 -2 個百分點），信心：低
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：-0.9
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：607；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**48.1%**(永遠猜最常見類別基準線：40.5%)
- 漲跌方向命中率(排除盤整日，共 497 天)：**61.0%**(永遠猜漲基準線：49.3%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 30 天；三分類命中 56.7%；方向命中 58.6%(n=29)

- 已驗證 30 天；三分類命中 17/30（57%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 26 次，命中 15 次（58%，95% 信賴區間 39%–74%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號不明，偏向「觀望」**（模型判斷「方向不明」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 40%／盤整 18%／下跌 42%，上漲減下跌為 -2 個百分點，判斷為「方向不明」。
  2. 模型的主要依據：推高上漲機率的是 布林位置（+0.24）、5日漲跌（+0.22）、當日漲跌（+0.14）；壓低的是 布蘭特油價（-0.21）、量比（-0.19）、20日漲跌（-0.15）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3605.0，單日 -4.50%、近 5 日 -8.2%，位於近 20 日高低區間的 31% 處；近 20 日日波動 6.2%，約為近一年平均的 1.4 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：-1,770 張（資料至 12/08）；三大法人合計(依張數加總)：-2,053 張（資料至 12/08）。
  5. 規則化因子加權均分為 -0.9（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 61%（永遠猜漲 49%）；實盤有明確方向的判斷 15/26 次命中（58%，95% 區間 39%–74%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有明確優勢，通常不是追價或重壓的時點，觀望是常見選擇。
- 已經持有：維持原部位並確認自己的停損停利條件即可，沒有足夠理由因為這一天的預測而大幅調整。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/09（13 則報導 → 12 個事件）
- 12/09 15:07 小資族最愛10大零股一表看！台積電、聯發科、0050、0056…20／30／40世代存股大不同- 上市櫃（旺得富理財網） https://news.google.com/rss/articles/CBMiakFVX3lxTE5GTzNhYmtGUUM4NUVXS1RzMURGM1JEeGZLWUMwZTRtRlBzenRDazR6Z0xWYUxBalJVTmR6WlBEY01rNjJoWlZoZy1sSkotbUstRGxNaEZhUXpxR0d4bk5md2QtSUxOc1dWZEE?oc=5
- 12/09 15:04 營收連2季翻倍 聯發科、世芯千金股發威 台系IC設計明年拚增45.9％（×2：Yahoo新聞、中時新聞網） https://news.google.com/rss/articles/CBMibkFVX3lxTFBzOXR6T0JQdUZ3LXIxNHVaOTR1bzlWNW9yU29DWXVCNVVYTWRldzZVTXVweXhCYlh2Y3k2N2s4MkZDSXdjUjJkaldGT1RwRmpQeEEwUjEtbjNaMHdJOERmOUtueE5DVjlmTFd5R1pn?oc=5
- 12/09 14:06 經長認台廠出貨延遲 台股收跌343點 聯發科、台達電暴跌（Yahoo股市） https://news.google.com/rss/articles/CBMi6wJBVV95cUxOZFdDVldFSmFia05sNGt0c0tIR3UxMndoUTBPeUx3azJYSzJWSENoMVNmX3BxaUNRRV9GMVFEU05QZUFOLWtjN0p2SnBVYXNyVzMxeUcwcW9zVnRNRktVZWRLQ2QxeTBwakFZYzBpTGl1X2U4UXJzOUhsanp6TU9aODRZRUsyNXU3eXliem1iUkhNa2ZmMkg0N2FlUGhhVXVYLUdwZnNXb3I0V0FfNDN4Skluc1JjeU9PYkZkdlVXMHhYWEw5Vm5PMGZ3Mkd3dnNwYXYzMzRjVE5lbTczMjRSeDhzU29JcTBQRGg1VmQ2T1pXTnhTdlB0Z0cwSWplRXNXTmpHeVV3c3FtYlc4cUM2dHl0SENQSkowcXdydEI2TDZZYjhtMHF6R0RudHZpREtHcVk2NDJNVUZpT25MRkhZczVoVTRKY2tVaHpUWnpRVzFsSUpoT3dGbno5X1h1WVpjQ0ZnanY1amVaUFE?oc=5
- 12/09 13:39 市場變化日報︱研華迎成長、聯發科遇瓶頸、昇達科再等一年？立即掌握26家企業的最新變化（優分析 UAnalyze） https://news.google.com/rss/articles/CBMiVkFVX3lxTE5WT1dPZjR6VWhIQWRuMWJKaWoyZmdpbTIwMVNqYldzc0VHMVVMdXJ2TlNaOVpKMEpKbHloQm5XbGpaVlBqc3k1S3doY0pfejI5b3c3bWtR?oc=5
- 12/09 13:39 台股收盤跌343點守住3萬8！台積電除息前夕連4跌聯發科挫4.5%、台達電跌逾3%、ASIC大廠逆勢收紅（FTNN 新聞網） https://news.google.com/rss/articles/CBMiS0FVX3lxTFA2a0J1a1VCaUc2VGlwSE5BeWpIUnF3RnUyQUZMMWFEemc1ZUVsMnF5bThJQVlMRlZmOUhENDBHeThIVGRTT3Q1UHR4dw?oc=5
- 12/09 13:30 ASIC產業｜比的不再是訂單 聯發科TPU一顆沒少，2028年獲利為什麼還是被下修？（優分析 UAnalyze） https://news.google.com/rss/articles/CBMiVkFVX3lxTE9Kd3JGbklfUnFMajgzemx3bzNxQ2pPUWZDMWViOXlIdk03cVZaSHUzSmQza0s0cHRySWNvR2hnT2VZNTNURWZyUV9uRHhQWXhVbXl4cUd3?oc=5
- 12/09 13:12 2454 聯發科 - 股市最新爆料，掌握股友們對眾個股股價、技術分析、新聞的第一手... - 股市爆料同學會（CMoney） https://news.google.com/rss/articles/CBMiWEFVX3lxTE5DQjd0M2FCUktXM0NkRkg3eWhBalZNOVJrOUdKcmJfZGNFUlhmLW1GRnlfTElOcFBwV2d6X1IxdGdTQVQ1a0xfYmw4QUJZelotY1BJNEhtQ2s?oc=5
- 12/09 10:30 全球手機晶片 Q3 出貨兩樣情！高通、聯發科雙雙下滑，三星 Exynos 逆勢成長（T客邦） https://news.google.com/rss/articles/CBMikgFBVV95cUxQeEMteFNKeGF5dm00YXhWN2QxanRMM0Q1MkE1RGtnUmpxNHNEdnFrZ0xJLWMydGFMemd4UG9ELWM3bUhiaGNmN2gzdHJoQk9fdmVfbnliMGxXTDc3TnVNd1RkT2QyV3RraXE2cnJ2cmxHd25FbC1lMkI1MEZVaXFiYncyMXJkWnQ5M1hmUkpvbHJOUQ?oc=5
- 12/09 10:01 台股開盤》量縮後遇賣壓、台積電、聯發科走弱、40K成多空關鍵（Yahoo新聞） https://news.google.com/rss/articles/CBMi8AJBVV95cUxQM1o0RlJSTnRGMm9ITnpFOVF4UE81WExuQmluYmVtekt3cVJTQWktYXlJWHdnelVGSkYwOTBMTUV4eW82V2hQWjJHY0JtRGh3cTdSSlJnbzZUYUlmc1p1MFlfODlwbWNiNXZ6dWJQSUI1NFEtU3JsY3Y1ZWJiS3FuOGc4amxpRVY2TTB0bnFrNF9MTGF2UWl4dWRrbTE5Vi1UekdtZXFXUnNRaTl5NU1FZ2YzbHZ2eDFSbGs5Nk4xbXV6TmZlUzI4WjVlZDQwUVdIU29hbFZweTZhMFozZGdYRlhZaUNkNkVvanhoQTN3bF9PZzdsbExTU2F4Q3U4TEZleHF3c3N2ckJWd0NqRzM1V01YZDNfQmNlb1RnWHQ2QnRfejlldHF0S3FKMU83V3A3dDFTR2NBckF0TTRlZjhJdG1sWXB0WFdSTGg1eTdqR3BJNjl1bUhxcmlsMUNlRWtINVItUDNDS0otMnFHWGNkag?oc=5
- 12/09 09:23 台股又殺盤？綠光開場死守3萬9！台積電下探2105元、鴻海、聯發科、聯電全走跌（Yahoo股市） https://news.google.com/rss/articles/CBMi_AJBVV95cUxPSTNiZ0ZSN2Q5RHAyQUZfenRtOThydWlVaC1FUWkyRDlPZlAtb19ZXzlWZFY2S2ExUHNJNWdPdnJLTGZXTV8wN2gwTTFWZWp6WmNPSzZwaGRfOW0yM3pKYmNCc0JOSTMxSEMxYnpQNHpIdjcyN3JSNjZrVmJvN0w1MHBoSXIwUnEyR1ZoRkNFUUg1RFp5Q1R4eHNHZ2tmWlJpc2s3WnoyTVNLcmZRS3NOSzdTWkstaGVaUkZwcTdyMVp2eDJSVUFTSnFGNHppbnhwYnp2akRJMTBoalpOSUItRllHb3BfVEc3LWFqY1RIblBwZTZjTjJNTnhGUzdZRmNteTlqbGE0eWlVdnNRVmoxUFJkVFB0OXVtX1VSZzRPRjk1Um00dnBZSUtkOTh6dXlUUmRFd3E2cl9EbmUtUEdkU0FwWkRsMEtsbmYwMnRvWm1DQ1o1QzZpNHh5RzJNb1pQX0xBdUJZaHBxUUFmNFp4TXgyRjNWb0Z5TUlqdQ?oc=5
- 12/09 05:03 Grinn, Canonical Bring Ubuntu to MediaTek Genio SBCs（www.embedded.com） https://news.google.com/rss/articles/CBMiigJBVV95cUxPUk5rY25oeVJORjFvZ2J4OThteFg2VUJ2OFhNYWxHd3RYRmFkcVdSSUhYcnlDbmN4Mm1UdG9lNHB6dUwycEd4SGpWNEl1QlE0TFpkWWh4clBzbFNvVWRUY01EMFBjdVBaSGhqT3ZWczJ5V3hwdkxTUklsUFBUcGRPckVZbGx4OVJSc0Z6T0pGSE50SGZZNWJMM0JBZV9XZ05BWXJYNG9ocUVWV0I0cmhoSXB2T3JpWTF3NkV1M0JBcTEzZEZ1LWd2MHQxdnk4VlFubllQbnBQbEc4WVFRSVlnUG9pdzFseDY3TFpxRUtFLVItaHp4U3ktSEFfcHpSckQ3VDM5Ukt4UnEzQQ?oc=5
- 12/09 03:00 ASIC市占蒸蒸日上外資看旺聯發科、創意、世芯利基全部說出來- 日報（工商時報） https://news.google.com/rss/articles/CBMiX0FVX3lxTFA0Z0NBUGNlR2FhZlVsSnUxWDhXNzc5QlktRXJoWWh6WlozTHRDblh5aU13VUZlYnRETzJrN3RlQ3ZBRFVXQWZKRFY3QUlDQmtxQkdLcXZYUXNpZldnWlJj?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-09 15:06）
- 預測機率：上漲 45%→40%（-4 個百分點）／盤整 17%→18%／下跌 38%→42%
- 新出現的新聞標題：
  - [烏俄] 貝安德晤澤連斯基 同意向烏克蘭提供更多長程導彈 - Now 新聞（12/07）
  - [美伊] 消息：伊朗受襲後 中共專家助恢復軍工生產 - 大紀元時報香港（12/09）
  - [美伊] 伊朗戰火引爆能源危機！全球煉油廠遭重創　美國家庭多花近7萬 - 三立新聞（12/07）
  - [美伊] 美海軍9航母打擊群今年14起自殺、124起未遂 水手心理健康急遽惡化 - 梅花新聞網（12/09）
  - [美中] 川普揚言對晶片課高關稅，韓國：赴美投資應由企業決定 - TechNews 科技新報（12/09）
  - [聯準會] 【即時新聞】川普要求降息喊出25%經濟成長，標普500指數ETF(SPY)遇升息決策考驗！ - CMoney投資網誌（12/09）
  - [聯準會] 美Fed料升息1碼迎年底決策 輝達黃仁勳本週赴國會作證 | 民視新聞網 - LINE TODAY（12/09）
  - [聯準會] 川普想讓美國利率全球最低！親信美女助理寄信施壓聯準會降息 - NOWnews今日新聞（12/09）
  - [營收法說] 台積電深度分析：AI泡沫論四起，被市場誤讀的賣鏟人 - TradingKey（12/08）
  - [Google TPU(英)] Broadcom Soars 14% in a Week as Morgan Stanley Picks It Over Nvidia. Bernstein’s Rasgon: “At Least Broadcom Is Cheap” - TIKR.com（12/02）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**11/10**（共 18 次即時執行，同一天多次取機率平均；待驗證 1 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 11 | 45% | 45% | 0.906 |
| 標準版（同一次執行，不含即時資料） | 11 | 55% | 55% | 0.928 |
| 排程版（僅計同日有排程預測者） | 10 | 90% | 90% | 0.739 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 284.52 → 最新 284.16（-0.13%，盤後，12/09 08:59 台北）
- 博通(AVGO)：正規盤收 312.07 → 最新 310.83（-0.40%，盤後，12/09 08:59 台北）
- 高通(QCOM)：正規盤收 156.66 → 最新 156.40（-0.17%，盤後，12/09 08:46 台北）
- 已套用：Google +0.00%→-0.13%、博通 +0.00%→-0.40%、高通 +0.00%→-0.17%
- 標準版預測(不含即時資料)：上漲 40% ／ 盤整 17% ／ 下跌 42%

## 參考價位(情境，以目前價位 3605.0 計)
- 上漲情境：3726.3（+3.36%）／盤整：3606.7（+0.05%）／下跌：3514.2（-2.52%）
- 機率加權預期價：**3616.0（+0.30%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：布林位置(+0.24)、5日漲跌(+0.22)、當日漲跌(+0.14)、20日區間位置(+0.11)、5日均線乖離(+0.10)
- 壓低「上漲」最多：布蘭特油價(-0.21)、量比(-0.19)、20日漲跌(-0.15)、KD-K值(-0.14)、VIX水準(-0.09)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | -1,770 張（資料至 12/08） | -1 | -0.01 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | -217 張（資料至 12/08） | +0 | +0.00 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | -66 張（資料至 12/08） | +0 | +0.01 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | -2,053 張（資料至 12/08） | -2 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.43%（5日 -0.14 個百分點） | -2 | -0.01 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,927 張（5日 +3.60%）／融券 42 張（5日 -6.67%） | -2 | -0.02 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.66x | +0 | -0.19 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 0/3 條之上 | -3 | +0.17 | 模型 |
| 9 | 技術 | RSI(14) | 44.0 | -2 | +0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=27, MACD柱=+0.08% | -4 | -0.18 | 模型 |
| 11 | 技術 | 布林通道位置 | -0.55 | -3 | +0.24 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 27% (0=低點,100=高點) | +2 | +0.11 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.00% / +0.00% / +0.00% / +0.00% | +0 | -0.01 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 21.8 (+0.00%) | +0 | -0.09 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -0.87% | -3 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.08% / 10Y +0.000 | +0 | -0.05 | 模型 |
| 17 | 國際 | 美元兌新台幣 | +0.16% | -3 | +0.01 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX +0.00% / 台積電 -0.47% | +0 | -0.09 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | +0.00% / +0.00% / -2.55% / -1.80% | -2 | +0.08 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 17 則｜鈺創推AI記憶體/邊緣機房，搶日歐通訊案 - 台視全球資訊網（12/09） ｜ 高盛首度納入15家台灣半導體股！點名6檔買進、世芯目標價5774元上漲空間37% - 鉅亨網（12/09） | +0 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 8 則｜龍頭換人當？野村、麥格理、大摩齊點「3檔黑馬股」：目標價最高9600元 輝達雜音湧現ASIC族群成最大贏家 - FTNN 新聞網（12/09） ｜ 思科飆漲5.76%收117美元！AI網通、後量子資安雙題材 台灣供應鏈一次看 - 理財周刊（12/09） | -1 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +0.00% | +0 | +0.01 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 284.52 → 最新 284.16（-0.13%，12/09 08:59 台北）（即時版預測已套用） | — | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 31 則｜Google 奪 Meta TPU 租賃大單 金額上看數百億美元 合作夥伴聯發科有望大進補 - 經濟日報（12/03） ｜ 聯發科或成合作夥伴！Google TPU v10傳導入512GB HBM5 - 加密城市CryptoCity（12/05） | -1 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 11 則｜MediaTek's Google TPU lifeline eludes Taiwan peers as 2027 PC, smartphone outlook slumps - digitimes（12/07） ｜ Google’s 9th-Gen TPU: CoWoS vs EMIB-T, 0 Confirmed - shattered.io（12/07） | -1 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 11 則｜Alphabet: TPUs Just Found Their Anchor Tenant (NASDAQ:GOOG) - Seeking Alpha（12/04） ｜ Key facts: Alphabet 2026 capex >$200B; Jefferies Buy; TPU sales grow - TradingView（12/02） | +0 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | +0.18% / -2.50% | +2 | -0.22 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 8 則｜波蘭總理圖斯克北京晤習近平 - Singtaousa（12/08） ｜ 俄烏戰爭歐洲入場・四｜除了「拖到2029年」，法國還有什麼謀算？｜劉燕婷 - 方格子 - vocus.cc（12/07） | +1 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 35 則｜美國稱封鎖即將切斷伊朗全部石油出口，GDP或萎縮25% - 群益期貨（12/08） ｜ 海灣國家正在尋找新出路：美國安全承諾還能依靠嗎？ - 鉅亨號（12/09） | -1 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 22 則｜川普揚言對晶片課高關稅，韓國：赴美投資應由企業決定 - TechNews 科技新報（12/09） ｜ 黃仁勳風波背後 美中產業政策差異如何影響科技競爭？ - 經濟日報（12/09） | -1 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 75 則｜川普幕僚致函聯準會理事要求降息罕見直接施壓央行/ 國際 - 中央社 CNA（12/09） ｜ 川普趁Fed決策前高喊降息、傳助理罕見發信施壓- 新聞 - MoneyDJ（12/09） | +1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 16 則｜資本支出見頂了嗎？高盛最新半導體報告曝 15 檔 ASIC、CPO 概念股，台積電等目標價一次看｜股市話題 - 永豐金證券（12/09） ｜ 龍頭換人當？野村、麥格理、大摩齊點「3檔黑馬股」：目標價最高9600元 輝達雜音湧現ASIC族群成最大贏家 - FTNN 新聞網（12/09） | +0 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | +0.23 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.04** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。