# 3D 模型授權紀錄

所有檔案都已對位到 3D 雛形的座標（單位約公分；x 朝頭、y 朝上、z 朝右後肢外側），載入時原位放入。

| 檔案 | 來源模型 | 作者 | 授權 | 下載日期 | 修改 |
|---|---|---|---|---|---|
| hindlimb_skeleton_lowpoly.glb | [Low-Poly Dog Skeleton](https://sketchfab.com/3d-models/low-poly-dog-skeleton-84020a503651456e93efecdded3183e8) | Henrique Grecov | CC BY 4.0 | 2026-12-10 | 依位置切出右後肢（髖骨、股骨、脛骨、跗骨、蹠骨與趾骨），左右翻轉成外側朝 +Z，物件依資料庫 id 命名，縮放對位（股骨頭對到髖關節、腳底對到地面） |
| femur_portland.glb | [Dog Femur: EOA:2022.90.3](https://sketchfab.com/3d-models/dog-femur-eoa2022903-4db01a28450a4a9993c750cdb9568a91) | Portland Museum | CC BY 4.0 | 2026-12-10 | 原件判讀為**左**股骨（股骨頭在近端、內側）：上下翻正並鏡像成右股骨，股骨頭中心對到髖關節、髁部對到膝關節，去掉貼圖，物件命名 bone_femur |
| os_coxae_risd.glb | [Domestic Dog Pelvis](https://sketchfab.com/3d-models/domestic-dog-pelvis-c21f6a1b65c54321a02cba08294f8341) | RISD Nature Lab | CC BY 4.0 | 2026-12-10 | 合併頂點後減面 50 萬 → 3 萬面，去掉貼圖；原檔頭尾方向在 Y 軸、背側在 Z 軸，已轉成站姿，右側髖臼中心對到髖關節，髂嵴到坐骨結節的連線對到示意圖角度，物件命名 bone_os_coxae |

原始下載檔（含 Sketchfab 附的 license.txt）放在使用者 Mac 的 `canine-rehab-kb/assets/3d/source/`，檔案太大不進 repo。

CC BY 要求：在使用處標示作者、模型名稱、連結、授權，並註明經過修改。3D 雛形載入模型時會在頁面顯示這行標示。
