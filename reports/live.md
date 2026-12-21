# 聯發科(2454) 每日日報
產生時間：2026-12-21 14:28 (台北)　資料日：2026-12-21　收盤：3830.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 24% ／ 盤整 36% ／ 下跌 40%** → 略偏空（上漲−下跌 -17 個百分點），信心：低
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：+1.5
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：607；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**49.3%**(永遠猜最常見類別基準線：41.2%)
- 漲跌方向命中率(排除盤整日，共 500 天)：**62.4%**(永遠猜漲基準線：49.0%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 37 天；三分類命中 62.2%；方向命中 63.9%(n=36)

- 已驗證 36 天；三分類命中 22/36（61%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 31 次，命中 19 次（61%，95% 信賴區間 44%–76%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「略偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 24%／盤整 36%／下跌 40%，上漲減下跌為 -17 個百分點，判斷為「略偏空」。
  2. 模型的主要依據：推高上漲機率的是 台積電（+0.28）、K減D（+0.11）、外資持股比例變化（+0.06）；壓低的是 5日漲跌（-0.23）、布蘭特油價（-0.21）、當日漲跌（-0.17）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3830.0，單日 +5.51%、近 5 日 +11.0%，位於近 20 日高低區間的 59% 處；近 20 日日波動 5.3%，約為近一年平均的 1.2 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：4,023 張（資料至 12/18）；三大法人合計(依張數加總)：2,469 張（資料至 12/18）。
  5. 規則化因子加權均分為 +1.5（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 62%（永遠猜漲 49%）；實盤有明確方向的判斷 19/31 次命中（61%，95% 區間 44%–76%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/21（20 則報導 → 19 個事件）
- 12/21 14:01 台股大漲1083點！資安、機器人點火 聯發科、台達電噴5%（東森新聞） https://news.google.com/rss/articles/CBMiV0FVX3lxTE9ZUDFzWmkxQ0xHQWVBM25lN0JSYU9zcVFsVjduYzFwN255ajdsLTFVN013RERSUk1aT0RXZHlaNkd1dHRRN29Oc0xHU0xwcTczbjNFcmo5Yw?oc=5
- 12/21 13:55 台股3萬9千點回來了！終場勁揚1083點 台積電漲70元、台達電、聯發科漲逾5%（Yahoo股市） https://news.google.com/rss/articles/CBMipANBVV95cUxPNThNUVRkNHlTLW55ZUROMW85ZnF1clkyaGwzWkl1dUFleDg0SkVJdEZsemlXZ0dkbzlMTWZqMDhjd2k4eGJYdktmT2pmekYtWEZpcUZhSm1zemVUcmxERnJ4Ul9zNDJXNC13by1KNDBzR3VmcGtOd0VUb25SWks5Z0xoeHA2REtrRXFOTDFYdjRFMjFwQkgxQzVFREVnQUN0TVNlM2E4MHBkVkRJWi1HQThZWVU0RkNxSno1SDZnZEJPXzVIRXFnNUVNelluZ0RXZmYzOWZXNWVnd0NiX0tpeU4td255Vzg0MUotTFZDbnpTb285WTBnOTFobFlwc2hRWUxqYjloNlJxd184elJrQVFoTGRIOEx1Ni1Sa3ZnWGRVT09fY1AwZnRnYVUtR3FkOHhNcUx2Y1cteWNwdmtNYVRtMVNNVHNlVzNNbTdrOURjVnBFSno2U3N2aDdxT3JFbkRpNjRmZnhvMGtCNDB0NkNuc2xlSkYwTkh1al8tUmU1eW42RlYtT3A1UWlZTTVhUW1nLTlpaVBUTHhYV0lwYVk3OTg?oc=5
- 12/21 12:20 Compare Xiaomi Redmi Note 4 (MediaTek) vs. LeEco Le 2（GSMArena.com） https://news.google.com/rss/articles/CBMic0FVX3lxTE1FUzhleTUyeUNRVGl4RkRwenlWeEpTeFp0RDgtNXNzNGp0cFFqNFFJaE8zdHdCVFZYc0hCQzY5a3ZZa0Rtc0tSWi1nSzItNmtmb20ybnllYjg5cFI4N2hXRWJ0eGZpQjhVTXdLN0ZORkg0ZWM?oc=5
- 12/21 12:00 聯發科、廣達領軍狂募276億美元！台股重挫＋限空令夾擊，台灣科技業2027恐迎籌資轉折（數位時代） https://news.google.com/rss/articles/CBMikwFBVV95cUxQY3otVGxVSndGbTBHNGdQem9jdFlwZnJueTN5OG1XamZ0clRJREctd3dER2JhTU5ZQ2FpR0VuSm5pWnJPNHUwZVhfQnk0VWNBSW9RY1ZGdl9ZS0Q3aXdpYS1QQWVkd215ZEFqd3l5Z2lyYXVVb2kzQVVnSjQxX05Dd2UzdG5zMjExaEs0UG8tcnZHZHM?oc=5
- 12/21 11:04 0056竟踢掉漲169%的聯發科！專家點「轉抱低基期股」：守配息的代價| 存股族愛ETF | 股市（UDN） https://news.google.com/rss/articles/CBMiU0FVX3lxTE9HbDhnd25BeFp5STdMSHVza2lSVm9fbnpLU2NtTldwWk9jNzYwcW5IbU9Ham1xblpWMEZ3cG5XbGQxbmJGNDA5YkNNeVZXWGg3XzM0?oc=5
- 12/21 10:51 全球IC設計版圖大解析：輝達稱霸、聯發科追趕高通、瑞昱超車聯詠，2027年哪些潛在黑馬能擠進前十？（今周刊） https://news.google.com/rss/articles/CBMigAFBVV95cUxNcXRSbmZNNDI1TGFNbmJVazZYa0ExVVBqaURZOTBHYkh2QlNxd3BDS09Cc1ZNbUwwUjZ3aXFRYlJwMFlaQlBBSFBkb3ZkQkVOVE9GUWNTclZKb1EtVlUyZERZSURWVlVuUHo2THdLdXpjX253Wk9rNE5UQV9UTmJmaw?oc=5
- 12/21 10:48 3奈米商機大爆發！「ASIC概念股」全面起飛、台積電親兒子一度衝上7字頭聯發科強彈6%、智原漲5%（Yahoo股市） https://news.google.com/rss/articles/CBMilANBVV95cUxNdHRDNnUxNDRzdnoxaFBhQ0NBSTFCSkZneld5LWZCa3VLc3pvNmNjMG1BcWpyWk5RLVVTQi1xNjJZR3ZFU0ZqNnB5ejNBN0R3SXdmaGFreE42LThGdm5YVnNIdkVmbGkwQTlMcDA1YnJTUjkyTVJjUUJGTFdaOTYxR2ZlU19kZVgwcjF0NDFzNEJZRGczUE1na29Ob2pWTmItTlVwMGdjLTBnRmdocGp6SkUxdU1YeFVWRndtZThYcXVWTTc4bmxYX3VicndGQVRpM29GWkxycXBUYW1hQzJuYUdHRlRmWlIxbXp0NU5WSFJIcU5HZGpEMjdVcWU0YVU3czB3Umdhd2NqWFNKam96MHVhZjVxVGFXSVNLSFlaZUJHOFVvOGZ0MjJGbk1JRkktV0NQQXhxWHFYSy1lZElsRVZ4azRpTlFib3RnNlQ4cVJjakItdFBab3BlbWN5cW45c3ZfakR6ZENNM2h5OUNUeUdCenZJUzFpMVFzZUZUTTRQenBIb25xczd4VWlXbDJuZXRMQQ?oc=5
- 12/21 10:44 MediaTek's Subsidiary Awards NT$1.11 Billion Contracts for Hsinchu Station Development Project（marketscreener.com） https://news.google.com/rss/articles/CBMi4AFBVV95cUxPNEgtU1R1OVBjTjlHR1JkQlNrdkQ3THV0THF4UHVMQjF2azRuRWRNYzE3SVRvQ0JUVUZVT0hlenR1QkZmeUxadkhnOHRpTnU3TmR3Q3dmVmZabnNrVXg3dkw2VXlRM2FTcUcxV2xlRkJJS0gxZTNqZ2prbG5vcXpxbWtzakFteGFPcnhNZ01FRW80ZHFiNEF2d3hoT25nQ0l3R0MwNllsSFJ1U3BLckswSjlPeXY1WHYtNDZsRnBfZGFNakFMZ2tHamRqRUFnbm93cXJDYzg4VWpibEN0Tmdjbg?oc=5
- 12/21 10:21 聯發科子公司高鐵新竹車站特定區專(二)地上權案之裝修工程等，合計約11.05億元（CMoney） https://news.google.com/rss/articles/CBMiWEFVX3lxTE5NSEd0VEJlNE9sNThkWHVUYkZ3NTRxeVB1a0RNVmVKbWtyc1BVdXZJemQ2M2F5ajN3ZzFER0hrdWpDNDRfam1sbDFUc281TThQaFhTdWJJbkc?oc=5
- 12/21 09:56 低軌衛星飛天！啟碁攜「這2檔」飆漲停 大眾控強漲7.79%、聯發科迎連4漲（Yahoo股市） https://news.google.com/rss/articles/CBMixwJBVV95cUxQRnljbW9oRTBYQk5FSC1SSWlkZWJUT05XRE9QY0RNZTJ4WHBIYmhjbnFfZWNnTkI0eUZfdUJ0WDFTTV9xNmtreWROa0o3TDgwa1ltalpTbzZZRmFZdjJTTzRZN3p0UDlQVmU5Q1hmS2lmS0xmcU5QWXhpTzE0NWViNk8wVkRjMklPN0RGejV2aUprbHNQZkx1My1tUmxmZ04zLVJYaXVWVlVWaDUtcDVYaTdkSmRNaWRmOGZSVnpqT2hYQXJYYl9yS0pMME5IUVNGTmd4OUl4bkhtbXduOHQ4VUJWR09ibGFyZUh0ZXZfb3oyVVdzYXFyRmpDYnN5S1J3S2hGekoxQUlUQjlOV2hGclczM0xheGZKcjZiWnFGX1N0SUxPWEZnbV9BalI0a0NicTJ6c2pZNEhFOU5HMC1XRHZ3ZFRZYnM?oc=5
- 12/21 09:03 台股8大利多漲逾1100點！台積電2200元帶頭衝 聯發科飆5％（中時新聞網） https://news.google.com/rss/articles/CBMibkFVX3lxTE9rNG5EY2dHRVRkNWhGQVFBMHJWc3Vid21rcEI5QXQtb2gyek5HS09VaDJUajBYVnEtaS0yTjFwMXloM2JPNm1jbGpsaWJ0aFZod1pNUXVNSzBaRXBCZFdJU2NaZnJHbzB4cHdIM2lR?oc=5
- 12/21 08:36 耶誕行情大漲快1000點 鴻海、廣達、台達電、聯發科 今天能追嗎?（鉅亨網） https://news.google.com/rss/articles/CBMiT0FVX3lxTE1SNGpJLWcwdjE4NHBaX05JdWxRY3F3LVhSdVRxdTBHbjlDdW5iT29LOHd2eGdiNjlCa0ZGS000NkZ5UXBxMlNRWERtT0VMZGM?oc=5
- 12/21 08:15 【1221台股盤前】輝達暫時過關激勵台美股齊揚，挑戰月線差一步！央行升息半碼外資回頭買超208億元，營收亮眼法人買鎖定【長華*】【聯發科】【天鈺】｜豐雲學堂2026 年 12 月（永豐金證券） https://news.google.com/rss/articles/CBMinAZBVV95cUxPRzFvc013eDNFXzQ1Ul9MaHhmV1g3dXd6cnI3NU85UTFtQ2k1aXQ1eTJ0enllTFg2eG5Kb1I2azBnVmh1SExfcGJiUXE5dFJ6LWFrRWpqRlVHdDVYR00yci1fcDYzUks3OEVTZF9wWXNQazNBLV9ZN1ZNbk0wVHQ4MV9TZlBMMTBjS3ctX2VXNm9OZy1OWG1tZVFITTBQTDBfTktHXzZxYTEzNTJrQXVEMkc3M2pGQmFfaWVZdks3UWxwSnhIcDlXdjJTSEN4N2ZrTnpnLUZlMC1lcFUyN3lZSEFpdGJLOXJqcnRieHdhX2sxTW9wOGhsMEdlcmFCTTdtUFFDTFJJblpsY1FkbHlocXZtUklrQVRJN1pKNXFvcC1BWkxSc3A5WkhOZDQ0LXBJS1V2cE5YX0w3NUROX2xGTDFQZlZ0blkwRXlaRUZ1UjNuMnVaMkh3dkY5TFppT1Y4aGNUYXdlYm9oVnFHOUFJSGVkdWFGT1JvcDRkTnMtWmxqNFhwYkVvSjdEclBlYXE1N3hpbTNpaGl5VWE2bndlQnltOElheFpPVVpJY24wbXJyWWx6eUdfclJPWjVodHpCUG4yaGYwZUJUS1VZbkJkWWNlckRkVjZCd01NblBnSnBLbks4ZnJkbGZDbHBCVmloUmRVUmN3dFU3MXFWcFNBTGFaQnRjdHRrcmVXUUd3aVJObjJBNG9UMEM1OWQtUENpeFpwY3NscnRsLUthVFVxcFNiQUZzcnM1Q1AteEtLYWNONThYOXBIZlNmQ3U3NmV2TGYybXRya1lZRjdwNzluYV9YYXpLdjlxblJxOExVam12VEpHQmI1Y0RNekItbHdPZi1KRFdXY2xzSDFZaURiR1NHeE45RW43cTBkam44ZWhKckc0R0FZTHoyd21lUzJqNHEtMWwtRnVBU3d6SnMtQnVjWWxQSHdPNmh2UmJCaXhPZnBtcnQ1X2dha0dNN2NoNEFyeHFzc3hGeWpQQUpxX2dNdldaeC15bmJoeTN6aVk3SmhhYk5pdGdNYTRESGhEcVNMQ0ttT1diOHBI?oc=5
- 12/21 07:45 【台股盤中】台積電、聯發科領漲 台股高漲1100點 強勢站回39K（非凡新聞台） https://news.google.com/rss/articles/CBMiYEFVX3lxTE16N21nXzNTUURseVFMVEZNMjlXTHFXQ3JUay1Jc2xBSnIyZ0kwcUk5amE0UUJjVVgxbFJCaEJEbmlXT3loeDNwWUNYOXpsMW9rTVhlMHhidDVmc0FoclNPdg?oc=5
- 12/21 07:22 個股：擎邦獲聯發科及旭源投資裝修機電工程案，未稅合計金額11億1,568萬元（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxPQUpFekJLVWVySHVjakp0NEJway1DYWxYbXJoam0zNHlIUzYzbU96c3NkSU1LZW0xVTNobXh6TE9jeU1qcDd4bVJJQmZJbVBucklVZDMzSEZKOXdiaUpkNF9YdGJfNG50XzhIZHdlM3pMNE5lNFJfUFlqc3ZMSHVPd0lUQU1jTGFt?oc=5
- 12/21 06:46 【即時新聞】擎邦奪聯發科逾11億元機電大單，在建工程破200億創高峰！（CMoney投資網誌） https://news.google.com/rss/articles/CBMikAFBVV95cUxOa1BYU25xZ09pRC1kRGhUc1hZVVVqWUhlWmExNEtKYnFMMHFCamF0OVV6VHQyS215NEkwU2t4eU5uUFZzenNBU2JFd2E2Q2ZwbGNibWNmMGJ3c0xJRnBkYjlSMHR6dmVheWhoUFprQ3lJVGpkZXJyR25OZXVqeGlqTm9sWUZnTUJOaUVOZ0twMTQ?oc=5
- 12/21 03:51 聯發科(2454) 個股概覽 | 個股 - 股市（CMoney） https://news.google.com/rss/articles/CBMiU0FVX3lxTE5kZl9PNDFtNmNGNE5Ec29acEtkcnJwYWRhYk1GZmhFa0oxQzJfZWtzZHZYcUk2bXBRdm4tS1kwREhYSnNQWVpmb3Z1ZUJEREJiSDg4?oc=5
- 12/21 03:00 從「甜甜圈」、手機到眼鏡OpenAI傳9硬體連發聯發科、台積電等13台廠錢景可期- 日報（工商時報） https://news.google.com/rss/articles/CBMiX0FVX3lxTFBROXZ6dk5KY2JaV0xkcER5VlZleTBfZ0VDdmFIdjhTLVZUa1prZzhucXJRLXNoYnp4dEYxUFFqazAwSGFOZ1doUTFtYlcyMmVjM0sweldfZWZlbEo5Smlv?oc=5
- 12/21 00:55 半導體集團市值飆升！台積家族最搶鏡聯發科、日月光、聯電名列前五| 股市要聞| 股市（×2：UDN、經濟日報） https://news.google.com/rss/articles/CBMiUEFVX3lxTE51QkRnd2FsNFZKT0JLS1lXWXJPLVktZjNQR1Y5cDdVY3Nrby1ic2x1N3hLalVTY2F3Q05ISUNKbjUyMHBFRzBERWx3OUtBR0Jq?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-21 09:09）
- 預測機率：上漲 42%→24%（-18 個百分點）／盤整 28%→36%／下跌 30%→40%　※資料日已不同(新交易日)
- 規則分數變動較大：VIX恐慌指數 +8→+0、美股四大指數(前一美股日) +5→+0、美元兌新台幣 -2→+3、KD與MACD +3→+6、相對5/20/60日均線 +0→+2、RSI(14) -1→+1
- 新出現的新聞標題：
  - [烏俄] 澤倫斯基邀川普親赴基輔！俄烏耶誕停火迎來和平契機 教宗良十四世為永久停戰祈禱 - 放言Fount Media（12/21）
  - [烏俄] 耶誕停火前戰火未歇！烏克蘭再攻克里米亞大橋 俄軍攻擊造成烏克蘭逾4萬戶家庭斷電 - 放言Fount Media（12/21）
  - [烏俄] 俄烏戰爭｜烏再襲克里米亞大橋 俄加強襲歐洲 - 香港經濟日報HKET（12/21）
  - [烏俄] 俄羅斯稱烏軍再襲克里米亞大橋 宣布暫停通行 - Rti 中央廣播電臺（12/21）
  - [烏俄] 羅馬尼亞總統開砲了！ 直指3貨輪黑海遇襲「無人機從克里米亞發射」 - VOCO News - VOCO News（12/19）
  - [美伊] 彭博：伊朗戰爭推升中國依賴 從美國進口乙烷暴增近8成 - 太報 TaiSounds（12/21）
  - [美伊] 荷姆茲海峽驚傳2艘商船遭不明物體擊中起火 | 民視新聞網 - LINE TODAY（12/21）
  - [美伊] 美伊衝突與卡塔爾的思考 - 中國評論新聞（12/21）
  - [美伊] 中東船隻接連遇襲 國際油價應聲上漲 - 大紀元（12/21）
  - [美伊] 地區動蕩加劇安全困境 約旦尋求戰略平衡 - 中华网（12/20）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**16/10**（共 23 次即時執行，同一天多次取機率平均；待驗證 1 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 16 | 44% | 44% | 0.870 |
| 標準版（同一次執行，不含即時資料） | 16 | 50% | 50% | 0.885 |
| 排程版（僅計同日有排程預測者） | 14 | 86% | 86% | 0.734 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 282.58 → 最新 284.31（+0.61%，盤後，12/19 08:59 台北）
- 博通(AVGO)：正規盤收 391.36 → 最新 391.70（+0.09%，盤後，12/19 08:57 台北）
- 高通(QCOM)：正規盤收 168.97 → 最新 169.00（+0.02%，盤後，12/19 08:57 台北）
- 已套用：Google +0.00%→+0.61%、博通 +0.00%→+0.09%、高通 +0.00%→+0.02%
- 標準版預測(不含即時資料)：上漲 24% ／ 盤整 36% ／ 下跌 40%

## 參考價位(情境，以目前價位 3830.0 計)
- 上漲情境：3960.0（+3.40%）／盤整：3831.9（+0.05%）／下跌：3732.1（-2.56%）
- 機率加權預期價：**3821.8（-0.22%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：台積電(+0.28)、K減D(+0.11)、外資持股比例變化(+0.06)、60日均線乖離(+0.06)、KD-K值(+0.05)
- 壓低「上漲」最多：5日漲跌(-0.23)、布蘭特油價(-0.21)、當日漲跌(-0.17)、5日均線乖離(-0.10)、投信5日買賣超(-0.09)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | 4,023 張（資料至 12/18） | +3 | +0.03 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | -2,522 張（資料至 12/18） | -2 | -0.09 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | 968 張（資料至 12/18） | +1 | +0.01 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 2,469 張（資料至 12/18） | +2 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.58%（5日 +0.27 個百分點） | +4 | +0.06 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,873 張（5日 -1.85%）／融券 27 張（5日 -20.59%） | +1 | -0.03 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.97x | +0 | -0.02 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 2/3 條之上 | +2 | -0.03 | 模型 |
| 9 | 技術 | RSI(14) | 52.1 | +1 | -0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=61, MACD柱=+0.32% | +6 | +0.16 | 模型 |
| 11 | 技術 | 布林通道位置 | +0.21 | +1 | -0.05 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 59% (0=低點,100=高點) | -1 | -0.01 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | +0.00% / +0.00% / +0.00% / +0.00% | +0 | -0.01 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 17.4 (+0.00%) | +0 | +0.04 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | +3.25% | +10 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.02% / 10Y +0.000 | +0 | -0.01 | 模型 |
| 17 | 國際 | 美元兌新台幣 | -0.18% | +3 | -0.01 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX +0.00% / 台積電 +3.29% | +4 | +0.25 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | +0.00% / +0.00% / +2.05% / +9.96% | +4 | -0.14 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 6 則｜2027年手機市場估衰退7.8% 高通將擴大中低階AP市佔 - DIGITIMES（12/21） ｜ 整機庫存堆高 PC OEM調整2027年記憶體採購策略 - 電子工程專輯（12/21） | -1 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 4 則｜全球IC設計版圖大解析：輝達稱霸、聯發科追趕高通、瑞昱超車聯詠，2027年哪些潛在黑馬能擠進前十？ - 今周刊（12/21） ｜ 收盤速報／台股收漲1,083點站回39,500點 自上週三低點反彈4,673點 - 優分析 UAnalyze（12/21） | +0 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +0.00% | +0 | -0.02 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 282.58 → 最新 284.31（+0.61%，12/19 08:59 台北）（即時版預測已套用） | — | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 36 則｜聯發科傳擬混搭台積CoWoS與英特爾EMIB！Google TPU v10有望率先試水溫 - 鉅亨網（12/17） ｜ ASIC三雄再遭空襲！聯發科、創意承壓 Google TPU兆元商機迎大考 - 聚財網（12/18） | -1 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 8 則｜MediaTek explores hybrid TSMC-Intel advanced packaging, with TPU v10 a potential test case - digitimes（12/15） ｜ Broadcom Earnings Review: Strong AI Chip Growth Drives 2027 Guidance Higher - Morningstar（12/17） | +1 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 29 則｜Weekly Recap: Alphabet's Google Cloud revenue doubles and EU investigates Google's AI content use - TradingView（12/14） ｜ Google Cloud Hits $30.7B, Up 103%: Alphabet vs Meta - shattered.io（12/16） | +2 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | -0.53% / -2.41% | +2 | -0.18 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 26 則｜俄烏同意耶誕停火 教宗：盼承諾化為行動 - 公視新聞（12/21） ｜ 澤倫斯基邀川普親赴基輔！俄烏耶誕停火迎來和平契機 教宗良十四世為永久停戰祈禱 - 放言Fount Media（12/21） | +3 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 30 則｜彭博：伊朗戰爭推升中國依賴 從美國進口乙烷暴增近8成 - 太報 TaiSounds（12/21） ｜ 美軍四成艦隊深陷中東 長期封鎖伊朗恐重創全球防衛布局 - 商傳媒 - SUN MEDIA（12/21） | -1 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 21 則｜台積電小心！川普把「台灣製造」扯上中國 外媒曝背後代價 - 自由財經（12/21） ｜ 美參院出重手三大晶片管制法案過關台積電、鴻海影響有別/ 焦點話題/ 川普2.0 / 世界新聞網 - 世界新聞網（12/20） | -1 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 16 則｜川普再催Fed降息3個百分點 聲稱10年可為美國賺進20兆美元 - 鉅亨網（12/21） ｜ 川普再催Fed降息3個百分點聲稱10年可為美國賺進20兆美元美股US Stocks Quote - 外圍新聞內容Golbal News Content - AAstocks（12/21） | +1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 13 則｜【即時新聞】信驊獲四大外資點名14檔耶誕禮物股之一，重申買進評等 - CMoney投資網誌（12/20） ｜ ABF最高看漲36.4%！不是景碩、南電「這大廠」EPS衝40.23目標價1300元 CoWoS、EMIB-T封裝供不應求 - FTNN 新聞網（12/21） | +0 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | -0.44 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-0.54** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。