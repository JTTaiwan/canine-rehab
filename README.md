# 犬類整復知識資料庫（canine-rehab-kb）

quick access of dog walking status：狗狗走路狀況的學習與趨勢追蹤專案。本 README 先說明知識資料庫。

結構化的犬類肌肉骨骼知識，供「犬類解剖網頁」和「步態健康分析」共用。
**本資料庫只用於學習、照護與趨勢追蹤，不做診斷。**

## 資料夾

```
schema/   JSON Schema（2020-12），每類資料一個檔，共用欄位在 common.schema.json
data/     資料本體，每類一個 JSON 陣列
scripts/  validate.py：檢查格式與交叉引用
docs/     外包提示詞、設計說明
```

檢查資料：`pip install jsonschema` 後執行 `python scripts/validate.py`。

## 七類資料與關聯

```mermaid
erDiagram
  SOURCE ||--o{ ANY_RECORD : "citations[].source"
  BONE ||--o{ MUSCLE : "origin / insertion（可指到 landmark）"
  BONE }o--o{ JOINT : "articulating_bones"
  MUSCLE }o--o{ JOINT : "actions[].joint + movement"
  BONE ||--o{ PALPATION : "target（+ landmark）"
  CONDITION }o--o{ BONE : "affected_structures"
  CONDITION }o--o{ MUSCLE : "affected_structures"
  CONDITION }o--o{ GAIT_METRIC : "related_gait_metrics"
  GAIT_METRIC }o--o{ JOINT : "related_structures / derived_from_joint"
```

| 類別 | 檔案 | 用途 |
|---|---|---|
| 骨骼 bone | bones.json | 骨與骨上標記（landmarks），肌肉起止點會指到這裡 |
| 肌肉 muscle | muscles.json | 起點、止點、作用、神經支配 |
| 關節 joint | joints.json | 組成骨、類型、韌帶、活動角度、步態角度怎麼算 |
| 常見問題 condition | conditions.json | 飼主可能觀察到的現象、何時就醫、照護主題 |
| 觸診點 palpation | palpation_points.json | 解剖網頁的「摸摸看」互動，對應姿態關鍵點 |
| 步態指標 gait_metric | gait_metrics.json | 指標定義、算法、拍攝規格、驗證進度、風險編號 |
| 文獻 source | sources.json | 所有出處集中管理 |

## 設計原則

1. **關聯只存一個方向**。例如肌肉寫「我作用在哪個關節」，關節不另存肌肉清單，由程式反查，避免兩邊不一致。
2. **id 永不改名**，格式 `類別.英文蛇形`（例如 `muscle.gluteus_medius`）。左右側只存一筆（`laterality: bilateral`），左右由圖層和步態端處理。
3. **每筆都要有出處和審核狀態**。`review.status` 依序是 `needs_source → draft_ai → draft_human → literature_checked → expert_reviewed`。除了 `needs_source`，citations 至少要一筆；`needs_source` 的資料前端不顯示。`citations[].supports` 寫明這則出處支撐哪些欄位，方便逐欄審稿。
4. **AI 給的書目一律 `verified: false`**，要本人查到原文才改成 true。AI 很常編出看似真實的書目。
5. **活動角度一定附族群與量法**。目前沒有柴犬專屬數據，借用的數值標 `applies_to_shiba: extrapolated`，前端要顯示「參考其他品種」。
6. **影片角度 ≠ 量角器角度**。`joint.gait` 定義的是 2D 影片角度，只能跟狗狗自己比趨勢，不能拿去對照文獻數值。
7. **用字避開診斷**。常見問題只放「可能觀察到」和「何時就醫」，沒有自我評估或判斷欄位；分級系統只是幫飼主看懂獸醫報告。步態指標不設正常／異常閾值。
8. **圖片授權寫在 `display.image_license`**，教科書圖不可用。`svg_ids` 對應自繪 SVG 的元素 id。
9. **步態指標連到風險分析**：`risk_ids` 對應 ISO 14971 風險表編號，`validation_status` 對應驗證計畫進度。

## 範例資料（柴犬後肢）

核心 5 筆：股骨、臀中肌、髖關節、膝蓋骨內側脫位、大轉子觸診點，另有髖骨、髕骨兩筆支援用骨骼和一個步態指標（狀態 `needs_source`，示範沒有出處時的寫法）。全部是 Claude 依記憶起草的 `draft_ai`，**數值和頁碼都必須對照原文**。

## 姿態關鍵點

`keypoint.name` 目前填的是 DeepLabCut SuperAnimal-Quadruped 的推測名稱，`verified: false`。第 4 週技術驗證時，用實際模型輸出核對後改成 true。

## 雛形

- `prototypes/anatomy-prototype.html`：2D 解剖圖互動雛形（主線）
- `prototypes/anatomy-3d-prototype.html`：右後肢 3D 技術雛形（Three.js，示意幾何，可載入 GLB）。模型來源與授權見 `docs/anatomy/3d-model-sources.md`
