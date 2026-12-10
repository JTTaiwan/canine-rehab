# 犬後肢 3D 模型：候選來源與授權

查詢日期：2026-12-04（Sketchfab 公開 API，條件：可下載）。授權以模型頁面當下標示為準，**下載前請再到頁面確認一次**，並把截圖或頁面網址留存。

> 2D 版仍是解剖 App 的主線。3D 先做技術雛形：`prototypes/anatomy-3d-prototype.html`（程式畫的示意幾何，可載入 GLB）。

## 判斷規則

| 授權 | 作品集 | 未來商用 | 備註 |
|---|---|---|---|
| CC0 | 可 | 可 | 不必標示，但仍建議寫出處 |
| CC BY 4.0 | 可 | 可 | 要標示作者、模型名稱、連結、授權，並註明「經修改」 |
| CC BY-SA 4.0 | 可 | 有條件 | 改過的**模型檔**也必須用 CC BY-SA 釋出；App 程式碼不受影響 |
| CC BY-NC | 可 | 不可 | 只能非商用 |
| CC BY-ND / NC-ND | 不建議 | 不可 | 不能修改，拆物件、減面都算修改 |

## 候選清單（依推薦順序）

| # | 模型 | 作者 | 授權 | 面數 | 用途建議 |
|---|---|---|---|---|---|
| 1 | [Low-Poly Dog Skeleton](https://sketchfab.com/3d-models/low-poly-dog-skeleton-84020a503651456e93efecdded3183e8) | Henrique Grecov | CC BY 4.0 | 5,890 | **首選雛形底稿**。整副骨架、面數低，網頁跑得動。作者自述是「自己的風格」，形狀簡化，不是解剖精確 |
| 2 | [Dog Femur: EOA:2022.90.3](https://sketchfab.com/3d-models/dog-femur-eoa2022903-4db01a28450a4a9993c750cdb9568a91) | Portland Museum | CC BY 4.0 | 23,458 | 真實股骨掃描（沉船出土，長 135 mm，接近柴犬大小）。可替換 1 號的股骨 |
| 3 | [Domestic Dog Pelvis](https://sketchfab.com/3d-models/domestic-dog-pelvis-c21f6a1b65c54321a02cba08294f8341) | RISD Nature Lab | CC BY 4.0 | 500,000 | 真實骨盆掃描（Artec Spider）。要先在 Blender 減面到約 2–3 萬面 |
| 4 | [3D Dog Bone Project: Femur](https://sketchfab.com/3d-models/3d-dog-bone-project-femur-863aec077bf5434a8ada996c10532009)、[Hip bone](https://sketchfab.com/3d-models/3d-dog-bone-project-hip-bone-360815910f8743deb4d63ea0b41f4089) | nzfauna（紐西蘭 Massey 大學） | CC BY-SA 4.0 | 120–140 萬 | 教學用高精度掃描，品質最好；ShareAlike 限制見上表 |
| 5 | [Right Femur Mammals](https://sketchfab.com/3d-models/right-femur-mammals-3c5702228b2f4e30a9b648c7f2814e81) | Terrie Simmons-Ehrhardt | CC BY 4.0 | 114 萬 | 多種動物股骨比較場景，含犬股骨；原始掃描來自 OsteoID，需另查上游授權 |

### 排除（不符合「未來可能商用」）

| 模型 | 授權 | 原因 |
|---|---|---|
| nzfauna Tibia、Fibula、Radius、Atlas | CC BY-NC | 非商用 |
| vetanatMunich femur (os femoris) dog | CC BY-NC-ND | 不能修改 |
| virtualcurationlab Dog Femur / Humerus / Canine rib | CC BY-NC-ND | 不能修改 |

### 缺口

- **CC BY 的脛骨、跗骨、蹠骨**還沒找到可用的單骨掃描，暫時用 1 號整副骨架補。
- **肌肉**：沒有找到開放授權、可下載的犬肌肉模型。肌肉先維持示意幾何，之後在 Blender 照骨頭自己做簡化版。
- MorphoSource、Dryad、Zenodo 這次雲端連不到，沒有搜尋；之後可再查（Dryad 預設 CC0）。

## 下載步驟（需要使用者本人）

1. 註冊免費 Sketchfab 帳號並登入（Claude 不會代為建立帳號或輸入密碼）。
2. 打開模型頁 → Download 3D Model → 選 **glTF**（自動轉檔版本）。
3. 檔案放到 `assets/3d/source/<模型簡稱>/`（只放本機，不進 repo），**連同授權截圖**，原始檔不要改。
4. 在 `prototypes/3d/LICENSES.md` 補一行：模型名稱、作者、網址、授權、下載日期、做了哪些修改。

## Blender 整理規則（給載入雛形用）

- 每塊骨頭、肌肉是獨立物件，名稱 = 資料庫 id 把**第一個點**換成底線：
  - `bone.femur` → `bone_femur`
  - `muscle.gluteus_medius` → `muscle_gluteus_medius`
  - 同一個結構拆成多塊可加尾碼：`bone_metatarsus_1`、`bone_metatarsus_2`
  - 原因：glTF 載入時會把物件名稱裡的點刪掉，所以不能直接用 `bone.femur`。
- 座標：頭朝 +X、上為 +Y、右後肢外側朝 +Z（Blender 匯出 glTF 時勾「+Y Up」）。
- 面數：整條後肢合計 10 萬面以內，手機才跑得順。用 Decimate 修改器減面。
- 匯出：File → Export → glTF 2.0，格式選 **glTF Binary (.glb)**，勾 Apply Modifiers。
- 拖進雛形的 3D 畫面，下方會列出「已對接」和「未對接」的物件名稱，照著改名即可。

## 圖片與模型標示（image_license）

- 開放授權模型：`cc_by:<作者>`、`cc_by_sa:<作者>`。
- 自己在 Blender 做的：`self_made`。
- AI 生成 3D（Meshy、Tripo 等）：`ai_generated:<工具>`，只能當外型底稿，不可當解剖依據。

## 進度（2026-12-10）

- 三個模型都已下載，處理後的檔案在 `prototypes/3d/`，授權紀錄見 `prototypes/3d/LICENSES.md`。
- 第一版直接自動縮放置中，結果方向錯：股骨上下顛倒、骨盆在外側視角看到的是背面。已改成依解剖標記對位：
  - 股骨：用球面擬合找出股骨頭（近端、內側）與髁部（遠端），判斷原件是左股骨，翻正並鏡像成右側。
  - 骨盆：原檔頭尾在 Y 軸、背側在 Z 軸；用髂嵴、坐骨結節、髖臼（球面擬合）三個標記轉成站姿並對到髖關節。
- 真實骨盆＋真實股骨可同時載入，在髖關節接起來；脛骨以下暫用示意幾何。
- 低多邊形骨架是整條後肢，和真實骨頭二選一；沒有髕骨，股骨頭與髖臼也沒做出來。
- 下一步缺口：CC BY 的脛骨、跗骨掃描；肌肉模型。
