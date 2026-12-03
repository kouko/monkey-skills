# skill-creator-advance：正向目標寫法與完成條件 — 我試了什麼、結果如何

Tried on 2026-12-03, in a clean copy of the project at f620c83438b286fc206f3d61c9c4154201befb15. How I tried
each line and what came back: `docs/loom/2026-12-02-skill-writing-phrasing-completion/evidence/acceptance-test-evidence.md`.

## 你要的東西，逐條

| # | 你要的 | 判定 | 結果 | 重跑 |
|---|---|---|---|---|
| 1 | The skill-creator-advance writing guide contains a section telling authors to state the wanted behaviour, keeping "never" lists only for traps the model would not otherwise know and pairing each with what to do instead. | works | 寫作指南新增一節，要求寫出想要的行為；「NEVER」清單只留給模型不會自己知道的陷阱，且每條要說原因與改做什麼。 | carried over — 修正後 skill 文字逐位元未變 |
| 2 | The writing guide contains a section on completion criteria that names both failure modes: a vague criterion makes the model stop too early; an over-demanding one makes it do unneeded work. | works | 新增「完成條件」一節，兩種失敗（太模糊會提早收工、太嚴苛會做多餘的事）都有點名並附例子。 | carried over — 修正後 skill 文字逐位元未變 |
| 3 | The writing guide points to skill-refactor's leading-word substitution (including its weakest-model-tier guard) and to description-design.md for description rules, without restating either. | works | 兩處都只是一行指向，指過去的內容確實存在（含「要在最弱模型上驗證」的規定），沒有重抄。 | carried over — 修正後 skill 文字逐位元未變 |
| 4 | The Plan Structure step states that content belongs in a reference file when only some execution paths need it. | works | 規劃檔案結構那一步已寫明：只有部分流程用得到的內容放參考檔，每次都要的留在主檔。 | carried over — 修正後 skill 文字逐位元未變 |
| 5 | skill-judge's anti-pattern dimension states how its NEVER-list scoring relates to the positive-target rule, and a skill-consistency-check run over the creator writing guide plus skill-judge reports no contradiction on negative phrasing. | works | 評分工具已補上一句說明兩者關係。矛盾檢查已照工具規定、用兩個獨立 agent 正式跑過（檢查的三份檔案與目前版本逐位元相同）：沒有找到任何矛盾。這個工具只供參考、不當放行關卡，而且這次執行它的模型沒有記下是哪一個，準確度未經驗證；它也抓不到「只在特定情況才衝突」的那種矛盾。結果與我先前人工通讀一致，下方「不確定」的兩處小落差仍在，它們是評分細節不一致，不是矛盾。 | carried over — 先前重測由 partly 改為 works；這次修正沒動被檢查的三份檔案 |
| 6 | description-design.md is unchanged, the existing skill-dev-toolkit test suite passes, and the plugin version is bumped. | works | 描述規則檔與改動前逐位元相同；這個 plugin 自己的 228 個測試全過（有一組 3 個測試這次搬到 repo 共用的測試區，在那裡也全過）；兩份 manifest 都升到 0.5.3。整個 repo 的完整測試由自動測試套件負責，它在變更被接受前執行，失敗就擋下。 | 重測（修正搬動了測試位置） |

## 對你既有的資料做了什麼

沒有 — 這次只改了 skill 說明文字、版本號與測試，不讀寫你任何既有資料。

## 我替你決定的事

- **矛盾檢查的正式結果由主對話補跑** — 第一次測試時被禁止另開 agent，只能人工通讀，第 5 條先判為 partly。之後主對話照工具流程用兩個獨立 agent 補跑；我核對了它檢查的檔案與目前版本相同、讀過結果，再把第 5 條改判為 works。工具只供參考，所以我同時保留了人工通讀發現的兩處小落差。

## 你叫我跳過的步驟

沒有 — 沒有任何步驟被跳過。

## 我不確定你要不要的

- 評分工具仍把「完全沒有 NEVER 清單」當成重大缺口，而新指南說沒有隱藏陷阱就不必寫；一個真的沒有陷阱的 skill 照指南寫會被扣分。要不要讓評分工具也接受「沒有陷阱就不列」？
- 評分工具新句子說好的 NEVER 條目要附「改做什麼」，但最高分那一格和示範例子只要求寫原因、沒有替代做法。要不要把那格與例子對齊？
