# 聯發科(2454) 每日日報
產生時間：2026-12-03 11:30 (台北)　資料日：2026-12-02　收盤：3925.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 26% ／ 盤整 22% ／ 下跌 52%** → 明顯偏空（上漲−下跌 -25 個百分點），信心：中
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：-0.1
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：606；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**50.0%**(永遠猜最常見類別基準線：41.4%)
- 漲跌方向命中率(排除盤整日，共 495 天)：**62.2%**(永遠猜漲基準線：49.5%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 26 天；三分類命中 53.8%；方向命中 56.0%(n=25)

- 已驗證 25 天；三分類命中 13/25（52%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 22 次，命中 12 次（55%，95% 信賴區間 35%–73%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「明顯偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 26%／盤整 22%／下跌 52%，上漲減下跌為 -25 個百分點，判斷為「明顯偏空」。
  2. 模型的主要依據：推高上漲機率的是 Google股價（+0.18）、當日漲跌（+0.18）、投信5日買賣超（+0.11）；壓低的是 費半（-0.44）、高通（-0.21）、布蘭特油價（-0.20）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3925.0，單日 -5.65%、近 5 日 +7.7%，位於近 20 日高低區間的 71% 處；近 20 日日波動 6.7%，約為近一年平均的 1.5 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：547 張；三大法人合計(依張數加總)：2,327 張。
  5. 規則化因子加權均分為 -0.1（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 62%（永遠猜漲 49%）；實盤有明確方向的判斷 12/22 次命中（55%，95% 區間 35%–73%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/03（29 則報導 → 16 個事件）
- 12/03 11:24 聯發科卡位台積電COUPE 攜Ayar Labs光引擎定案（×2：Yahoo新聞、緯來新聞網） https://news.google.com/rss/articles/CBMijwJBVV95cUxPMm91MnUyRjlZVUN2dHF2ellXZ2hhVDJvZ3hudEh3cVk1QUExODdoNGsxczh5dm1SZmJ3MXN4ZlNUMl9idGstTnlVaUtrNjdtWFpTU2daOHJfbVdHY1c0TURqMEQ5ZllCMjVyWUdNTnl0WDNuTnpVa1NZMDU4MXN5RzlQeVQ4UFBDbFNvWlBlTVhKOEVQRFR2WHRhRmMzMGJOMVRPT0tYNnQ4ZzV0Y0liMG5DTXBhVHczRDVKUGlMazZOblk5MUQwUF9vTmNuazN2VGZrVnF5R1VIcFlsdllNemlQUFhFMGhTQWQ3TWJRbFYtaDdYQ1NiZmNPVkdoRXAzNy1vcHYybEpIMFgtelJB?oc=5
- 12/03 11:11 輝達2028年營收恐衰退18％！專家揭AI洗牌劇本點名台股4大族群、聯發科等受惠股- 上市櫃（旺得富理財網） https://news.google.com/rss/articles/CBMiakFVX3lxTE96YXJNY2lhdXlKOXdEOTFCRk1HU0Rwclk5OXNlX1JtSVlvMlVodlRuQXNsT2F4WmtRWE1ES0dXM1hndE90VkMyNlE5NVljUmlQMGxUajBtSHJNS29Fc2NHMGxpdjVKcnpzVnc?oc=5
- 12/03 11:05 《半導體》聯發科搶灘矽光子戰場！CPO、NPO雙線布局迎重大突破（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNaTI1RU5iU1N1WGp5a0ZEcHhDYWt3VEt5U1FrQmJaaUZjY2diZktuNGMtdE54T2FSNm5RRHhGNlVLeGlVeWRReFZDNzdGV3dYU2RTM1NGSURNOUJ0MnZfRWNqMlZWVDZ3S1hHeTZKZlBuT25neHJiSEFSV21fMklOT1pGcVJBRnh2?oc=5
- 12/03 10:54 愛立信攜手聯發科技與T-Mobile，完成全球首例跨供應商Pre-6G聯合實地測試（×2：Ericsson、鉅亨網） https://news.google.com/rss/articles/CBMi7gFBVV95cUxOajdFa01KeHphZV9Ed3RKUUw2V2ppc3ltM1F6aFBvbGp1bTVyX3FnSExoXzFQNGpxekxReHh3VElzOTNtNGV4cXc3bzVpZDVPWEdIMkl4ZEU1d0hCNW5QSC10SHQ2NThQbzI5RzBVdHVsZWJWNFlWamliSzVtRHFJTG4xZ29hQjVkaVY0eDdyOHA5Q3dSR1o1U0V5R0Z4RXpSWjdsal9pb0JMMWdEWUtCU1ZpRGdHWURJcWlFWUNLVlhUSzdvYl8yTGhfWEFWVFB1ZFp0MWVzMG4wWVh1bTBrVm16ZndEcnEwbmZzM0VB?oc=5
- 12/03 10:50 Ayar Labs攜手聯發科 於台積電COUPE平台完成多款光學引擎設計定案（×6：BigGo 財經、DIGITIMES、MediaTek、Yahoo新聞、經濟日報、鉅亨網） https://news.google.com/rss/articles/CBMiT0FVX3lxTE4xVThjSVYyYVk1NWdPRmVMVFA0YXdIQkxsUmYwMWkyY3d2RnhqSnNXTlpaWkVodXAwT3AxSjJjQkpsSm1lZ0xlb2Z6ODZ0OEk?oc=5
- 12/03 10:26 聯發科攻上4,160元 009803成分股帶頭 年底再領0.48元配息（Yahoo新聞） https://news.google.com/rss/articles/CBMiwgJBVV95cUxQVEJzWUZWYkFndnhKaFJsckpnaC05bncweUdJdElIeWdWck4yVG8xb28wN3RUWEpNZHZxMXdyQ1VCLTRaM0tUeG4yaG5KQUFMZkh6TV8xLS1fWHhXZ1R0YlBFWDA1YXh3ZmltQUcwZVFJcndFY283RXRSTTVpN0R6ckhDRG5hV3VQakhtdUw3N0hFRFpVcWxMSEs3SG5xWjlhR3UwdGlNMTlQei1UVm4xRlNGeWxQc21uWDhWNGFXN29jV05VRTYtajZBdU5WQkFVZ1RSTTVqT2RJdXljWHJPaXFkYldRcEVXY2RseUNuZzBhc1RzMjlUU2FmcEF0aS1lMVQ4azVKcWVYQ3JDNDVSWnV1T0ZQX2UyYjNUcEFyQWE1eV9KdklweHR1NWZ2S05uVnMxT2k1NllEY1JscDFxQU5R?oc=5
- 12/03 09:54 聯發科攜Ayar Labs　完成台積電平台光學引擎設計（經濟日報） https://news.google.com/rss/articles/CBMiX0FVX3lxTE9xd1dyX0xYcnhLVzhqbDF1TlFsZDhMOVRCeWlLRndFdlNfdHpRNG1sTUtOYkd3UGRHclNTT21HbzlwUnVrU2FkdGdURGIzaU01RlZJa21mSk1tMjZQU3NJ0gFfQVVfeXFMT3F3V3JfTFhyeEtXOGpsMXVOUWxkOEw5VEJ5aUtGd0V2U190elE0bWxNS05iR3dQZEdyU1NPbUdvOXBSdWtTYWR0Z1REYjNpTTVGVklrbWZKTW0yNlBTc0k?oc=5
- 12/03 09:51 聯發科攜手 Ayar Labs 推進光學引擎，多款採台積電 COUPE 平台開發產品完成設計定案（TechNews 科技新報） https://news.google.com/rss/articles/CBMilgFBVV95cUxOd3dSOVNJWW01SlZqbXgtZGhXMVRWRjZBeUZkVEZtdWt4MHlSc1l4ZkloMGFUNE10N1F2Vm9McmV4aWd0Y2tPeVhrU0VMaFZqSWJpTGljY183MWN5d2w4MU9POWVfcnBOVDRObGdyd0UtLVRZdnExaEo3Yy1jN3VGVG9ab293RmhqMEtvLWZfOXg1YmxEanc?oc=5
- 12/03 09:23 台股陷41K保衛戰！台積電失守2300元、聯發科同走弱 台達電獨強飆近4%（Yahoo股市） https://news.google.com/rss/articles/CBMilgNBVV95cUxNSlNqLVM1Z2xXWHVocXdTbTVLT0R0VlhOXzBDeUxhdTlQTVYxazgzRUtCWmIxTHhqcUJHNWg2LXQ0V0pkQ0xfTEUtT1QwNlA4RUV4am9pWXRoYlhuS1RKNXJ1a0loZEM2Q2VRUGFRTXZzaU02YTlvYzZEeFV6eXNrUjhPNUpEZnRtdmc4Z19kOWlnU3QzVnZFMlptaWdyYnRaekt5RjFWYUZERFFBMGFGWE9PMWhqZUdWNml4N1lmbkh5YXJhUXp5WGdrRXl6VjlianlMTTh6VF9ZdXRNTFdWd1Y2RmJONG1pd1Jsemx2d2FnQTZfZjNlSF90Ym1aV3VrUG8yTTJid3A3d3RvZEZxVjhfVnZscWltYk9RNGF2R0c4dG9QaHNKZVdGTEUxSENuUjVZeGhpNGNWQWpObVRXc1Zhci14RWxKWGtPRWNWNmZkdEFTbmtIQllGc1RTTmMwQmprZVN6cW0yT05sdVpKaWNxZDJUbk4wVTAycnljTFVmMzJiSmxVSGl6V1dKT2UxVUJGZ3lR?oc=5
- 12/03 08:10 TWA00 加權指數- 聯發科賺60=15倍~20倍本益比合理股價900~1200？ - 股市爆料同學會（CMoney） https://news.google.com/rss/articles/CBMiWEFVX3lxTE1BUGNadUNYSmw4QXJRd1V5Qlgzd3JUVVZyb1NUME5DRndpZG1obXB0azNrZldfZFBCdXdTTFNTejBqaFF1SDFqUk0tbmx5cUp5YjBHbFgyTFk?oc=5
- 12/03 08:00 DIGITIMES：誰與Google、聯發科爭鋒ASIC？AWS外售自研晶片攜世芯猛攻（×3：DIGITIMES、富聯網、聚財網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNY2RiaFNGSzJPZEV3eHRqdktqWjExbkViT2dMeFk1UVUzODY0ckNwTmcyREJwOERTWmpraFZGMWtZeTFFYnBvTkZETVJZY2NwOGlVQm5Hd0tCbWVHWGc5bmNmenFDUTJBUDlCLXlBaFpyaWlFdjdZQU9JMHlfdHB0eEhTeG1DZUho?oc=5
- 12/03 08:00 Ayar Labs and MediaTek Collaborate to Tape Out Portfolio of Optical Engines on TSMC’s COUPE Platform（×3：01net、News-Press NOW、The Joplin Globe） https://news.google.com/rss/articles/CBMivgFBVV95cUxOYVRScEFLZ096dXdFTGxjaUZNUzdxQkh4Q1U4WFZqM0JiZUNMQ3luTU51eFRlVklEZ084RTM5dS1ZT3RTNE1xQlNPX0p4SUd2WEdrbm52bkZiNnc5YjJESHBJRTU1d1kxRGFVb2tfU2NTcnpPTFQxdzFXbkpBQ0MxSWo3WUtnUUlTVUVxejZOekJIMlE5R3h6Z0hWR0hMOHl0VFREZFlMRXdyTEl0VGNsWWM3N0xJS0ZtcDd3M0RB?oc=5
- 12/03 08:00 2454 聯發科 - 上上週我融資沒斷，差點畢業- 股市爆料同學會（CMoney） https://news.google.com/rss/articles/CBMiWEFVX3lxTE8wXzZUN1VscGlGY1ZQMDFPdzRRUUp1Z2dzSHJsS0dKRXpzUW5RcU44aGt4dzhMTHNqMV9PNlExUGNvWnRnc1EzN1k4dVVncExJTkJzbUhqdGU?oc=5
- 12/03 07:04 個股：皇翔(2545)12/2取得聯發科股票152張，每股均價4,119.14元（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxPYkdONXF6VEcxTmRLUzl2NVFjekpLVDRTU2ZBLXNBU0Zmd1FWbXZUeUF4M0JXTElwS2Z1VmEzYUo3WjkwWTl6ZnAxV000Y0tHcnloQkxMaG5UR3I3eF9hWHN2bVpJeVBldjlFeFAwcHRMeE5jVXpEelVjOXBudFJQMDNiQk8wMDNX?oc=5
- 12/03 05:21 Ayar Labs and MediaTek Tape Out Optical Engines for AI Scale-Up（×3：Crypto Briefing、Unite.AI、www.tokenpost.com） https://news.google.com/rss/articles/CBMijgFBVV95cUxOZ3VveFp2T09yS0t1dEhHT1hkMnUycjdIVU44WTg1S3hTWDlpdXNTQnJuOWpoak90eUdyS2lpVXk3UnpmeXk4dVhUNU1Ha3RQQTJDS3NFbF9QTm1aNGxseE5xNlRmUHVUSXcydzdfamdDcG9yT2NTWHJNUGx2SUYxRzBfVVVKNEtVT2pzNGpn?oc=5
- 12/03 05:00 Ayar and MediaTek say TSMC is all ready to start cranking out next-gen optical engines（The Register） https://news.google.com/rss/articles/CBMi2gFBVV95cUxPa1dTN3hQMml6cU9aRW5aTzdjRDZSdHBQd1Atd3ZZMjR3d0JVRW1NUG5Ybjd5bnRqVmZKUHBJQnlYeDNWdmRWLVN6MGo0dFZRZ1lCejk0S193X3FRRUJMM0I2NUNyYkV5ZjlGbzdUUVpmZnlfeDdoNVFHcW1DUGwtM2xTeFJfY0xzb2VYQWgyVFVsT1p3TXAxMmQ5Y1JuaVJsRnFxOXRFRmpyN0d4aXRlamlaS09aR3N4X0pBSTJZV2doRzM2WXoyOEU5NW9hR2I2dG1rOTJfdXBoZw?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-03 01:51）
- 預測機率：上漲 34%→26%（-8 個百分點）／盤整 12%→22%／下跌 54%→52%　※資料日已不同(新交易日)
- 規則分數變動較大：融資融券餘額變化 +9→+3、VIX恐慌指數 +8→+2、美股四大指數(前一美股日) +5→+0、美元指數/美債10年 -8→-3、Google(GOOGL)正規盤收盤漲跌 -1→-6、相對5/20/60日均線 +4→+0
- 新出現的新聞標題：
  - [烏俄] 俄烏戰爭｜德國基輔大使館遇襲 堅定支持烏克蘭 - 香港經濟日報HKET（12/03）
  - [烏俄] 克里米亞大橋遇襲後 俄方：黑海停火不可能 - Rti 中央廣播電臺（12/02）
  - [烏俄] 【俄烏戰爭】俄羅斯發動襲擊| 國際 - 鉅亨號（12/03）
  - [烏俄] 美方稱俄烏停戰磋商有進展 庫許納：近期提研擬方案 - 公視新聞（12/02）
  - [烏俄] 烏克蘭提議黑海停火 俄羅斯怒批克里米亞大橋遇襲免談 - 民視新聞網（12/02）
  - [烏俄] 俄烏戰爭歐洲入場・三｜擴軍抗俄的德國，正面臨「極右」掣肘？
｜劉燕婷 - 方格子 - vocus.cc（12/02）
  - [烏俄] 魯比奧警告俄烏戰事或進一步外溢 - Now 新聞（12/02）
  - [烏俄] 札波羅熱核電廠遇襲第28次雙線斷電 俄提議周末局部停火搶修 - 梅花新聞網（12/02）
  - [烏俄] 澤倫斯基與北約研商安全保障 俄提議核電廠局部停火 - Taiwan News（12/01）
  - [烏俄] 俄軍寒冬射彈攻擊基輔 澤倫斯基：至少5死數十傷 - 世界新聞網（12/01）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**9/10**（共 16 次即時執行，同一天多次取機率平均；待驗證 1 筆）
- 滿 10 個交易日後顯示初步比對。任何時間手動執行都會被記錄。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 291.76 → 最新 290.49（-0.44%，盤後，12/03 08:59 台北）
- 博通(AVGO)：正規盤收 339.97 → 最新 336.18（-1.11%，盤後，12/03 08:59 台北）
- 高通(QCOM)：正規盤收 166.47 → 最新 165.98（-0.29%，盤後，12/03 08:46 台北）
- 已套用：Google -2.78%→-3.21%、博通 -0.44%→-1.55%、高通 -2.38%→-2.67%
- 標準版預測(不含即時資料)：上漲 27% ／ 盤整 21% ／ 下跌 52%

## 參考價位(情境，以目前價位 3925.0 計)
- 上漲情境：4057.1（+3.37%）／盤整：3926.9（+0.05%）／下跌：3827.3（-2.49%）
- 機率加權預期價：**3910.0（-0.38%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：Google股價(+0.18)、當日漲跌(+0.18)、投信5日買賣超(+0.11)、台積電(+0.09)、KD-K值(+0.09)
- 壓低「上漲」最多：費半(-0.44)、高通(-0.21)、布蘭特油價(-0.20)、美元指數(-0.15)、5日漲跌(-0.14)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | 547 張 | +0 | +0.01 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | 2,202 張 | +2 | +0.11 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | -423 張 | +0 | +0.00 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 2,327 張 | +2 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.48%（5日 +0.00 個百分點） | +0 | +0.01 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,773 張（5日 -5.53%）／融券 41 張（5日 +32.26%） | +3 | -0.00 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.91x | +0 | -0.06 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 2/3 條之上 | +0 | +0.06 | 模型 |
| 9 | 技術 | RSI(14) | 50.2 | +0 | +0.01 | 模型 |
| 10 | 技術 | KD與MACD | K=68, MACD柱=+1.37% | +4 | +0.11 | 模型 |
| 11 | 技術 | 布林通道位置 | +0.29 | +1 | -0.06 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 68% (0=低點,100=高點) | -2 | -0.05 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.63% / -0.04% / -0.45% / -2.59% | +0 | -0.15 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 18.4 (-4.57%) | +2 | +0.05 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -0.31% | -1 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.26% / 10Y +0.022 | -3 | -0.14 | 模型 |
| 17 | 國際 | 美元兌新台幣 | +0.09% | -1 | +0.00 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX -2.59% / 台積電 +1.32% | +0 | -0.34 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | -2.38% / -0.44% / +1.00% / -0.14% | +0 | -0.16 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 10 則｜受惠 AI 晶片測試需求放量！英柏得 12/18 掛牌上市、競拍底價 36 元 - TechNews 科技新報（12/03） ｜ 邊緣 AI 翻轉晶片商機 東南亞半導體供應鏈迎新局 - Yahoo股市（12/02） | +0 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 3 則｜聯發科（2454）做什麼？傳洽談450億聯貸案，股價成功重返4000元，AI ASIC成長動能完整解析｜豐雲學堂2026 年 12 月 - 永豐金證券（12/02） ｜ (4442)竣邦-KY法說會 2026/12、竣邦-KY財報、竣邦-KY展望、竣邦-KY財報投資亮點｜理柴知道:法說最速報! - 方格子 - vocus.cc（12/02） | +1 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | -2.78% | -6 | +0.18 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 291.76 → 最新 290.49（-0.44%，12/03 08:59 台北） | -1 | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 17 則｜Google 攜手聯發科推進新 TPU 客製化 HBM5 基礎晶片，韓國憂心主導權弱化 - TechNews 科技新報（11/28） ｜ Google第10代TPU傳採客製HBM5聯發科被點名為底層晶片設計候選 - 鉅亨網（11/28） | +0 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 5 則｜MediaTek Inc. (2454.TW) stock price, news, quote and history - Yahoo Finance Australia（11/30） ｜ Google Reportedly Picks Intel’s EMIB-T Packaging for Its 9th-Gen TPU. Good News for Intel’s Foundry - TIKR.com（11/30） | +0 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 17 則｜Google AI Infrastructure Chief Rejects Claims Chip Sales Weakened Its AI Position - BigGo Finance（12/02） ｜ Key facts: Alphabet 2026 capex >$200B; Jefferies Buy; TPU sales grow - TradingView（12/02） | +0 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | +0.65% / -2.45% | +1 | -0.25 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 17 則｜俄烏戰爭｜德國基輔大使館遇襲 堅定支持烏克蘭 - 香港經濟日報HKET（12/03） ｜ 克里米亞大橋遇襲後 俄方：黑海停火不可能 - Rti 中央廣播電臺（12/02） | +1 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 28 則｜【中東戰局】川普與以色列反對派領導人首次通話，對納坦雅胡造成打擊/ 國際 - 鉅亨號（12/03） ｜ 美國戰略石油儲備降至44年低點 因應中東衝突釋油恐削弱抗風險能力 - 商傳媒（12/03） | -1 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 25 則｜【蔡明芳時間】美中關稅與晶片出口管制 - Rti 中央廣播電臺（12/02） ｜ 美緊縮東南亞晶片出口 百億資料中心融資急凍衝擊電力佈局 - 理財周刊（12/02） | -2 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 24 則｜市場還在等下周Fed升息 已有交易員下重注押明年底前降息 - 鉅亨網（12/02） ｜ 下周才準備要升息...竟已有人押注 Fed 最快2027年底降息？！ - 經濟日報（12/02） | -1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 9 則｜聯發科（2454）做什麼？傳洽談450億聯貸案，股價成功重返4000元，AI ASIC成長動能完整解析｜豐雲學堂2026 年 12 月 - 永豐金證券（12/02） ｜ 台達電漲停原因找到了！小摩「1原因」喊加碼 最新目標價曝光：再漲74％？ - 旺得富理財網（12/03） | +0 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | +0.03 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.03 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.67** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。