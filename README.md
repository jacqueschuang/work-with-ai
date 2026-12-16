# AI 賦能的設計工作流：以 Claude Code 為例

設計部內部分享簡報（約 28 分鐘，27 頁）。

> ⚠️ 內含 Jeep Off-road 專案的內部畫面與工作對話，請勿公開這個 repo，也不要開 GitHub Pages。

## 怎麼看

直接用瀏覽器打開 `index.html`（字型需要網路）。

| 按鍵 | 功能 |
|---|---|
| → / 空白鍵 | 下一步 |
| ← | 上一步 |
| N | 講者備註與計時 |
| O | 全部頁面總覽 |
| F | 全螢幕 |
| R | 重設計時 |
| Home | 重播開場 |
| ? | 操作說明 |

講稿全文在 `講稿.md`。

## 怎麼改文字

`index.html` 和 `講稿.md` 是產生出來的檔案，不要直接改。

1. 修改 `source/build.py` 裡的文字（每頁內容與講稿都在這裡）
2. 重新產生：

   ```bash
   python3 source/build.py
   ```

   看到 `27 slides …` 就代表成功。

| 檔案 | 內容 |
|---|---|
| `source/build.py` | 每頁文字、講稿、每頁的鏡頭位置 |
| `source/deck.css` | 版面樣式 |
| `source/deck.js` | 翻頁與按鍵邏輯 |
| `world.js` | 3D 道路與場景（直接修改） |
| `three.min.js` | three.js r160 |
| `img/` | 由 Figma 匯出的 mockup |
