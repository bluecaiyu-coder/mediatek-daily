# 聯發科(2454) 每日日報
產生時間：2026-12-22 14:41 (台北)　資料日：2026-12-22　收盤：3730.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 23% ／ 盤整 25% ／ 下跌 51%** → 明顯偏空（上漲−下跌 -28 個百分點），信心：中
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：+0.7
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：607；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**48.6%**(永遠猜最常見類別基準線：41.2%)
- 漲跌方向命中率(排除盤整日，共 500 天)：**61.2%**(永遠猜漲基準線：49.0%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 38 天；三分類命中 63.2%；方向命中 64.9%(n=37)

- 已驗證 37 天；三分類命中 23/37（62%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 32 次，命中 20 次（62%，95% 信賴區間 45%–77%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「明顯偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 23%／盤整 25%／下跌 51%，上漲減下跌為 -28 個百分點，判斷為「明顯偏空」。
  2. 模型的主要依據：推高上漲機率的是 當日漲跌（+0.09）、K減D（+0.08）、KD-K值（+0.08）；壓低的是 5日漲跌（-0.24）、布蘭特油價（-0.23）、台積電（-0.21）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3730.0，單日 -2.61%、近 5 日 +11.2%，位於近 20 日高低區間的 47% 處；近 20 日日波動 4.8%，約為近一年平均的 1.1 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：5,871 張（資料至 12/21）；三大法人合計(依張數加總)：4,780 張（資料至 12/21）。
  5. 規則化因子加權均分為 +0.7（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 61%（永遠猜漲 49%）；實盤有明確方向的判斷 20/32 次命中（62%，95% 區間 45%–77%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/22（24 則報導 → 21 個事件）
- 12/22 14:23 【即時新聞】聯發科技最新營收衝715億創高，外資狂掃2千張要轉強了？（×3：CMoney投資網誌） https://news.google.com/rss/articles/CBMikAFBVV95cUxPWXNoS3p6dEJ6d1pESHdtNDFyQXFtb1NoWTB3aWlFeVBCZ0RlRlliWmUtUnMwbC1kQnl0MEh2QTg2TnNIZmxPemszSVFpSHRJS2FBU24tSU55Z29CTXo1Slc2OUM5WER3d1ZfakJaSVc1by1oUklQdHUydVlleElCTlNLTTBPZGhnVW5CNTBSWnk?oc=5
- 12/22 14:20 Taiwan chipmaker MediaTek invests in AI startup TYLsemi（Taiwan News） https://news.google.com/rss/articles/CBMiWEFVX3lxTFBRV0RvcTVSQVhFTG55RWpoWEw2bXZBVDlDX0ZnZEhqNzVXQ1lmUURybWcwT0RablBnQnBfY0pXRUhUV0w2blZscXRsX01mMHRVNlpQNXcxQmM?oc=5
- 12/22 13:21 台積電、聯發科、台光電…定期定額買這6檔龍頭股！PCB女王揭2027年存股攻略：為何金融股先別碰？（今周刊） https://news.google.com/rss/articles/CBMigAFBVV95cUxPa1NJVThpSUU1SkR2SDF6ZlpXZlpOZE5sS2pNOW1RYW5ob21GS1RzZW5uVGZGYVhfenFCVDVXdEkzYVJvN00zSmRZOWVxSmN3bUg1alJ6SWJpTzAyQ2p5cnNvbzNxUzYzQ1BTM1MtRVFVaFFEb2dvR2NtNW9USU1IUQ?oc=5
- 12/22 12:16 【即時新聞】聯發科(2454)高檔震盪，這「3檔IC設計概念股」買盤爆棚攻漲停！（CMoney投資網誌） https://news.google.com/rss/articles/CBMikAFBVV95cUxPWjJkWDhnalNxOFFOenBQaEtIc3p4Y1ZJZHF3VXVxREx3T09GZVdVcG1WNlg5RGpEcGlmOHpxdnBPVTZfS2I5R2gyMEhHVXowMWIwMFRWNl9MQmhpeF9QTWU0LV9mZE1sTzNVR3g2bGwyQXJxQXN5RjY2NW9FOEJIUGVMMUNqOVc5UFJra0pTS00?oc=5
- 12/22 11:19 00891受惠CoWoS需求攀升！摩根大通維持台積電3300元聯發科日月光入列| 存股族愛ETF | 股市（udn） https://news.google.com/rss/articles/CBMiU0FVX3lxTE03MHRVOXVYNGNRRDQ1SDdNWmp5djMyTmFIWE1ha1p2UUhuVFlGRnlRN1pUNER1c2FtbjYxaEpvYzBkVG01RmQ1MUVfTXZDQU1peVUw?oc=5
- 12/22 11:19 台灣25 大品牌總價170.29 億美新高！華碩聯發科趨勢入列前五強（Yahoo新聞） https://news.google.com/rss/articles/CBMi9gJBVV95cUxQVi1nXzVOdlZtLUxpZkM2eDJpNUUtSHh0emx4VXJ6MmkxblZrclllaS1VTFYyOVF0U0ZZTEItNmNrMmJDQ1Vlcm9qZmJtTHprU19aZUY2dDRXMTV6cWd5V1RMczdkeWxHSXAyUmhMQ2c2bDZmTUh3UWs1QWJ0TFJxSTJWSlN1bFBvOF9uVGlDdWtjUi13Z2xjT1dhMHBHZFdLZmtKVXJyOHBzM0VHWHN5QU5WcWxiVWp0cnpHaWxxU1M1Vy1HczFiSWdnaTV5cEQyNkdQaUlwYWFpd3NZbXRJNjU4Zzh1ZlZYZVpoTW0yQWdkMnBadnZQbjUyX0tZTHlxSWEyZ3g0LXZYVVZzbHZ6X09NNTc2VGNNWkNvdmMwempmaERnU3ZYUmZVU05TSVVoUEU0d0txTVlNaERBYUx6bkN3Y2hTSk11MW5SVUZNSnAySFAzdXZPQ3haWEwzMHN0UnB6M0QyZXUtQzJ2TUR6ZER6OEhmQQ?oc=5
- 12/22 10:45 AI讓台灣品牌身價暴衝！聯發科竟非第一 台達電成長最猛（Yahoo股市） https://news.google.com/rss/articles/CBMi_wJBVV95cUxNZGo2dXhMbGN0T2xyNTJyZDlhM3MzTlpjU0REaTljVFVaVVFQUDY0SWV3X0lJUXBHbW52d21scWNzSlI2eEZJMWxBdEpfdExfR3c1Z2Y2X0hrNS1ybHZrRVVOSFU3V0p2cV94N003Tk5LcUdzRnlybFhCWFdPYkhlMHBlbXNaR01fNGRaVnpHc0JLWXBYYWZSbktxeWZCYnY1QmJuVWZvMnRjNU8zdnNVMTIxVXFkTGJ5WlFHZHA3aXc5Mk40a0NJcVFEQWtJZ2xQeGNCZzJiUUxXTkttOTA5RC0yZHVuZTRoSTQ0dTl2VS1oTGRYcmxiRW9sWW9YYnBJNVkxdFlMX2xUT3NWMUFGSHhMbURNQ3ZfSTFkVlJfTURVZlN1c3ZDcThhdkZ4OWZKRWpCSDdaemlxMHhQeDhYeHZMRERiWVZuQXpldEE3ai1Sdk90SUZ1RG5EZnhhSDU3S3JhVVljam9rV2g5c1MtdU1ad1dLbmE2ZWdoWWZxZw?oc=5
- 12/22 10:36 2027年AI要驗收了！ASIC占比升至60％ 法人必收台積電、聯發科、創意…4檔目標價EPS一表看- 上市櫃（旺得富理財網） https://news.google.com/rss/articles/CBMiakFVX3lxTE1jYjhzNnZRNXBsc3J1Q29lR2VQOFZ1QVdKSUhQSE1heDB4VHBNMXpJMGJ2SlZjVkxtSEIwRFU0U0ZEOU1jdmZUVzM4aWNSZ3VRdVBMTzJlV3luQW5iNTQybW1VQUNqUDlLcUE?oc=5
- 12/22 10:19 Will Chinese memory makers put Huawei first to replace Nvidia? MediaTek, Novatek still fear shortages（digitimes） https://news.google.com/rss/articles/CBMikAFBVV95cUxNa2ZJOVN2RE1Wbk1jb1NEMWdDSnlhaXZYTVEzdUZyUWlnVUtQM2FOU2QxWG1Id2VqQndjWmV4OE9CdS0wWHhnbGgweUFDd1kwdzE0WGFVM09ISEJwb1pCenhDRnNGWk5EM1E1QXhnYTFBTVhiZTV5M1Z6SjllLXpER0QybVg3M1NmYVpRZjRpeFM?oc=5
- 12/22 10:07 聯發科上演軋空秀！ 他空在低點補在高檔 花了19萬買教訓（Yahoo股市） https://news.google.com/rss/articles/CBMi9AJBVV95cUxNMEhGaEtZejJwekdTWGI3NktzOFUxbU1YR3MtOU5NeFgtYjM1YXo1OGtrTlh5dzA2RllBazNDN0JXaGpvaENCbGN3ZFpabThjWkttREFVbXd3cHlTTUo3X3hJTkpOQjFzWXhJM0lzMXBwTkYxMXQybzhURllZNnQ2UnZPQ3puTnh1RzRtVnpBU1BiQ21sYWRDQkNidXo0VXZaQ2VfZGJsQ3JpZjFEcDF1ZS1fV2dkNHFLa0F6WjR1N0dLQlJWeTJNZ1FYbFYtWnRtZndsWlJSZXNBakh2NkxBWUpoVVVKQngzYmkyVERyRUtablRDX2VIbU5lMW1EMXNDWEJYS1JTcmFQYWF3SWxKcE9pYnN2TEVtS3lQdm4xZTluSjBOMmtDc2xtSHdWWmI2MUp0NnEwUGxpOEJ2TkZZMDMyV1pLWlNJUjk5NmUtMFY5UEJuQXZMVUVWcXBUZnJEVUNpMHJkZ190QzlFWmk5N0oxd1c?oc=5
- 12/22 09:28 狂漲1,083點背後的「雙重假象」：外資猛買472億卻把空單推上10.7萬口，剔除台積電、聯發科才看清AI真買盤！（理財周刊） https://news.google.com/rss/articles/CBMib0FVX3lxTE9BM3VNOVdjNXhxNi1QdDUyVXRtaWphT3A5NWRTVTVINzBLUHNJY2NfV01aVVMwSEV2TnhNNXNXSF9oV1VSWXNrRzNYa2NrLWtITjV6SWZjb2hrbkl0bHp0VmhGbjd0c1FxTzBlN3drVQ?oc=5
- 12/22 09:02 台股漲多拉回開盤跌逾500點聯發科下挫原因曝光- 財經（中時新聞網） https://news.google.com/rss/articles/CBMibkFVX3lxTE1URktMVzNfb2ZkMExJQUpjRmxfSE1oVnFrcjZRby1XUkdJNFNRMDBVcFZDei0taHE4MTV3VlAxZkpiVzl0ZTJ2T0lydmlGZF9udWVKV19zOXNQQVlJMG5TUjFmc1BnSkRSWEU1b21R?oc=5
- 12/22 08:00 DIGITIMES：中系記憶體廠優先支援華為頂替NVIDIA？聯發科、聯詠仍憂缺料（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNYW52aDNHMjE3OW5Rd2duM3BRYmltUUdWb1ExSmtTeTU0VV9ablNGTHluZ00tOXBLRkhTZ1RhZmw1aW9wSmFtS0pOX0xsNE5lb19OTEtDZG9SdTlCZDROVUo3TnZ2cTdZS3dPWTVuZnpEZGNBUHRkMEEzWlpGRl9Jbl9wOWJHelZq?oc=5
- 12/22 07:20 聯發科狂漲逾5％還不是最猛！「這檔衛星股」直奔漲停 法人估明年營收雙位數成長（FTNN 新聞網） https://news.google.com/rss/articles/CBMiS0FVX3lxTE1ET09BX1BHVm9iWWFsZFlMNTlJYXJJX0szWW1jbUdBZFMzLTJETS1NTmhKWGg5X1Q3b2l0TkFsTUN3bERlaEhrQ3RKRQ?oc=5
- 12/22 07:12 晨間解析：聯發科＋台積電領軍，台股向年線反攻（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNYmhva1hUMTZ4TDZ5YWJ1MUlHZXljRklsM3dMd0FUR3JILTV6MXZsS0NvTGhTOU9nanowSTZOVGN2aWhEU0ZhSTMxWWZNOHR2ZzNONVlOeVVxS0VKT0cxcmJSRk5Eb2xTczB6UWRFRlpiWVVPUDBmV3BRTUZNY2ZfVlNVdTZveVBD?oc=5
- 12/22 07:05 個股：皇翔(2545)12/21處分聯發科股票90張，損失約3664萬元（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxOSFBSMFNZX0x2YmxtSkpGTWxmZmpLUkJiNllYU2lHeHJqUjJCYUVIYzRKY1l6dW1DWHNacjhWOVVnaHpGdG1CRGRxSHdXTloxR1ljdXRIUkNuaHJWYlJmN0tpcUpvLUJWcV9YOXpzanVBZlFxazNaVzRod0dvQ2tFVmJVVDFodlIx?oc=5
- 12/22 04:32 A Year in Smart Retail 2026: Which Applications Point Toward the Future of Connected Commerce?（MediaTek） https://news.google.com/rss/articles/CBMizAFBVV95cUxOQVl6akNoT3NyS1Z5UG04MVVRenQ1bmtrOTRqckN5YV9nVGNRQ1FXcUVDTzhiZ25lZnVia1E4aHRPY2xJZ0V0NHdUMHZPS0RmdzNXUnY0VGR4aWR3WVRSWlRiYklWNkpvcW1OeGRnYm52ZjNWcGZYTUU4ZTVINmxFWkdrNm1SVkZxNzBadVNhSWEyWnlQOGNKUnlNSERfdlNCRjlpcDVzUWxTbjRhNTlmNjlaQU9ZVV9iODBuZHpfLS03ZlUwVUpVSjUtTnrSAdwBQVVfeXFMTkViUGhMYTY4bGJ2aDdxVTB4ZTZoT2Vfck5FRjNOaVJJeE84VnJBbDBJcVdEbExJS056SnZEeFYwa0RvejJUMUE4TjhsUTMwRDRNb2xmeDhPbW1jeWtQcy10b0wzUFNUMkVSS0YtVVZQQWsxa3RTY1V6eFRsV0ZOUDFCeDczUFlEZEJZQmRIWm5xTnJvSGVva3BPU2JiQkUwQ21OcWxlSEctZnVnNVZTZC0tUk00a01rUUl1enJhUW53QW8xdWFuRzYyMkxoU0lFMXR2UlFBY3VIOWI0SA?oc=5
- 12/22 04:10 題材發威 聯發科、啟碁權證靚（×2：中時新聞網、工商時報） https://news.google.com/rss/articles/CBMia0FVX3lxTE9rdlBHTWtqYXp5THhNNVZvcjY2MjhWOWRCamhuSXotNlhlZ291QUltbFEyWWhhQnFRam1HXzljMTJPQjBzalpGZDhjeEQ0eFZaODNsWVRtMGctMXhzTkdKVm14ZlE2WjNRTWUw?oc=5
- 12/22 03:18 耶誕行情大漲快1000點 鴻海、廣達、台達電、聯發科 今天能追嗎?（鉅亨網） https://news.google.com/rss/articles/CBMiT0FVX3lxTFByQkZFOWxFYVNFVkdmM3lIRGlQaHRYS1FzZ0JFZUMxUU9ObzNYRkMyVXZ1RGFHWTdRcXBtcm5DSU9LNWFUSzlGTUllSGpTdjA?oc=5
- 12/22 02:33 聯發科、神盾借力新創TYLsemi 台廠卡位開放小晶片生態系（DIGITIMES） https://news.google.com/rss/articles/CBMijgFBVV95cUxPNkg4aV94TmVWS0ZxdGh1aFlKSUtWY1pMQ21CVkEwcmNJczRvZm5FVXJ3SFJSc3Z3UnQybm1oY1pjZkNwZFVVRTJVemlPV1ZMOFB0NGVyWk40dUNfamFjX0lnbjBMWUFHcEw2TGxGbmNFY2I0cGd4V1BsS0h0bWppdFFUUEI3V2lQenNUMjNB?oc=5
- 12/22 01:35 力積電、聯發科等業績撐腰股 擔綱領跑健將 | 市場焦點 | 證券（經濟日報） https://news.google.com/rss/articles/CBMiWkFVX3lxTE9rN2ZPcVFab3RIeGRjdEVqUUVMeFQxWWRWYmN5YlEtUDNHS1F0WENWbkhENENBeEpMZjVDd1JFSUtBUHNseGxJakoxa0cyX1pfQnh0eVNGT2ZpQQ?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-22 11:29）
- 預測機率：上漲 22%→23%（+1 個百分點）／盤整 29%→25%／下跌 48%→51%　※資料日已不同(新交易日)
- 規則分數變動較大：那斯達克期貨(夜盤參考) +9→-2、Google(GOOGL)正規盤收盤漲跌 +6→+0、費半與台積電 +3→-2、相對5/20/60日均線 +2→+0、美股四大指數(前一美股日) +2→+0、高通/博通/聯詠/瑞昱 +4→+2
- 新出現的新聞標題：
  - [烏俄] 分析：爲何烏前總司令爲澤倫斯基的最大內患？(圖) - 歐洲 - - (移動版) - 看中国网（12/21）
  - [美伊] 機票漲價難阻客 聖誕旅客再創新高 - 世界新聞網（12/22）
  - [美伊] 油輪遇襲、沙國煉油廠也遭攻擊！中東局勢升溫 國際油價震盪 - 自由時報（12/22）
  - [美中] 美中貿易休兵期滿倒數 學者：晶片新管制難推升貿易戰火 - Rti 中央廣播電臺（12/22）
  - [美中] 川普宣布加徵100%無煙煤關稅！台灣稅率曝光｜全票通過！美眾院批准AI晶片出口管制｜烏軍反攻告捷！再收復東前線100平方公里土地｜伊朗射彈攻擊科威特美軍基地｜2026/12/22 中央社全球午間快報 - 中央社 CNA（12/22）
  - [美中] 談晶片總Cue台灣 郭明錤揭川普在蓋防火牆 晶片管制恐還沒完！ - 工商時報（12/22）
  - [美中] 美進口無煙煤100%關稅明年1月生效　台灣等國上限15% - 經濟日報（12/22）
  - [美中] 美國晶片管制惹怒歐日！荷蘭不忍了 ASML成科技角力關鍵 - TVBS新聞（12/22）
  - [美中] 美通過最新晶片出口管制法中國：將堅決採取措施予以反制| 國際焦點 - 太報 TaiSounds（12/22）
  - [美中] 川普再出手！「這產品」100%關稅 台灣最高15% - 東森電視（12/22）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**17/10**（共 24 次即時執行，同一天多次取機率平均；待驗證 1 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 17 | 47% | 47% | 0.872 |
| 標準版（同一次執行，不含即時資料） | 17 | 53% | 53% | 0.886 |
| 排程版（僅計同日有排程預測者） | 14 | 86% | 86% | 0.734 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 290.11 → 最新 290.71（+0.21%，盤後，12/22 08:59 台北）
- 博通(AVGO)：正規盤收 399.99 → 最新 396.00（-1.00%，盤後，12/22 08:59 台北）
- 高通(QCOM)：正規盤收 165.24 → 最新 163.76（-0.90%，盤後，12/22 08:43 台北）
- 已套用：Google +0.00%→+0.21%、博通 +0.00%→-1.00%、高通 +0.00%→-0.90%
- 標準版預測(不含即時資料)：上漲 24% ／ 盤整 25% ／ 下跌 51%

## 參考價位(情境，以目前價位 3730.0 計)
- 上漲情境：3856.6（+3.40%）／盤整：3731.8（+0.05%）／下跌：3634.7（-2.56%）
- 機率加權預期價：**3710.8（-0.51%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：當日漲跌(+0.09)、K減D(+0.08)、KD-K值(+0.08)、外資持股比例變化(+0.07)、60日均線乖離(+0.07)
- 壓低「上漲」最多：5日漲跌(-0.24)、布蘭特油價(-0.23)、台積電(-0.21)、瑞昱(-0.16)、20日漲跌(-0.15)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | 5,871 張（資料至 12/21） | +5 | +0.04 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | -2,018 張（資料至 12/21） | -2 | -0.07 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | 927 張（資料至 12/21） | +1 | +0.00 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 4,780 張（資料至 12/21） | +4 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.71%（5日 +0.37 個百分點） | +5 | +0.07 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,689 張（5日 -3.07%）／融券 35 張（5日 +9.38%） | +2 | -0.01 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.80x | +0 | -0.12 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 2/3 條之上 | +0 | +0.04 | 模型 |
| 9 | 技術 | RSI(14) | 49.6 | +0 | -0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=66, MACD柱=+0.51% | +6 | +0.16 | 模型 |
| 11 | 技術 | 布林通道位置 | +0.02 | +0 | +0.03 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 50% (0=低點,100=高點) | +0 | +0.02 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.00% / +0.00% / +0.00% / +0.00% | +0 | -0.01 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 17.0 (+0.00%) | +0 | +0.04 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -0.56% | -2 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.11% / 10Y +0.000 | -1 | -0.06 | 模型 |
| 17 | 國際 | 美元兌新台幣 | +0.01% | +0 | +0.00 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX +0.00% / 台積電 -2.28% | -2 | -0.24 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | +0.00% / +0.00% / -0.67% / +9.96% | +2 | -0.17 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 9 則｜勤業眾信發佈2027全球高科技、媒體及電信產業四大趨勢 - iThome（12/21） ｜ 耶誕行情開跑！13檔台股ETF受益人數創高 半導體型今年績效穩居前三 - 鉅亨網（12/22） | +0 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 19 則｜台達電（2308）做什麼？營收創歷史新高，股價現在是合理價嗎？從電源龍頭到 AI 資料中心布局一次看｜股市話題 - 永豐金證券（12/22） ｜ EPS超預期股價卻跳水？AI聽出法說會「話中話」：老闆改口這4字就是警訊/ 個人理財/ 產經 - udn（12/22） | +0 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +0.00% | +0 | -0.00 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 290.11 → 最新 290.71（+0.21%，12/22 08:59 台北）（即時版預測已套用） | — | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 33 則｜ASIC三雄再遭空襲！聯發科、創意承壓 Google TPU兆元商機迎大考 - 聚財網（12/18） ｜ 聯發科傳擬混搭台積CoWoS與英特爾EMIB！Google TPU v10有望率先試水溫 - 鉅亨網（12/17） | +0 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 9 則｜Google TPU v10 Could Be MediaTek’s First Test Case For Mixing Intel EMIB With TSMC CoWoS, Giving Google A Second Packaging Source - Wccftech（12/16） ｜ MediaTek explores hybrid TSMC-Intel advanced packaging, with TPU v10 a potential test case - digitimes（12/15） | +0 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 22 則｜Google Cloud Hits $30.7B, Up 103%: Alphabet vs Meta - shattered.io（12/16） ｜ Alphabet: Nvidia's Woes May Slow Capex Growth For 2027 (Upgrade) (NASDAQ:GOOG) - Seeking Alpha（12/15） | +2 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | -0.66% / -2.58% | +2 | -0.18 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 21 則｜要聞分析 - 防護網下的烏克蘭聖誕樹 等待新年聖誕三次停火 - RFI（12/21） ｜ 教宗：期盼俄烏停火，願武器真正噤聲- 梵蒂岡新聞網 - Vatican News（12/21） | +4 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 31 則｜《美股》消息面：美伊戰爭沒接近結束 中東不平靜油價續揚 - 富聯網（12/22） ｜ 從加薩、黎巴嫩到伊朗 中東戰火3年越燒越廣時間軸 台灣原油六成經荷姆茲 - 報新聞 Mega News（12/21） | -2 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 57 則｜美中貿易休兵期滿倒數 學者：晶片新管制難推升貿易戰火 - Rti 中央廣播電臺（12/22） ｜ 川普宣布加徵100%無煙煤關稅！台灣稅率曝光｜全票通過！美眾院批准AI晶片出口管制｜烏軍反攻告捷！再收復東前線100平方公里土地｜伊朗射彈攻擊科威特美軍基地｜2026/12/22 中央社全球午間快報 - 中央社 CNA（12/22） | -5 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 27 則｜劉憶如／從點陣圖談利率及前瞻指引 - udn（12/21） ｜ 川普喊降息3碼「十年賺20兆美元」 白宮與Fed政策對撞 - BigGo 財經（12/22） | +1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 27 則｜小摩下修CoWoS需求台積電3300元有戲？這檔ETF一次布局AI三大龍頭- 上市櫃 - 旺得富理財網（12/22） ｜ 聯發科2028年 ASIC 營收 野村、伯恩斯坦預估相差155億美元 - 經濟日報（12/21） | -1 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | -0.29 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.80** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。