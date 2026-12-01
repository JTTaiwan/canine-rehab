# 外包提示詞（Gemini `agy` / ChatGPT Codex CLI）

在 repo 根目錄開啟 CLI 後直接貼上。完成後執行 `python scripts/validate.py`，通過後再交給 Claude 審稿。

---

## 提示詞 1：後肢肌肉表初稿（建議交給 Gemini）

```
請閱讀 schema/common.schema.json、schema/muscle.schema.json、data/muscles.json、data/bones.json、data/sources.json 和 README.md。

任務：在 data/muscles.json 新增犬後肢主要肌肉的初稿，照臀中肌那筆的格式。清單：
臀淺肌、臀深肌、股二頭肌、半腱肌、半膜肌、股四頭肌（以及股直肌、股內側肌、股外側肌、股中間肌四頭，用 parent 指回股四頭肌）、縫匠肌、股薄肌、恥骨肌、內收肌、髂腰肌、腓腸肌、脛前肌、淺趾屈肌。

規則：
1. 欄位必須符合 schema，不可新增 schema 沒有的欄位。
2. 起止點如果用到 bones.json 裡沒有的骨骼或 landmark，請一併在 bones.json 新增該骨骼（例如脛骨、腓骨、跟骨、薦骨），格式照股骨。
3. 作用若涉及膝關節或跗關節，joint 填 joint.stifle 或 joint.tarsocrural，並在 joints.json 新增這兩個關節的基本資料（range_of_motion 先留空陣列）。
4. 出處以 src.miller_2013 為主，locator 寫章節名稱，頁碼不確定就寫「頁碼待補」，不要猜頁碼。
5. review 一律填 {"status": "draft_ai", "drafted_by": "gemini", "last_updated": "今天日期"}。不確定的內容寫在 review.notes。
6. owner_summary 用繁體中文、飼主看得懂的白話，2 到 3 句，不寫治療或診斷建議。
7. 拉丁名使用 Nomina Anatomica Veterinaria 的寫法。
8. 不要修改既有的資料和 schema。
完成後執行 python scripts/validate.py，修到全部通過為止，最後列出你不確定的項目。
```

---

## 提示詞 2：其餘三種常見問題初稿（建議交給 ChatGPT）

```
請閱讀 schema/common.schema.json、schema/condition.schema.json、data/conditions.json、data/sources.json 和 README.md。

任務：照「膝蓋骨內側脫位」那筆的格式，在 data/conditions.json 新增三筆：
- condition.hip_dysplasia（髖關節發育不良）
- condition.cranial_cruciate_ligament_rupture（前十字韌帶斷裂）
- condition.intervertebral_disc_disease（椎間盤疾病，disclaimer_key 用 urgent_neuro）

規則：
1. 這是給飼主的學習內容，不做診斷。不可寫「如何判斷狗狗有沒有這個病」、不可寫自我檢查方法、不可寫藥物或劑量。
2. owner_observations 用「可能看到」的語氣；see_vet_when 寫需要盡快就醫的情況（椎間盤疾病要包含後肢無力或癱瘓、大小便失禁要立刻就醫）。
3. 每項要有可查證的出處，在 data/sources.json 新增（期刊論文優先，例如 OFA、BVA/KC 篩檢計畫、回顧論文），verified 一律填 false，並附 DOI 或網址。找不到可靠出處的欄位，請在 review.notes 註明，不要編造書目。
4. breed_predisposition 若有柴犬的資料請列出；沒有就不要寫柴犬。
5. grading_systems 可放 OFA 髖關節分級或 FCI 分級、椎間盤疾病神經學分級，只用來幫飼主看懂報告。
6. affected_structures 引用的骨骼、肌肉若不存在，請在對應檔案新增最小資料（含出處和 review）。
7. review 填 {"status": "draft_ai", "drafted_by": "chatgpt", "last_updated": "今天日期"}。
完成後執行 python scripts/validate.py，修到全部通過，最後列出新增的出處清單，方便我去核對原文。
```

---

## 提示詞 3：活動角度文獻整理（Gemini 或 ChatGPT 都可）

```
請幫我整理犬隻關節活動角度（goniometry）的文獻，輸出成一張 Markdown 表格存到 docs/rom-literature.md。

需要的關節：髖、膝、跗、肩、肘、腕。
每列欄位：關節、動作（屈曲／伸展）、平均值、標準差、品種、隻數、清醒或鎮靜、量法、完整書目、DOI。
優先找：Jaegger 2002（拉布拉多）、Thomas 2006（量角器比較）、以及任何小型犬或日本犬種（柴犬）的研究。
規則：只列你能提供 DOI 或可查網址的研究；數值不確定就留空並註明，不要推測。表格最後另列「找不到柴犬資料」或找到的柴犬相關研究。
```

---

## 提示詞 4：犬隻步態分析文獻摘要（建議交給 Gemini）

```
請閱讀 docs/gait/03-metrics.md 和 docs/gait/05-verification-plan.md，了解我要算的步態指標。

任務：整理犬隻步態運動學文獻，輸出成 docs/gait/literature-gait.md。分四個主題，每個主題一張 Markdown 表格：
A. 犬隻頭部與骨盆上下擺動不對稱（head nod / pelvic vertical asymmetry, MinDiff, MaxDiff），含用慣性感測器（IMU）或光學動作擷取的研究。
B. 犬隻支撐時間、步幅、步頻的對稱指數（symmetry index），以及速度標準化方法（例如 Froude 數、體長標準化）。
C. 無標記姿態估計（markerless pose estimation，例如 DeepLabCut、SuperAnimal）用在犬隻或四足動物步態的研究，特別是準確度驗證方法。
D. 步態指標的重測信度（ICC、SEM、MDC）研究。

每列欄位：第一作者、年份、標題、期刊、DOI、犬種與隻數、拍攝或量測方式、主要指標、和本專案相關的重點（2 句以內，用繁體中文改寫，不要抄原文）。

規則：
1. 只列你能提供 DOI 或可查網址的論文；不確定是否存在的論文不要列。每列最後加一欄「已確認」填 否，我會自己核對。
2. 每個主題最後寫 3 到 5 點「對本專案設計的建議」，例如 MDC 的參考數量級、小跑速度範圍。
3. 有柴犬或日本犬種資料要特別標出；沒有就寫「未找到柴犬資料」。
4. 不要修改 docs/gait/ 底下其他檔案。
```

---

## 提示詞 5：飼主版拍攝教學圖文卡初稿（建議交給 ChatGPT）

```
請閱讀 docs/gait/02-capture-protocol.md 的 A 部分。

任務：把它改寫成 8 到 10 張手機畫面大小的圖文卡文字稿，存成 docs/gait/capture-cards.md。每張卡包含：標題（10 字內）、正文（3 句內，國小高年級看得懂）、建議插圖描述（我之後自己畫，描述要具體，例如「手機橫放在三腳架上，鏡頭對著地上的膠帶線，距離標示 3 公尺」）。

規則：
1. 第一張一定是「先別拍，直接聯絡獸醫」的警訊清單，內容不可刪減。
2. 不可出現「正常、異常、診斷、治療、跛行程度」等字眼，也不可暗示 App 能判斷疾病。
3. 數值（3 公尺、5 公尺、60 fps、10 趟以內等）照原文，不可修改。
4. 另附一份英文版在同一檔案後半部。
```

---

## 提示詞 6：台灣相關法規條文整理（Gemini 或 ChatGPT，需本人核對）

```
請整理和「寵物步態紀錄 App」有關的台灣法規重點，存成 docs/gait/regulations-tw.md：
1. 獸醫師法中「診療業務」的定義與相關條文，以及非獸醫師執行診療的罰則。
2. 動物用醫療器材或動物用藥品相關規範中，軟體是否可能被涵蓋（若查無明確規範，請直接寫查無）。
3. 個人資料保護法中，影片含人臉與住家影像時的蒐集、利用、告知義務。
每點附上條號與全國法規資料庫網址。不確定的地方寫「需查證」，不要推測條文內容。最後列出 App 用語上應避免的說法。
```
