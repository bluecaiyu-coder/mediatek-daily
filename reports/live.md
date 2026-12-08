# 聯發科(2454) 每日日報
產生時間：2026-12-08 11:31 (台北)　資料日：2026-12-07　收盤：3725.0　模式：即時模式(手動)

## 次一交易日預測
- **上漲 18% ／ 盤整 11% ／ 下跌 71%** → 明顯偏空（上漲−下跌 -53 個百分點），信心：高
- 規則化因子加權均分(-10~+10；我訂的簡易規則，非模型輸出，與預測機率不同)：-1.1
- 模型輸入：37 個特徵(含法人籌碼)

## 樣本外回測(滾動式，不偷看未來)
- 回測天數：606；訓練視窗 500 日，每 20 日往前滾動
- 三分類命中率：**47.9%**(永遠猜最常見類別基準線：40.1%)
- 漲跌方向命中率(排除盤整日，共 495 天)：**60.4%**(永遠猜漲基準線：49.3%)
- 是否達成 90% 目標：**否**　(長期穩定的次日預測，超過 60% 就已非常罕見；若回測出現 90% 以上，應先懷疑資料洩漏或過擬合)

## 實盤追蹤(本腳本每日預測 vs 實際)
- 已驗證 29 天；三分類命中 55.2%；方向命中 57.1%(n=28)

- 已驗證 28 天；三分類命中 15/28（54%，純猜約 33%）。有明確方向（上漲與下跌機率差≥8 個百分點）且實際非盤整的判斷 24 次，命中 13 次（54%，95% 信賴區間 35%–72%；純猜約 50%）。樣本少時區間很寬，無法據此判斷模型好壞；紀錄也混有不同版本的模型。

## 今日操作參考：買進／賣出情境說明
- **訊號偏向「賣出」方，但強度與可靠度有限**（模型判斷「明顯偏空」，訊號可靠度「低」）
- 完整理由：
  1. 模型機率：上漲 18%／盤整 11%／下跌 71%，上漲減下跌為 -53 個百分點，判斷為「明顯偏空」。
  2. 模型的主要依據：推高上漲機率的是 5日漲跌（+0.20）、WTI油價（+0.16）、布林位置（+0.15）；壓低的是 費半（-0.63）、台積電（-0.54）、那斯達克（-0.34）。數值是對 ln(上漲/下跌) 的貢獻，絕對值越大影響越大。
  3. 價格面：收盤 3725.0，單日 -3.25%、近 5 日 -6.8%，位於近 20 日高低區間的 46% 處；近 20 日日波動 6.2%，約為近一年平均的 1.4 倍。
  4. 籌碼面：外資近5日買賣超(聯發科)：-7 張；三大法人合計(依張數加總)：326 張。
  5. 規則化因子加權均分為 -1.1（−10 偏空到 +10 偏多），是依我訂的簡易規則計算，用來對照模型，不是模型輸出。
  6. 可靠度：回測方向命中 60%（永遠猜漲 49%）；實盤有明確方向的判斷 13/24 次命中（54%，95% 區間 35%–72%）。實盤區間尚未明確高於 50%，所以判斷的可信度為「低」。
  7. 模型看不到的事：新聞、法說會與財測、客戶訂單、出口管制都不在模型內；台股單日漲跌幅限制 ±10%，鎖漲停或跌停時量價資訊會失真。
- 目前空手：模型沒有看到向上的優勢。若想進場，常見的做法是等價格與籌碼出現轉向訊號，或只用小部位分批，而不是在偏空的日子一次買進。
- 已經持有：可以先檢視部位大小、成本與停損停利條件。如果部位已超出你能承受的波動，偏空日是檢討是否降低曝險的時點之一；但是否賣出取決於你的持有期間與風險承受度，不該只看這一天的預測。
- 出現這些情況，這個判斷就可能失效：開盤後走勢與預測相反，且成交量明顯放大；美股費半或台指期夜盤方向與預測相反；法說會、財測、客戶訂單、出口管制等重大消息出現；大盤出現單日異常波動或連續漲跌停
- 註：本節由程式依固定規則自動整理，是資訊彙整，不是投資建議；作者與 Claude 都不是投資顧問。個股次日方向的長期命中率通常只比猜測略高，請依自己的資金、持有期間與風險承受度自行判斷。

## 聯發科新聞：今日 12/08（26 則報導 → 21 個事件）
- 12/08 11:26 【即時新聞】聯發科(2454)強彈205元撐盤，這「4檔概念股」買氣爆棚！（×2：CMoney、CMoney投資網誌） https://news.google.com/rss/articles/CBMiZ0FVX3lxTE01enUxVHhnbjdSeVdwTU15N1NwejR3N3pEZ3JUY19SazhhTDZ5YU9UaEVJM3pIMUY4VnVaTFZ3TE5vQWhRUUVGR3ktVk5INGtXNHpkS2dyWVcxMUJlLW1xMVBzejBMR0k?oc=5
- 12/08 11:21 1 PLN to MEDIATEK | Convert Polish Zloty to MediaTek Inc (Derivatives)（×3：WEEX） https://news.google.com/rss/articles/CBMibkFVX3lxTE55YlY4aXlWd0V6a19nVHB0dnB6RzlFQmZqaTNrVmhrNUE1T005YVlJdWI5b1hkaUx0bXFtaVBZbVlBV2NyVDF1TmhjMWpQQjh2bzlIcEUySkl2QkhvRzI2RVdVSVU4SS1OWnl1bmxn?oc=5
- 12/08 11:21 1 MEDIATEK to ARS: Live Exchange Rate（WEEX） https://news.google.com/rss/articles/CBMia0FVX3lxTE0xRmhYNlVkLUxpemZ2bUhRYnA3dFZFTnh5VUNfQzdmLUNNbFp0WWFQNF9NekwwQU0xcG1RQnNQZGRWY2w2WUFsRk5RNGZuNXMxQnhtbTg0YkpqM1RMYjRLSjRuVmwzN3dnUi00?oc=5
- 12/08 11:04 權值股點火！台股重返3萬9千點大關 台積電漲5元、聯發科漲2.15%（Yahoo股市） https://news.google.com/rss/articles/CBMi_AJBVV95cUxQYXNnNnZlN3FZdU9UWS1lLUZIWWRxdUhZdEhCTnlPcHdsMXNncTRpTTJubUtnT0xSLVhjRnNkRlJPc1E4R3BnME9OUXlUSnNOSzh4cjRtZzdBcllDSTVINEVubmNUQ1luNmIxUW9BdHVCeUdkU3FJZWUwTC1ZZUxzbDk2LTBrNFk1RVZYRnV3R0VFaThKYXZsdWM1M0RCQWIyNm9NaEZlTWtzWnE2eGxXQXRUZzBqYkt1bjdzWk1aTWJ6U0hXU3RURFlRblh1VlA5TmVDN2JvMDdQQXk5WXhrWlFobVo3MFdBS2p1c3ZtSTNUUkxlcmhnbHpYUkI1OE54aVB0dTB3UlVXSTBSdmM1cUVGVDZ6SUhkWkYwTnJuQWhYMUNkVHEtbnh4TXFJNkJjTzdJOHBhOTJfNlVBSnFTYzhOZXVNVUNSRTZFbGdNdEduTHV5VGxpek85cktmY21mQ0ZzSEdVamQwQV9SX0NOclNzcWhDc3lGa3ZHLQ?oc=5
- 12/08 10:52 AI新戰場！聯發科攜手輝達，攻進AI PC與車用市場（遠見雜誌） https://news.google.com/rss/articles/CBMiTkFVX3lxTE5vcmdKb213Rk5rc0JrelJpMko5WC1EcHoyTmwxcGYwV19kRlFza0UyV0FYWGNpMGdJeXU1a0NIY1lycTQ3NmNzZFdvMVdrZw?oc=5
- 12/08 10:38 聯發科10月底預警成真！TPU出貨預估不變 營收財測為何縮水576億？（旺得富理財網） https://news.google.com/rss/articles/CBMiakFVX3lxTE1hQmxOc0VvRXgxZUFTd1JzblNpNEpUR2NQQkQ5WERtcFo0akJKcFdGc09NQ2FFS29CRUt5c0VjUkktV2Jtc1A5dU41cDRjMzgzU3ZmcHZWUWRhclM2dkpjWFZSOXNVSFZ2Z1E?oc=5
- 12/08 10:37 【即時新聞】聯發科最新封裝專利曝光，盤中急拉百元低接買盤轉強！（CMoney） https://news.google.com/rss/articles/CBMiZ0FVX3lxTE5QbnY3NE01ZmotSG03ekVUbEtSMFBPZk5yMjA1RXdSdVpwa3kzblNIOVdSNXI1UWc2bkZJWXdTdnNpRW01VWZZa29FeHlFRlNIQkkzeHVyMVJ0Q01uSERzYm1Mb0hLZWc?oc=5
- 12/08 10:06 皇翔又賣在阿呆谷？才剛砍聯發科83張「認賠1613萬」 今早股價急拉逾百元（Yahoo股市） https://news.google.com/rss/articles/CBMizANBVV95cUxOYzV3Zy1ibi1kMG5EYUprTFFxbGNxRThLT2ZScmxleHpEQ1Vrbnc4VWFLSWI3SXBHU0xnLVYxZ29ZVFNGUEt3SU5qOXhOQWxGVUZyTnNfcXFHUVloZzV4cm1jTFVvMHJ2MlBWMGtVZTFSVlFzdk5UMXFyVFV0TmVBV1BIMk9kME03V3A1blFJMnkxemxnRjFHa095V2RwUE1wY2lGX2cyUnFJbmN2bG5Sc1FvbWltZlc0ZTNGUGtKQ0Z1Z3lidzRoMnRZQnRXZ08yWmRFQUI4LXcyUm5XNUV0SXNBVllhMFRlSGxUY3psNF9NSVVjTlNUbF9qOTNMLV94YjZlWVJYMmxSNi1Jc0dGVTJwREhzTjNPTGljVmlOQ29pU192QzQyWWtCNXBnbnJ6QzRLTjVWZm15UWVULW9mYmFOOE5oT3Zuc1V4UUZjQk9EZTE2Y3FiYzdXS0tIQWxxQ1ZoODQtU3ExYXE3ak1jOVBXMHBPWWpKRXpaWGRCS3c4YV83U2RQNHF0ZjRzTHZZU0d4WEMtMG5iemR0c0pMdWxkZmRaY0djYlA0NVlFRlVCdDhZV0V0b3IyalpxT0dWQ21PT3BZV1ZpRU43?oc=5
- 12/08 09:57 台股又V轉！聯發科、英業達喊衝 指數低點急拉860點（自由財經） https://news.google.com/rss/articles/CBMiX0FVX3lxTE5oS05QSXd2Wk1ZTjk4UTlIZl9weHNWZy1wUWNITTJMV2ZTQUFpZEFLZ3dUNmVGQzFBQkVsVDZFdVFYbnFINFRJUGstRE9ycWNmMXRTdVVXTFhhZG9vX09B0gFkQVVfeXFMTUpTLThjc01pLUZjbXgtUzNMNUJtdUZ0LU9JeFF0QkMyZkFac1FuNW5YN0VPdWdJT21PeUNfWGdVYXlOeGlkZHBIMFRhLXJuSVk1WG5xVDNrNUdkRzdBVjlSeXhaVA?oc=5
- 12/08 09:45 聯發科傳開發混合封裝技術 結合台積電CoWoS與英特爾EMIB（PChome Online 新聞） https://news.google.com/rss/articles/CBMijAFBVV95cUxNWGhnSU9kc0pVbHozZ1BXRzFfNlVTMEhRc2lKWWdHbFB2emE0UFZ1bjJhTFE4SFM0NkgwUmZDQ1c0UElOOWJtbXg4YWUtZEpRaFJCejA4eWhWUDJSVFNrT1dwa0pUSWFNZVJZUzREbDU1YTZGZUtKSHk5QVhnNFFXekt5VGNadWFWMFAzTQ?oc=5
- 12/08 09:44 輝達跌倒、發哥起跑？聯發科一度急拉205元 昨抄底1張現賺近29萬（Yahoo股市） https://news.google.com/rss/articles/CBMinANBVV95cUxQXzllYlRzcmtOTTJJZS0tOE5KM0dLYVVWakFUU2M5R3duVk93ZnMyVEZFYnR2ZThweGZXaWlwblZDSUdwc19fRUhzUWhoVm9EUnVFNzNQLU1LYlFudWNYOWFXWlhUa1AyM05DbkFOQVBhd0ViMjZLajdUMVhLYm10UFdGRlQ4TDlIS3Q3MDFLbm9aQUQ5Ry11TzBKT0dUSHhsMHRsYmV1ckFYUjVRUzNZS1c3a09UbzRuZW4xUWFhRTd3YTF5bkx3bjN0NF9BVnd1V0xxQlNSN1dmTXFPS1dnSWRXUVA5MzZFTjNobEFEYWVKcEM4bWl1UFZaNEpGNW56YzAzd01LSFBWQjdOQjE1SVZLbHpwMVdWS1VVN3ZEVWFmRlFsTTVrQ3NhSEszZ3gyaFJsZkpDcWd6NGVLNWtiaEk3azBuU2dXeEMxaWxYRnJFekM4WU1PZGN5dmpBalUtSE5jVmlqWlhoM2dkd1A1N2pOOHU1RVVJZmtoVXFpSTB3NFF4cm9iVFN1azhHNzF6bWZJOVZfMEJjZFlF?oc=5
- 12/08 09:40 〈台股開盤〉開盤一度跌逾600點後收斂由黑翻紅 聯發科、鴻海翻紅 台積電跌約1%（鉅亨網） https://news.google.com/rss/articles/CBMiT0FVX3lxTE12UFJoYWxDaUFkdzZCWGVZa0VNc0lzV3VXSnVJdEppR3p5OTJZdVM1TjVCMVNVRzVtazJYaWxvSExhWTBtYU56WGR6dkU1TUk?oc=5
- 12/08 09:39 MediaTek-Denso Automotive Chip Project Faces Uncertainty as Toyota Holds Back（marketscreener.com） https://news.google.com/rss/articles/CBMiygFBVV95cUxQRFBsTzlfei15RWVkUF84MUppMVA3RDJDQVdEeFlrTmplN1FMdzNmQzY1ZGtvUXFrRXBVR2l4aVdIMzRmTjRrcTBJcERSdW1lWEx1S0tiVldZSHhNcjdNU0FjTjVOMjNhbU9la19pZUV0d1ZVVnpZbk1ndHFJU0llM0dBR2E0dDhXZ01DSUplNVVfOGNiR0ltTVBmQlI4Q2dkdDdoSVhXTVM2SHozRlpIVHZlY2dWbHpkZjlEdjNoRlB4NlZoTXdJVnhB?oc=5
- 12/08 09:32 英業達漲5%！ 聯發科、台塑四寶撐盤 台股600點跌幅收復了（×2：Yahoo股市、東森電視） https://news.google.com/rss/articles/CBMi4AJBVV95cUxPZE9zOUtqcmpIamFqdDZSWFdrc0d6MlEtWjFJSVpyNW9zZXZvU3cyWDZzTV82XzEzRnhUWjcwSUZuUGJVODdxQUZodEpqZ05KM29reHpKT05RS3E0NFQ3ZGdSYUhGbno5cW8tX05XNUV5dG1laXhQeVFkOGw0OGlYQVhNWFZ5bU0yMTBKTWZuMkxyeEo4U05YLWJScTBZeWVoSWEzMXhUSXhUVXlyaTU5SkJSTFd1WE1jZE1wQklKWHl2Tzk3Rno1VVZER0J6d19iaG0wcHZQSmFBcnp1c2I5SlV6QmxuTVZ3NEIwVVpGYjllM1Bmalc4UFlxa2czY2MwZ3N3U3FIMTZxNXlSVXJmMS1iYnA0dF81cXNKS1pLUVFZWmg4eDBES3ZpOWctNGJXVlpmLXhsalplYko0YnVPLUI5TmlDbE1Fc25QeHhhTlp6a3NJV053cTZFbVFaczNr?oc=5
- 12/08 09:26 融資斷頭浮額清洗＋ASIC指標領軍突圍台股早盤大震盪聯發科等上揚小漲- 證券（工商時報） https://news.google.com/rss/articles/CBMiX0FVX3lxTE10UEYtUWVTNzhZeThnSEF6dlVaWVItbDJwRkdoaXg1YmdPbUpDME5zcmFULW5obFlRQ3V2QmF5dDFwcGRpYjdYQUx0UFlLbGZMZ21leU4yX2d5YmU4eUxB?oc=5
- 12/08 09:21 台股開低一度急殺逾640點！聯發科、鴻海翻紅突圍 多空38,800關前激戰 | 市場焦點 | 證券（×2：UDN、經濟日報） https://news.google.com/rss/articles/CBMieEFVX3lxTFA5a1lXeTNvdUE3Q2syM3YxQnFwZlFJb0pyZnJBNEZwcS1xeGc5NC02NDNybTZPWDcwOG5NTEh2OElKTkRvcEZXc2xZYmxvNGhSVnJsczVqU2pITmVNREN0REh2YlRFVmhGV2NlR3V3YS1PdHN0VV9hcQ?oc=5
- 12/08 08:13 【台股盤中】聯發科、鴻海止血 台股開低翻紅 震盪逾800點、站回39K（非凡新聞台） https://news.google.com/rss/articles/CBMiYEFVX3lxTFBfd0hRZUEyemg3cVdzcE1LX3Zjdl9XaGFleHhHa25GTWEyclpuWFo0bk5VaFJWQTJHbFZRQ3ZkV1VjYzFPMTRFOS1BN2o1ZXJCcVplTk12QUc1NThmMXVXRg?oc=5
- 12/08 07:05 MediaTek patent filing pairs TSMC and Intel packaging for AI chips（digitimes） https://news.google.com/rss/articles/CBMikAFBVV95cUxNb04yX2U5aWpUMUpsbTdIUVhkd21VbFJldHl1cjB6RUNWRjdJNmJjaDlMc2ttU3lmdU5uTllVYWEyTXdOZXYzdXVUb0ZFTFcxWFJJYmhVUVp6cG04bFhVUnZlMldHSEhocGZwdnZCc3Q3OE5Yc2tBcFU0bWtZTWRPN19ITS1RVDdrME41eWJnenA?oc=5
- 12/08 05:53 Open source firmware for MediaTek MT7601U USB WiFi cards（Adafruit） https://news.google.com/rss/articles/CBMimgFBVV95cUxQYnNOenRCM29VRENiVWQwZGRPZ1RSaWlpdnFkTUwzTzJoOEFoVjU1MVEzdXdkcXpPT2sxUzdYZFBScWNjSG42elJfNHlWTFRPWjAwQ1VZcUtxTG5DdkE2NmJxWEVXam56RUQ5TTFoLVJ4SHlxUzlwclRfcTdPd3A5MlNYSzRBaVZ3UkZDMFRwMGxhSzMwTDQtZDdn?oc=5
- 12/08 02:07 MediaTek Inc. (2454.TW) Stock Price, News, Quote & History（Yahoo! Finance Canada） https://news.google.com/rss/articles/CBMiVkFVX3lxTE5EVVZuZ3pWN1Z3VVFGYWk3b1FHdHBxZ0oxYUtkUTlKQXNERktVNnI5bVdYb3gwZ1plVi1hYVZFQXFkWF9peURQR1V0eXZsY29KczZQbW1B?oc=5
- 12/08 01:44 Tensor G6 vs MediaTek Dimensity 9500: Benchmark score, spec sheet, and more（Gizmochina） https://news.google.com/rss/articles/CBMisAFBVV95cUxQRmI3Vk5GTnN6aHVrSWtMZTk4ZGtSeTVGVjlpSTlncTZyZmJDaEl5SVB4R2VHTmdRd09MRHphWjVQTGxLam1nOENIcG5VT1p1b1h2RGs3VXl3ODhWUVRDc0kzSng1RGpFbWJVbFlrWFV2M0ttZk15TlFnNVBuYmZBdzRXcFRZMUNrVGdkal9FU2JWSTZIV0hsOGhGc3k4NEQxaUdRODhiM1gxLUJ4RTlJVg?oc=5
- 註：僅即時版（手動更新）顯示，不進預測模型；來源 Google News，只列標題含聯發科／發哥／2454／MediaTek 者，可能漏列，請自行判讀。

## 自上次執行以來的變化（排程版，2026-12-07 11:47）
- 預測機率：上漲 14%→18%（+4 個百分點）／盤整 17%→11%／下跌 69%→71%　※資料日已不同(新交易日)
- 規則分數變動較大：美元兌新台幣 +2→-6、Google(GOOGL)正規盤收盤漲跌 -5→+2、VIX恐慌指數 -9→-4、KD與MACD +1→-2、美股四大指數(前一美股日) -8→-5、那斯達克期貨(夜盤參考) -1→-4
- 新出現的新聞標題：
  - [美中] 美國晶片管制白忙一場？中企使用東南亞6成算力 背後有75億美元美資 - 經濟日報（12/08）
  - [美中] 黃仁勳復職爭議持續發酵！輝達總法律顧問183頁證詞曝光 美副總統籲強化晶片出口管制 - 鉅亨網（12/08）
  - [美中] 川普關稅幫了解放軍機器人一把？美智庫學者示警：單打獨鬥難敵軍民融合，華府應對台灣等盟友降稅| 李忠謙 | VIP - 風傳媒（12/08）
  - [美中] 輝達法務長向美國會作證 稱Megaspeed審查無異常 - 民視財經網（12/07）
  - [美中] 東南亞如何憑藉Nvidia晶片與華爾街資金 成為中國AI算力樞紐 - 世界新聞網（12/07）
  - [美中] 自行車雙雄明年迎轉單復甦- 產業特刊- 工商時報 - 中時新聞網（12/07）
  - [美中] 美股23小時交易制正式上路 重塑全球定價權與美中金融戰新局 - 余紀忠文教基金會（12/07）
  - [美中] 輝達晶片出口管制收緊 分析：料擴大美中AI模型差距 | 太報 - LINE TODAY（12/07）
  - [美中] 輝達法務長眾院作證逐字稿出爐 稱不知黃仁勳在想什麼 - TVBS新聞（12/07）
  - [美中] AI伺服器走私風波延燒！路透 : 台美正聯手追查「非法轉運」至中國 - 自由財經（12/07）
- 註：新聞不進預測模型，新聞本身不會改變上漲／下跌機率；機率的變化只來自股價、匯率、盤後價等市場資料。新聞請自行判讀。

## 方案比對：即時版 vs 標準版
- 已累積可比對交易日：**10/10**（共 17 次即時執行，同一天多次取機率平均；待驗證 1 筆）

| 方案 | 天數 | 方向命中率 | 三分類命中率 | 平均對數損失(低=好) |
|---|---|---|---|---|
| 即時版（套用即時資料） | 10 | 50% | 50% | 0.826 |
| 標準版（同一次執行，不含即時資料） | 10 | 60% | 60% | 0.846 |
| 排程版（僅計同日有排程預測者） | 10 | 90% | 90% | 0.739 |
- 即時版與標準版方向判斷不同的天數：1（即時版對 0／標準版對 1）
- 即時版與標準版的方向判斷分歧天數太少，無法用方向命中率分出優劣；可參考對數損失(越低代表機率越貼近實際)。
- 樣本很小，命中率本來就在 50% 附近，僅供初步參考。

## 即時行情(即時版預測已套用)
- Google(GOOGL)：正規盤收 287.76 → 最新 287.82（+0.02%，盤後，12/08 08:57 台北）
- 博通(AVGO)：正規盤收 310.32 → 最新 308.83（-0.48%，盤後，12/08 08:59 台北）
- 高通(QCOM)：正規盤收 155.96 → 最新 156.70（+0.47%，盤後，12/08 08:47 台北）
- 已套用：Google +0.90%→+0.93%、博通 -2.19%→-2.66%、高通 -3.73%→-3.27%
- 標準版預測(不含即時資料)：上漲 17% ／ 盤整 10% ／ 下跌 72%

## 參考價位(情境，以目前價位 3725.0 計)
- 上漲情境：3850.2（+3.36%）／盤整：3726.8（+0.05%）／下跌：3631.6（-2.51%）
- 機率加權預期價：**3681.3（-1.17%）**　※訓練期各類別平均報酬的統計值，非保證

## 模型實際看法(與下表顯示分數無關)
- 推高「上漲」最多：5日漲跌(+0.20)、WTI油價(+0.16)、布林位置(+0.15)、當日漲跌(+0.12)、美元指數(+0.11)
- 壓低「上漲」最多：費半(-0.63)、台積電(-0.54)、那斯達克(-0.34)、高通(-0.25)、布蘭特油價(-0.19)

## 32 項因子
| # | 類別 | 因子 | 最新值 | 規則分數(-10~+10) | 模型貢獻 | 來源 |
|---|---|---|---|---|---|---|
| 1 | 籌碼 | 外資近5日買賣超(聯發科) | -7 張 | +0 | +0.01 | FinMind/模型 |
| 2 | 籌碼 | 投信近5日買賣超(聯發科) | 643 張 | +0 | +0.04 | FinMind/模型 |
| 3 | 籌碼 | 自營商近5日買賣超(聯發科) | -311 張 | +0 | +0.00 | FinMind/模型 |
| 4 | 籌碼 | 三大法人合計(依張數加總) | 326 張 | +0 | — | FinMind/模型 |
| 5 | 籌碼 | 外資持股比例變化 | 51.47%（5日 -0.03 個百分點） | +0 | +0.01 | FinMind/模型 |
| 6 | 籌碼 | 融資融券餘額變化 | 融資 10,702 張（5日 +0.75%）／融券 35 張（5日 -16.67%） | +0 | -0.03 | FinMind/模型 |
| 7 | 籌碼 | 成交量/20日均量 | 0.70x | +0 | -0.17 | 模型 |
| 8 | 技術 | 相對5/20/60日均線 | 0/3 條之上 | -3 | +0.16 | 模型 |
| 9 | 技術 | RSI(14) | 46.2 | -1 | +0.01 | 模型 |
| 10 | 技術 | KD與MACD | K=45, MACD柱=+0.72% | -2 | -0.08 | 模型 |
| 11 | 技術 | 布林通道位置 | -0.31 | -2 | +0.15 | 模型 |
| 12 | 技術 | 20日支撐/壓力位置 | 39% (0=低點,100=高點) | +1 | +0.06 | 模型 |
| 13 | 國際 | 美股四大指數(前一美股日) | -0.67% / -1.02% / -1.49% / -3.96% | -5 | -0.31 | 模型 |
| 14 | 國際 | VIX恐慌指數 | 23.3 (+7.34%) | -4 | -0.21 | 模型 |
| 15 | 國際 | 那斯達克期貨(夜盤參考) | -1.20% | -4 | — | 僅參考 |
| 16 | 國際 | 美元指數/美債10年 | DXY -0.18% / 10Y -0.018 | +2 | +0.10 | 模型 |
| 17 | 國際 | 美元兌新台幣 | +0.37% | -6 | +0.01 | 模型 |
| 18 | 產業 | 費半與台積電 | SOX -3.96% / 台積電 -5.31% | -8 | -1.16 | 模型 |
| 19 | 產業 | 高通/博通/聯詠/瑞昱 | -3.73% / -2.19% / -2.34% / -0.57% | -4 | -0.14 | 模型 |
| 20 | 產業 | 手機/AI邊緣晶片需求 | 無資料 | — | — | 新聞關鍵字(粗略) |
| 21 | 產業 | 月營收與法說指引 | 熱度 3 則｜【1208台股盤前】輝達延後財報與費半重挫衝擊暴跌2077點失守3萬9！本周緊盯FOMC會議，投本比強勢股鎖定【浩鼎】、【大世科】、【旭隼】｜豐雲學堂2026 年 12 月 - 永豐金證券（12/08） ｜ 國內IC設計業持續朝向多元化領域進行布局與發展 - 思想坦克｜Voicettank（12/07） | -1 | — | 新聞關鍵字(粗略) |
| 22 | 產業 | Google(GOOGL)正規盤收盤漲跌 | +0.90% | +2 | -0.04 | 模型 |
| 23 | 產業 | Google(GOOGL)盤後最新價 | 收盤 287.76 → 最新 287.82（+0.02%，12/08 08:57 台北） | +0 | — | 即時(yfinance) |
| 24 | 產業 | Google TPU×聯發科新聞(中文) | 無資料 | — | — | 新聞關鍵字(粗略) |
| 25 | 產業 | Google TPU 國際新聞(英文) | 熱度 14 則｜MediaTek's Google TPU lifeline eludes Taiwan peers as 2027 PC, smartphone outlook slumps - digitimes（12/07） ｜ Google’s 9th-Gen TPU: CoWoS vs EMIB-T, 0 Confirmed - shattered.io（12/07） | +0 | — | 新聞關鍵字(粗略) |
| 26 | 產業 | Alphabet AI晶片/資本支出動態 | 熱度 13 則｜Key facts: Alphabet 2026 capex >$200B; Jefferies Buy; TPU sales grow - TradingView（12/02） ｜ Alphabet: TPUs Just Found Their Anchor Tenant (NASDAQ:GOOG) - Seeking Alpha（12/04） | +0 | — | 新聞關鍵字(粗略) |
| 27 | 總經 | 國際油價(WTI/布蘭特) | -2.35% / -2.26% | +3 | -0.03 | 模型 |
| 28 | 總經 | 烏俄戰爭進度 | 無資料 | — | — | 新聞關鍵字(粗略) |
| 29 | 總經 | 美伊(中東)局勢 | 無資料 | — | — | 新聞關鍵字(粗略) |
| 30 | 總經 | 美中科技管制與關稅 | 熱度 25 則｜美國晶片管制白忙一場？中企使用東南亞6成算力 背後有75億美元美資 - 經濟日報（12/08） ｜ 黃仁勳復職爭議持續發酵！輝達總法律顧問183頁證詞曝光 美副總統籲強化晶片出口管制 - 鉅亨網（12/08） | -2 | — | 新聞關鍵字(粗略) |
| 31 | 總經 | 聯準會利率預期 | 熱度 56 則｜聯準會本周升息是簡單題 難題是接下來怎麼辦？ - UDN（12/08） ｜ 痛批Fed利率太高！ 川普不忍了：美國需要「巨大降息」 - Yahoo股市（12/07） | -1 | — | 新聞關鍵字(粗略) |
| 32 | 總經 | 外資券商目標價/評等 | 熱度 10 則｜聯發科10月底預警成真！TPU出貨預估不變 營收財測為何縮水576億？ - 旺得富理財網（12/08） ｜ 股魚. . 台股單日狂瀉 2,077 點，失守四萬大關與年線，大家今天還好嗎？😱
.
這波急殺的導火線，正是輝達（NVIDIA）自 2006 年以來首度延後提交 10-Q 季報，加上董事會重查受管制產品出貨，引發外資目標價大風吹，最低甚至喊到 130 美元，拖累台積電與 AI 權值股全面重挫。
.
但先別急著被恐慌情緒逼出場！仔細看籌碼與資金流向，其實藏著三個關鍵訊號：
➡️ 外資根本沒落跑：三大法人合計僅賣超 207 億，外資更是只賣了 107 億，期貨空單還大減逾 6,600 口。
➡️ 股匯脫鉤：新台幣不貶反升，收在 32.955 元，顯示資金並未撤出台灣。
➡️ 量縮結構：大盤成交量急縮到 6,606 億，代表這波重挫主要是買盤縮手，加上禁空令下內資多殺多的籌碼踩踏。

記住這句話：「外資沒跑的量縮急殺，經常是籌碼洗盤！」
.
短線緊盯 12/9 輝達補件與 12/10 聽證會結果；中長線來看，GPU 管制變嚴反而會加速雲端大廠自研晶片，對聯發科、世芯、創意等 ASIC 族群反而是好機會。
.
今天看到 4 萬點失守，你是嚇到減碼，還是趁機尋找 ASIC 買點呢？留言跟我分享！
.
💥財經PODCAST影片測試，部分內容與影音採用AI協作模式進行💥 - Facebook（12/07） | +0 | — | 新聞關鍵字(粗略) |
| | **模型合計** | 其他特徵(近期漲跌、加權指數等) | | | +0.30 | |
| | | 基準傾向(截距：訓練期上漲日 vs 下跌日) | | | -0.04 | |
| | | **合計 ln(上漲/下跌)** | | | **-1.37** | |

> 註：「新聞關鍵字」僅對標題做正負詞計數，非真正語意判斷，無歷史資料可回測，未納入模型；融資增加視為偏空僅為顯示用的經驗規則。分數為顯示用的規則化評價，模型權重由歷史資料估計。
> 時間說明：每日台北約 06:00 執行：美股為前一美股日完整收盤；美股盤後交易要到台北約 09:00 才結束，Google 盤後價為執行當下的最新價(yfinance 盤後資料可能延遲或缺漏)。
> 本報告僅供參考，不構成投資建議。