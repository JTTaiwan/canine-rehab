# Perplexity 補充搜尋提示詞（可直接貼上）

目前 Claude 的 Perplexity 連接器只能讀 Perplexity Computer 的串和檔案，不能直接搜尋。下面三段可以貼到 Perplexity，回來的結果再交給 Claude 合併進 background_sources.json。

## 1. 開放授權的犬解剖與肌肉圖
```
請幫我找「犬隻（最好是柴犬或中型犬）」的骨骼圖、肌肉圖、韌帶圖，只要開放授權的（CC0、CC BY、CC BY-SA、公有領域）。優先找 Wikimedia Commons、Openverse、BioRender 免費範本、開放教科書（Pressbooks、OER Commons）。
每筆請用表格列出：名稱、直接連結、作者、授權條款（照檔案頁原文）、圖的內容（哪個部位、哪個視角）、格式（SVG/PNG）。不要列出版權所有或授權不明的圖。至少 30 筆。
```

## 2. 柴犬行走影片與犬展影片
```
請幫我找柴犬（Shiba Inu）的行走影片，包括：
(a) 犬展評審影片：Westminster Kennel Club、AKC National Championship、National Dog Show、Crufts、日本犬保存会（日保）本部展、JKC 展覽會中柴犬來回走和繞場的片段；
(b) 一般飼主拍的柴犬側面行走影片，最好是固定鏡頭、平地、側面全身入鏡。
每筆列出：影片標題、連結（YouTube 或官方網站）、頻道或主辦單位、年份、長度、視角（側面／正面／背面）、步態（walk／trot）、影片授權（標準 YouTube 授權或 Creative Commons）。YouTube 上標示 Creative Commons 授權的請特別標出。至少 30 筆。
```

## 3. 犬步態分析文獻
```
請幫我找犬隻步態分析的研究文獻，重點：(1) 用手機或一般攝影機、無標記姿態估計（DeepLabCut、SuperAnimal、MMPose 等）分析犬步態或跛行；(2) 中小型犬的時空參數正常值（步幅、站立期、對稱性指數）；(3) 頭部與骨盆上下擺動對稱性；(4) 有沒有柴犬或日本犬種的步態、膝蓋骨脫位、髖關節研究。
每筆列出：標題、作者、年份、期刊、DOI 或連結、是否開放取用與授權（例如 CC BY 4.0）、一句話重點、樣本數與犬種。優先 2015 年後、開放取用的論文。至少 30 筆。
```
