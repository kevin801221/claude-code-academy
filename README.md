# Kevin 的 Claude Code 互動學院

用動畫、模擬器和逐步練習學 Claude Code 的繁體中文（台灣）學習網站。內容整理自 [claude-code-zh-tw](https://github.com/kevin801221/claude-code-zh-tw)、Claude Code 官方文件與 [Claude Code Masterclass](https://newsletter.claudecodemasterclass.com/)。

**線上版：** https://kevin801221.github.io/claude-code-academy/

## 內容

| 頁面 | 說明 |
|------|------|
| [`index.html`](index.html) | 學院首頁：八站學習路線（完成會打勾、標出下一站）、全站學習進度、今日心法、學習資源、模組導覽、名詞速查、關於與更新紀錄 |
| [`review.html`](review.html) | 程式碼審查實戰。模擬重複報名、比較三種 REVIEW.md 規則、用 intent.md 訪談需求，並測試同步 Hook 的失敗處理。 |
| [`labs.html`](labs.html) | 學生實作：五個課堂問題、兩個延伸實作、Graphify／WorkshopFlow／AgenticRAG 三個專題；有來源、資料夾、操作步驟、可複製 prompt 與完成條件，並區分學生 ZIP 和完整 repo |
| [`start.html`](start.html) | 新手教學：Day 0 在 macOS／Windows／Linux 安裝與登入（依官方文件），Day 1 三堂課學會 prompting、代理與 Skills；每一步都有終端機模擬，完成會記錄進度 |
| [`memory.html`](memory.html) | 模組 01：CLAUDE.md 的載入機制，含 monorepo 模擬器、分類遊戲、測驗與官方文件補充 |
| [`agent-teams.html`](agent-teams.html) | 模組 02：Agent Teams 實作，含子代理對照、Command → Agent → Skill 管線模擬、團隊協作動畫與官方文件補充 |
| [`goal.html`](goal.html) | 模組 03：`/goal` 實作，含迴圈動畫、目標模擬器、`/goal`／`/loop`／auto 模式比較、社群 prompt 技巧 |
| [`demos.html`](demos.html) | 功能演示館：權限模式、Checkpoints、脈絡管理、Session 管理、Skills、Hooks、Subagents、MCP、Plugins、Worktrees、Headless、`/goal`、`/loop` 共 13 個功能的逐步動畫，看完會記錄進度 |
| [`tips.html`](tips.html) | 心法集：24 份來源、211 條實戰心法、846 個步驟，每一步都有終端機／編輯器模擬畫面；有「新手先看這 10 條」、搜尋、主題篩選、收藏與學習進度 |
| [`workflows.html`](workflows.html) | 方法論館：Matt Pocock skills、Superpowers、Compound Engineering、GSD、Spec Kit、BMAD 六套工作流的流程鏈動畫、各階段終端機模擬、跨方法比較，以及三題選出適合你的方法 |
| [`reference.html`](reference.html) | 參考手冊：97 個斜線指令、70 個啟動旗標／子命令／環境變數、56 個 frontmatter 欄位、內建 Skills 與代理類型；可搜尋、篩選、一鍵複製，每筆都能用網址直接分享 |
| [`exam.html`](exam.html) | 結業測驗：從 60 題題庫隨機抽 20 題，作答後馬上看解析；答對 80% 以上可以產生並下載寫上名字的結業證書 |
| [`404.html`](404.html) | 找不到頁面時的導引頁（GitHub Pages 用） |

其他檔案：`search-index.js`（全站搜尋索引與今日心法）、`og.png`（分享預覽圖）、`sitemap.xml`。

## 使用方式

- **線上看：** 打開上面的 GitHub Pages 網址。
- **離線看：** 下載整個 repo，直接用瀏覽器開啟 `index.html`。
- **真的跑範例：** 從 [學生實作與下載](https://kevin801221.github.io/claude-code-academy/labs.html) 取得教材。學生 ZIP 含五個問題與兩個延伸實作；三個完整專題使用 [claude-course-code](https://github.com/kevin801221/claude-course-code) 的 `Projects/`。網頁只顯示指引，指令需在本機執行。
- **找東西：** 任何頁面按 ⌘K（Windows 按 Ctrl+K）或右上角的放大鏡，就能搜尋全站的心法、功能、方法論、指令與名詞。
- **鍵盤：** 新手教學與心法可以用 ← → 切換步驟；每頁開頭都有「跳到主要內容」連結。

每個頁面都是單一 HTML 檔，CSS 與 JavaScript 都寫在檔案裡，不需要建置步驟，也不載入任何第三方資源；只有全站搜尋索引放在共用的 `search-index.js`。學習進度、收藏、測驗成績與深淺色設定只存在你自己瀏覽器的 localStorage。

## 2026-12-21 從故障紀錄走到驗收

- [審查實驗](review.html#evidence) 加入三筆 PR 的差異、規則比較、兩輪基準和保留案例，說明如何核對漏報與誤報。所有分數為自編示例。
- [需求訪談](review.html#intent-interview) 從四輪對話產出確認版需求，逐列核對重送、取消、主動重報與跨場次的預期結果。
- [Hook 實作](review.html#hook-lab) 用獨立資料夾和 Node.js 測試三種結束碼，附逐步排查和清理方法。
- 修正手冊的內建 Skill 指令複製、審查旗標，以及排程演示和測驗的版本說明。

## 2026-12-20 程式碼審查實戰

選讀 Joe 的三篇 Claude Code Masterclass，用同一個報名案例練習三件事。

- [比較審查規則](https://kevin801221.github.io/claude-code-academy/review.html#eval)　根據 [Eval Builder 專文](https://newsletter.claudecodemasterclass.com/p/claude-code-eval-builder-deep-dive)與[官方指南](https://code.claude.com/docs/en/eval-builder)，看召回率和雜訊怎麼變。網站使用虛構資料，不會呼叫 Claude。在自己的專案實跑會計入用量。
- [訪談需求](https://kevin801221.github.io/claude-code-academy/review.html#intent)　參考 [intent.md 專文](https://newsletter.claudecodemasterclass.com/p/claude-code-intentmd-masterclass)，用可複製的訪談提示詞，找出必須先由人決定的問題。
- [測試 Hook](https://kevin801221.github.io/claude-code-academy/review.html#hooks)　延伸自[第 7 期週報](https://newsletter.claudecodemasterclass.com/p/last-week-in-claude-code-7-haiku)，比較腳本故障、明確拒絕與正常結束。演示館另有 Bash 與 jq 範例。

三道新題都附複習連結。保留原本的八站路線、學習進度與每次 20 題的結業測驗。

## 2026-12-09 課程同步

新增學生範例入口與可複製任務，並保留原本的動畫、測驗和學習進度。每個案例連到公開教材的操作手冊；完整 autosearch-PRD repo 維持私有，網站只連結已公開的離線教案。這次更新不代表所有既有指令、版本資訊都已重新校對。

驗證網站結構與 JavaScript 語法：`python3 scripts/check_site.py`（需要 Node.js）。GitHub Pages 仍沿用原本的 main 分支部署。

## 說明

- 動畫、模擬器的終端機輸出與範例資料為示意；原有指令、檔案路徑與設定依 2026 年 11 月的 Claude Code 官方文件整理。審查實戰與 Hooks 演示於 2026 年 12 月另行核對。Claude Code 更新頻繁，細節請以[官方文件](https://code.claude.com/docs)為準。
- 心法集的步驟由原文整理改寫，每條都附原文出處；少數收尾步驟是依原文意思補上的實作建議。原文提到的指令若在新版改名（例如 `/vim` 改到 `/config`、`/extra-usage` 改名 `/usage-credits`），步驟裡會註明。
- 參考手冊每一區都標出資料日期：個別項目另註更新日期，其餘斜線指令與 frontmatter 為 2026-11（Claude Code v2.1.318），啟動旗標整理自 2026-03 的文件。
- Memory 與 Agent Teams 模組另外附上「官方文件補充」，標出社群文章與最新官方文件不同的地方。

## 資料來源與授權

- [kevin801221/claude-code-zh-tw](https://github.com/kevin801221/claude-code-zh-tw)：繁體中文版（MIT）
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)：英文原作（MIT）
- [Claude Code 官方文件](https://code.claude.com/docs)
- 方法論館的各方法原始 repo：[mattpocock/skills](https://github.com/mattpocock/skills)、[obra/superpowers](https://github.com/obra/superpowers)、[EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin)、[open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)、[github/spec-kit](https://github.com/github/spec-kit)、[bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)

本 repo 以 MIT 授權釋出，並保留上游作品的著作權與授權聲明，詳見 [`LICENSE`](LICENSE)。
