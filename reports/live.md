# 聯發科(2454) 每日日報
產生時間：2026-12-11 13:33 (台北)　資料日：2026-12-10　收盤：3795.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 5% ／ 盤整 3% ／ 下跌 92%** → 明顯偏空（上漲−下跌 -88 個百分點），信心：高
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：-1.8
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：606；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**48.2%**(永遠猜最常見類別基準線：40.3%)
- 漲跌方向命中率(排除盤整日，共 496 天)：**60.5%**(永遠猜漲基準線：49.2%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 31 天；三分類命中 58.1%；方向命中 60.0%(n=30)

- 已驗證 31 天；三分類命中 18/31（58%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 26 次，命中 15 次（58%，95% 信賴區間 39%–74%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「明顯偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 5%／盤整 3%／下跌 92%，上漲減下跌為 -88 個百分點，判斷為「明顯偏空」。
  2. 模型的主要依據：推高上漲機率的是 Google股價（+0.20）、5日漲跌（+0.14）、道瓊（+0.09）；壓低的是 費半（-0.76）、那斯達克（-0.63）、美元指數（-0.61）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3795.0，單日 +5.27%、近 5 日 -5.0%，位於近 20 日高低區間的 55% 處；近 20 日日波動 6.3%，約為近一年平均的 1.4 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：-555 張；三大法人合計(依張數加總)：-1,479 張。
  5. 規則化因子加權均分為 -1.8（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 60%（永遠猜漲 49%）；實盤有明確方向的判斷 15/26 次命中（58%，95% 區間 39%–74%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/11（39 則報導 → 28 個事件）
- 12/11 13:31 Optus, Ericsson and MediaTek demonstrate faster 5G Advanced handovers on live network（Telecompaper） https://news.google.com/rss/articles/CBMixgFBVV95cUxOb2pTVU1OalZaakhpcWVZbjFsVU1hLVpubndEbG5tSXJYOGNkaGxxUHFTNVhTN1hnMkd0VXAtU2gxaEZWU2pORmVRNjFDd1BJTVlldmRHQVV1OVFDN2xWUFlzaDV2ZXNzOGVqSnFiSkVaN0dlUTJGVm50OWd2Q0NkR1UxRW1NQVF4UDFCbWMtQzYyX2NYdzFCcXJzSEQ5TUZudElUQ3RLNjJkRGtPWTE2S2dNSFN5Q0FCWUhibEFaSTNaYnRmRlE?oc=5
- 12/11 12:34 台股探底聯發科相對抗跌，儒鴻聚陽強勢、宏全接棒受關注（×2：富聯網、財訊快報） https://news.google.com/rss/articles/CBMiggFBVV95cUxQMy12YkFrd1FoLUlLQXl6Q1IzYTF1LVJ4ZXVrblFENkFwVUI0MkdicW5weDNUVERnSFB0NUJHc1lWcG1LdGF1dlJpUmktVE9sYzE2akQxOTBrVlRySEFOWlI5Yi1wa0lvN05aR3FaR2FoTEt6YV9SY0ZIOExyQi0xME9R?oc=5
- 12/11 11:03 《半導體》營收創高空歡喜 聯發科失守3500元（富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxNQ1BaMkFOWG40Z3BsM2N1UjlZRVRJcjhGRE1UTTFSUm5IOWQwS2REZFVDMUNscmlfUTBPNTR0cDNlMjhBMnNaTjF6MHJKaEEyVVQ0NDdsWVF2RFFuTkhsVUNsRzM5Y3Jsci0wMVJpUi1IT2VmRE1leVQxNndNYWZTTUlTLWY3X25t?oc=5
- 12/11 10:57 聯發科上月營收 715 億創高 今年美元業績增幅可望優於預期 [經濟日報]（×3：UDN、富聯網、經濟日報） https://news.google.com/rss/articles/CBMijAFBVV95cUxPMERaek55c3VnUHlWRVBGRmkyMURCSlMxd0dTa3NQamVMVGhGemVoeE9WRG03NThqZkhrRmI4dnpsUTFZdGl5eXhCdUREWGx2S1c4OWM2azZiU2VWbWVrNGwwR0FqdmZITG9lRU9aT3k3U3ROYWd0eTZfY081T1d4aURHOEFhdmxaOWt2cg?oc=5
- 12/11 10:46 手機淡季也擋不住 聯發科靠AI晶片月營收首破700億（×2：Yahoo新聞、緯來新聞網） https://news.google.com/rss/articles/CBMiywJBVV95cUxNNTZ0QjZXTG01dDVTdl9RNEFCdFJKX3RnVWt2RkVaMXBvNjJZOVlRWE5uUHZQcWx6dEUxUXBkMWRZYTJqMUtCc2NRM3ItYmQzT0N4cWJSR0szQnhaRTJROF9zbE5IS1Z1WklYenJTdFFGbU1XUV9JWDR3VDBoc1h1RHl3RUl0VmhCWnp2RHo1MENwa0ZUZDhwLTVYVnBGbWVIV1p1NVgyRWtCOXFlNl81cFkyRmpkbWdQV1I3VzdRN3pPbWptU0cwd09CcDJuQkp5TUhWU3pqOGJydlljOVN4SzU3Q0JzYlVRT0ZqRE15V0hSUFFCUDF2SC0yVm93SEl6Q0NuV1pkaEZTOUJPX2Q4QkFlcUtYdjY3V3JXY3djYkk2dEx6N2FYN0F0VEE5RTU1Yk9UMU9MTldTQWZMTlY0Q20yek9uMTFpdGg0?oc=5
- 12/11 10:46 MediaTek November Revenue Rises 52.47% Year Over Year on AI ASIC Sales（www.tokenpost.com） https://news.google.com/rss/articles/CBMiWEFVX3lxTE4tWGwza3BTd0xJTDJ1QU1fdllteW5OTHNNZjFDNm9pRG5paE5zcUZabnJtMmlPTmxyV181aWdQZG1aVjVXbzBySl93c25kbDhwUEJ6OHVMdWw?oc=5
- 12/11 10:36 Taiwan's MediaTek, Alchip post strong revenue as tech giants build customized AI chips（Taiwan News） https://news.google.com/rss/articles/CBMiWEFVX3lxTFBZZWpZWG42eVhVdVhnZ2lpeklwaGtVblpxUVEzT3BHX1VNdTlaTjdvVWhKd0lQSUtTYWktRGVILXJGZWVXelNjSWxiWU4yVnUzdXdWbU1iSEk?oc=5
- 12/11 10:08 聯發科11月營收月增逾52%創單月新高 今開盤卻大跌逾6%（Yahoo股市） https://news.google.com/rss/articles/CBMi4AJBVV95cUxPWHlLQW45OEd0UWtqbzR5N0VYWlM4cTFnWm1NUGJMWXh6WnlDaFdjYWVSWUxVZDBucUVxSU1RT25qbmlaWENQVlpEbjRPcmIweWtiSG1pdkhJWWEzaWJkQjgwd21JMmFjVkd1Q1RVVURHcm51VGpKY2ltSjVoNG9QR19SNUVIY0lyUEJHN183T0dTUzBlaDVjWHVvOHJzYVVvMDQ0aUVSMkM4V3FfYzNZU1l4dkcyYjllR2VHblE5eG5mSkFCakF1NzV6c19WT2Z3cHNSOG9JWWNDYmxhbDhUei0yNlg2LWFsdVlvRks2Z3BxVEJwSGh1V1Z5SDEzQlYyUGs3MkdhdWlvMTRaeWdYMkpobzE1RmJpM0Z3NTVFZXhKWEFtSjVOdTc1QzloVTdldmtVMVZUSTFYdXZkZkhmZkJsVERJaWxRYWkzNEhNMVlyYkZsR2NxeTVIeU9OV3hG?oc=5
- 12/11 10:00 台股大跌原因揪3禍首！暴跌逾2000點破37K，台積電台達電聯發科⋯這檔殺跌停，國安基金護盤銀彈何時補？（今周刊） https://news.google.com/rss/articles/CBMigAFBVV95cUxPaWZzdUs1eER2N2dhaDM4T1I4aWJoZWxMNm95a0FJNlFvNWJQbWhtSG1jM1cxMkNvV3hUcWNPT1paUzB6WjJ5c3VLblBSZnF5NHQ0NVYzVnRXU3NMbVQ2SXJ1aGdDcC1XeGhKZFZZR2RiYU9Ob2htVVpSQnVWNlAwbA?oc=5
- 12/11 09:51 焦點股》聯發科：營收飆新高也沒用！AI股災來襲大跌逾5％（×3：聚財網、自由時報、自由財經） https://news.google.com/rss/articles/CBMiTEFVX3lxTE1hYWk0VlE5MFNiRFVadjFGeGU3cnctR2lYU2RNUk10OEFETzdZME1GTHJiSC1ueHlxNncxbGRnaFIzMGRyVm41REU1bDk?oc=5
- 12/11 09:46 聯發科月營收首破700億，11月轉雙增/累計年增9%（台視全球資訊網） https://news.google.com/rss/articles/CBMinAFBVV95cUxQMFhfTzU0SjZ2TGRWRmk2YjBDaGlhNm5rZm44UFZORWg1ZWwtVWVYZ2RUV0wtM21jbVF2dmE5Wm1nblh2WkxrSTlKbTFuVURNWmREX2lsbmE5QlVKbzBqNUdJVTFHS3hIZE15SEltd0pseEhhenhQM1Mtd0VJMVRJazhLMDJ6c1k5MzQxSEVlcHktX3pPSDh2ZElNU2E?oc=5
- 12/11 09:32 聯發科 11 月營收年增 52%，AI 加速器 ASIC 首度大幅放量（鏈新聞 ABMedia） https://news.google.com/rss/articles/CBMiZEFVX3lxTE9xbUFvNnlmN2pxbXMyejJsMW5qZ1pPaEtYTEFqWDFYdDNkV3RsSVI1eDdSSUQzN095czFLUkhmdXJyeXV3ZTJtZEYxUzIzek9ndXlvRXZxOHhtbzhhUDJQUUtnUGk?oc=5
- 12/11 09:25 「這檔」營收狂飆521％、連5月刷新歷史！聯發科明年ASIC營收拚160億美元雙雄新單旺到2028年（FTNN 新聞網） https://news.google.com/rss/articles/CBMiS0FVX3lxTE4xaTk5TDRsR0tBcC0wX1hIOWJpbjlfcENCckFQRDBHMURwMWJfT20xWGlYUF80UTctWUVqajV4cTRncnpDWmZrU3NnTQ?oc=5
- 12/11 09:21 聯發科技 (2454: TPE) 股價與新聞（Google） https://news.google.com/rss/articles/CBMiZEFVX3lxTE42akZ0MElIb013bmw5SFEyZXgzWWhYcUtLYzU3dTNKTFpwVDlKbjM3Sk0tbVFvWVdjeDl2amRuMDNHNC1Db1I3MlFLZ0d1bGgzZ3hVQ3hDVDNhVzVwekRqMmlVbmM?oc=5
- 12/11 09:15 台達電崩8%、聯發科挫5%！台積電重摔100元至2010元 台股開低跌1814點失守37100點大關（Yahoo股市） https://news.google.com/rss/articles/CBMiuwNBVV95cUxNWEFzNVNLTF9Qc2djanc5Z0d5czlWR2RnY2dqZ21rWHBWeUpvZkwzd09KZXU5VzlCT1k2Xy1NcjNObk5pNEw0emZUVklxZmVOZExXRjRzanNfWnlCcEZ2MVFVX0dmNFpqMlhDS2FpT0IxYTk1WWY0Q0ZLTTFubGI1TDZKQlpIb2l4Y2JGdUcwS0VNUUhMbUdoWUUtVHZlZ2dNcW1ZX182azdnc1loRFlaSFhacTZ1aV9IamV6NGJ6TXlsbzBIaTVLOXRNZkY3X2RXM0VGOW5NMnhsdHVjcU85TEVpemRkMnA3c2tkR2l0N2E5NWx1cnpZQXlVSGN6aVpFNDhKR25qc3BIZU5PM2ZGcTJxQmYydV83M1E1UnhEeEM3T2RtTGc5LWNuNW9MS0FVbk9iTHhrZFplcmR0aERzb05NdXNCZ0Y1dVpPRDA1cDl5Xy1nWEFRS2o5UURqNkg0V19zN0pPMF9WNVB2YU1wUmZpSFN2ZHUwUU11b1pTR3BhcUg3NTV1OE4yNkw1emdsVlh1SHZ0SkJwTWc5bUdiREtYU2pkcE5XUE0xQXlJYmFsdmNjUnpCN3VTQQ?oc=5
- 12/11 08:50 MediaTek November revenue jumps 52% as ASIC revenue starts to contribute（digitimes） https://news.google.com/rss/articles/CBMiiwFBVV95cUxOcHU0dVBOdmlXYVdFNXBvbVhBaTlkb0prVkZidHhOREpPeW5aNDRnLVVGSDl4bnV3enRDWlRpLS1HM3NyWnc4Q21OVDB2OVZ3VmgzTjg3ODVUTU1nTkJOS0hXdklJUlptNnJRWUFXOG9nQXZtdnVqZTA1S29EdzBUOS1NQzhfVmNJMVgw?oc=5
- 12/11 08:23 《半導體》ASIC猛 聯發科、世芯財報靚（×2：中時新聞網、富聯網） https://news.google.com/rss/articles/CBMiiAFBVV95cUxPODJ6dTZ3YlhVOWF5VDhOeklFcF9JVmoydWdKYVlaeGMtS1hYTi1qX0d0RVhDRlo4TW5RVHJad01iZ0ptUWRyaVFhdUU1UmdpVXJISTBqU2J0cTVKTWM5RnlURmxLclh4Yml4azVfbkM5eGtObWFURldsemF6S2VnYVA2UjgxcEQt?oc=5
- 12/11 08:07 年化配息率衝14%！00401A擁聯發科、日月光、瑞昱 月配0.133元今最後買進日（Yahoo股市） https://news.google.com/rss/articles/CBMiuAJBVV95cUxNZTNMZV8yVFhYekJZaV9lRzQycGpVaGlsNDVHaG1UbXFSVHhDN2xFYThHVHpsMC1ScUE2Q2NCSmpMUHlDRnZLSFgtdTh5R1RydzZDaGZvdDhVVlFyUnp6VjB1YkRYT2tkaUktcmtoaVJyOVRnTWg0U1lraHowQmFubzhya3RRM3U3UVlBMmh1UmJsODBVNmtxamdpV05uaG9YUzhBNjlvTy1UemN3elp1X0hUT0FWOUFUS1QwTnMxQ18zQUZ2TnVmTEFvdjZadE5ibWRJcHJCZzRTS1o5SUtidC1OZDlidjdjTDk0Z2RuZXJjV0J0RUttd3NyR3lrM2VUZmVNVUJ1bVVoWF9NaVowbXVKR3hQTDAzZVRoU2xSeEl5NHNMLUtvTkFpVnZuLUlrQXFyV1Y1Znk?oc=5
- 12/11 07:31 Optus, Ericsson and MediaTek Achieve 5G Milestone（Content + Technology） https://news.google.com/rss/articles/CBMinwFBVV95cUxOMWdKV2VwZkxlTXlsTHVTcGdIOVN5UGlMNlpBOEVNYWM1SFd6emhsTm5zSFBHd3VuS0FFQ3pDWVlWSjdYdV8zeTV0bUVyZVRXYWxBS1JJTFQtN1JtMDByM1pTbnplblJiUUE1OERMVWJyYlpXUVl0ejBqVjc4bzJGODIyamlkMVg2Q2M4bkI0bk43XzZ1NnlMUWU0T2xpaW8?oc=5
- 12/11 06:30 美科技巨頭瘋自研晶片 養肥聯發科、世芯、創意（民報） https://news.google.com/rss/articles/CBMiZEFVX3lxTE5mLWpWMXV3Z0k2MjdFTHNWNzhKYkR3VkdpN3pUc213U3pFbVp4WTZSelRTa2hCZk5JYzhZYXRZd09VVG9la2lxRGNIcVlnR2xqSFZPZ2RIMkhnZm83c0xiOTJqdFI?oc=5
- 12/11 06:05 【即時新聞】聯發科受惠ASIC放量營運看旺，高盛證券維持目標價7,100元！（×2：CMoney、CMoney投資網誌） https://news.google.com/rss/articles/CBMiWEFVX3lxTE8tZUt4T3M0RHN4a0VvY1lILUkyNGNGWURMQURjbzBQWWhNV0ExeDZCcnNZeW40al81bjJtSE5rc2kxN1JNZDV2R1pnNVZnWDVXam9vZ1BMVjM?oc=5
- 12/11 05:36 熱門股》業績大補 聯發科挑戰反壓（×3：聚財網、自由時報、自由財經） https://news.google.com/rss/articles/CBMiTEFVX3lxTE1kLTlRTzdaWGlxcmRONjR5WUE1R0s1dDFqSWNLM2hMa3RLZnlZMG9DdHJmZ3NvUlRWeVJmd1hYMXo0WGk0amVncXJHVXg?oc=5
- 12/11 05:00 聯發科11月營收715億、暴增逾52%！ 高盛力挺喊驚人目標價（聚財網） https://news.google.com/rss/articles/CBMiTEFVX3lxTFAtTDlfREQzYmNlTG16RUlzUVAtVFVxUkNxLW1xcDd3OHZKQmMtRVlFcFYtUkU5ZTRvX3BJanc5WjRaUV9uZEtPUzlEMlA?oc=5
- 12/11 04:10 中華電、聯發科 扮多軍雙箭頭（×2：中時新聞網、工商時報） https://news.google.com/rss/articles/CBMia0FVX3lxTE1pX3JZRjFjVTd2VUlnaDJVRXFTWDR4TVRNRU44b1lzMmozLWhiY1A5NVphNW9LVFFZSmdfMEhkUDdvbWZ0Ty1xQlQ0R1ROOXdsdi1EMzA0cWR3Ty1SLW1xRHhzNWhOREQtaVNN?oc=5
- 12/11 03:04 TWA00 加權指數- 多產業11月營收報喜，聯發科創單月新高- 股市爆料同學會（CMoney） https://news.google.com/rss/articles/CBMiWEFVX3lxTFBIam9FWi1rY3JnWUlqdmhsUzdqdkFpMnpXV1RfbXN1QmhLdmdlOG9TZmxpZ25VNFBjMXBrTHJQamJNZm9MUzU4T0U0MVFmNnFmaVRtU1QzUno?oc=5
- 12/11 03:02 高盛看好聯發科三大成長動能 維持7,100元目標價（UDN） https://news.google.com/rss/articles/CBMiUEFVX3lxTE1rQlRnNDA3cFJCandiNEt6cEFGeGJidnZXTFNnZmZYdzJZXzhqcUZWT3R1b1l2ZWFBbnZmTGo5UTBrWmJOZnd1bmlEUjZRVHN40gFWQVVfeXFMTldETkFqNmNCWXlzVGRieDFrNlI3MUVuYVdKYUhnTmVOX3NhdkJuUFotODQ5R3dPdl83cXRFdFhxWFN2eDVBQkF4R3p6eUl0dEZMejJPMHc?oc=5
- 12/11 03:00 ASIC雙雄營收噴發！聯發科月增近3成、世芯-KY連5月創高- 日報（工商時報） https://news.google.com/rss/articles/CBMiX0FVX3lxTE4tQlhPWEtOUlZydEhNSlVlUl92V001VG1kMnZCcTRsS0FJc1VTWXpJQWhuNTlFVlh3eFl1Y3c3TktpSmZHa09WdnhTeTdDRFNpUXowdXBPcXhSUXMwTWRJ?oc=5
- 12/11 00:12 討論牆 | 法人動向｜外資賣台積電105億、轉買聯發科57億 博通財報後AI資金換手（LINE TODAY） https://news.google.com/rss/articles/CBMiZEFVX3lxTE5ETXA5c2dBZjFZUUxTcGZCVnA3QXpLenN6b01UWVJBUHduZXJrUFRKQmJIaDB5aTR5T1N6b2ZhQzZERUtSYVRPTEV1eUZCLU84ZW80WVdrM0RZS3VYSjNOX2s4VzQ?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-10 18:20）
- 預測機率：上漲 29%→5%（-25 個百分點）／盤整 17%→3%／下跌 54%→92%
- 規則分數變動較大：美股四大指數(前一美股日) +0→-9、Google(GOOGL)正規盤收盤漲跌 +0→-9、VIX恐慌指數 -2→-10、費半與台積電 +0→-4、美元指數/美債10年 -1→-4、融資融券餘額變化 -2→+0
- 新出現的新聞標題：
  - [烏俄] 俄烏戰爭｜普京年終記者會 拒提停戰時間表 - singtao.ca（12/10）
  - [烏俄] 烏克蘭無人機襲擊俄南部油庫引發大火 重創俄軍資金鏈 | 民視新聞網 - LINE TODAY（12/09）
  - [烏俄] 普京放狠話：拿不下頓巴斯絕不停火 - 新唐人電視台（12/11）
  - [烏俄] 普京拋停戰條件 傳俄在北約邊境大舉增兵(圖) - 歐洲 - - (移動版) - 看中国网（12/10）
  - [美伊] 中東簽「麥加防禦協定」能取代美國嗎？2027波灣國家的安全新賭局 - 天下雜誌（12/11）
  - [美伊] (影) 不藏了 俄製戰機現蹤伊朗! 美眾院通過限制對伊動武決議 4共和黨人倒戈 | Newtalk - LINE TODAY（12/11）
  - [美伊] 限制軍事行動！美國眾院通過決議要求結束伊朗戰爭 - 民視新聞網（12/10）
  - [美伊] IMF：伊朗經濟受戰爭重創　海運石油出口歸零 - 經濟日報（12/10）
  - [美伊] 伊戰逾9個月 美官員：還在探討何謂勝利 像無止境打地鼠 - 世界新聞網（12/09）
  - [美伊] 美軍封鎖讓伊朗海運石油出口歸零！國際貨幣基金指美以戰事重創經濟，伊朗半數地區學校停課逾一週| 中央社 | 財經 - 風傳媒（12/10）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**12/10**（共 19 次即時執行，同一天多次取機率平均；待驗證 1 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 12 | 42% | 42% | 0.907 |
| 標準版（同一次執行，不含即時資料） | 12 | 50% | 50% | 0.927 |
| 排程版（僅計同日有排程預測者） | 11 | 91% | 91% | 0.745 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 271.81 → 最新 269.87（-0.71%，盤後，12/11 08:59 台北）
- 博通(AVGO)：正規盤收 322.25 → 最新 319.50（-0.85%，盤後，12/11 08:59 台北）
- 高通(QCOM)：正規盤收 151.93 → 最新 151.67（-0.18%，盤後，12/11 08:59 台北）
- 已套用：Google -3.74%→-4.42%、博通 +1.99%→+1.12%、高通 -5.60%→-5.76%
- 標準版預測(不含即時資料)：上漲 5% ／ 盤整 3% ／ 下跌 93%

## 參考價位(情境，以目前價位 3795.0 計)
- 上漲情境：3923.0（+3.37%）／盤整：3796.9（+0.05%）／下跌：3699.4（-2.52%）
- 機率加權預期價：**3712.7（-2.17%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：Google股價(+0.20)、5日漲跌(+0.14)、道瓊(+0.09)、S&P500(+0.08)、60日均線乖離(+0.07)
- 壓低「上漲」最多：費半(-0.76)、那斯達克(-0.63)、美元指數(-0.61)、高通(-0.39)、VIX變化(-0.33)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | -555 張 | +0 | +0.00 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | -1,004 張 | -1 | -0.03 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | 79 張 | +0 | +0.00 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | -1,479 張 | -1 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.43%（5日 -0.06 個百分點） | -1 | +0.00 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 11,108 張（5日 -0.27%）／融券 49 張（5日 +28.95%） | +0 | -0.00 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.49x | +0 | -0.27 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 1/3 條之上 | +0 | +0.05 | 模型 |
| 9 | 技術 | RSI(14) | 48.4 | +0 | -0.00 | 模型 |
| 10 | 技術 | KD與MACD | K=28, MACD柱=+0.14% | -2 | -0.15 | 模型 |
| 11 | 技術 | 布林通道位置 | -0.06 | +0 | +0.06 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 47% (0=低點,100=高點) | +0 | +0.04 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | -3.13% / -2.91% / -3.03% / -4.69% | -9 | -0.46 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 26.2 (+26.53%) | -10 | -0.54 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -0.78% | -3 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY +0.97% / 10Y -0.008 | -4 | -0.61 | 模型 |
| 17 | 國際 | 美元兌新台幣 | +0.12% | -2 | +0.01 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX -4.69% / 台積電 -0.14% | -4 | -0.79 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | -5.60% / +1.99% / +1.14% / -2.39% | -2 | -0.38 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 熱度 8 則｜聯發科AI ASIC放量助攻 11月營收衝715.05億元、年增52.5％ - UDN（12/10） ｜ 鈺創開發AI記憶體，邊緣資料中心拓日歐商機 - 台視全球資訊網（12/10） | +0 | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 29 則｜聯發科（2454）11 月營收創今年新高，股價漲 5.27% - 口袋證券（12/10） ｜ AI ASIC點火聯發科營收噴了！11月暴衝5成至712億元新高、12月拚戰單月千億元/ 財經焦點 - 太報 TaiSounds（12/10） | +0 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | -3.74% | -9 | +0.20 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 271.81 → 最新 269.87（-0.71%，12/11 08:59 台北） | -2 | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 熱度 39 則｜英特爾先進封裝設計定案 傳聯發科操刀的 Google 第九代 TPU 率先採用 - 經濟日報（12/04） ｜ 聯發科或成合作夥伴！Google TPU v10傳導入512GB HBM5 - 加密城市CryptoCity（12/05） | +0 | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 8 則｜Google’s 9th-Gen TPU: CoWoS vs EMIB-T, 0 Confirmed - shattered.io（12/07） ｜ Broadcom Earnings: Be Greedy When Others Are Fearful - Morningstar（12/10） | +1 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 10 則｜Alphabet: TPUs Just Found Their Anchor Tenant (NASDAQ:GOOG) - Seeking Alpha（12/04） ｜ Prediction: The AI Boom Is Just Getting Started for This Magnificent 7 Stock - 24/7 Wall St.（12/04） | +0 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | +0.00% / +0.54% | -1 | +0.01 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 熱度 9 則｜俄烏明年停火有望？烏前總司令瑟爾斯基：沿既有戰線停戰最符現實 - 自由軍武頻道（12/09） ｜ 澤連斯基稱願隨時停火但俄國不同意英情報機構指俄軍高層準備推翻普丁/ 國際 - Newtalk新聞（12/09） | +2 | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 熱度 36 則｜中東簽「麥加防禦協定」能取代美國嗎？2027波灣國家的安全新賭局 - 天下雜誌（12/11） ｜ (影) 不藏了 俄製戰機現蹤伊朗! 美眾院通過限制對伊動武決議 4共和黨人倒戈 / Newtalk - LINE TODAY（12/11） | -1 | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 41 則｜川普延長貿易休戰 40%關稅留後手 晶片令受矚 - 新唐人亞太電視台（12/11） ｜ G20前夕川普鬆口延長美中貿易休戰 晶片禁令與40%關稅再成焦點 - DIGITIMES（12/11） | -3 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 100 則｜川普轟Fed利率政策瘋狂批華許沒勇氣帶頭降息- 新聞 - MoneyDJ（12/11） ｜ Fed偏鷹別急著砍債券！00985D逆勢走強：票息升高不用等降息/ 存股族愛ETF / 股市 - UDN（12/11） | -3 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 37 則｜【即時新聞】聯發科受惠ASIC放量營運看旺，高盛證券維持目標價7,100元！ - CMoney投資網誌（12/10） ｜ 【即時新聞】聯發科受惠ASIC放量營運看旺，高盛證券維持目標價7,100元！ - CMoney（12/10） | +2 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | -0.10 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-2.99** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。