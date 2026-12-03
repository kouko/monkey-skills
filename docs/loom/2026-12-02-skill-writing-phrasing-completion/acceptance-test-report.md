# skill-creator-advance：正向目標寫法與完成條件 — 我試了什麼、結果如何

Tried on 2026-12-03, in a clean copy of the project at f28255542. How I tried
each line and what came back: `docs/loom/2026-12-02-skill-writing-phrasing-completion/evidence/acceptance-test-evidence.md`.

## 你要的東西，逐條

| # | 你要的 | 判定 | 結果 | 重跑 |
|---|---|---|---|---|
| 1 | The skill-creator-advance writing guide contains a section telling authors to state the wanted behaviour, keeping "never" lists only for traps the model would not otherwise know and pairing each with what to do instead. | works | 寫作指南新增一節，要求寫出想要的行為；「NEVER」清單只留給模型不會自己知道的陷阱，且每條要說原因與改做什麼。 | — |
| 2 | The writing guide contains a section on completion criteria that names both failure modes: a vague criterion makes the model stop too early; an over-demanding one makes it do unneeded work. | works | 新增「完成條件」一節，兩種失敗（太模糊會提早收工、太嚴苛會做多餘的事）都有點名並附例子。 | — |
| 3 | The writing guide points to skill-refactor's leading-word substitution (including its weakest-model-tier guard) and to description-design.md for description rules, without restating either. | works | 兩處都只是一行指向，指過去的內容確實存在（含「要在最弱模型上驗證」的規定），沒有重抄。 | — |
| 4 | The Plan Structure step states that content belongs in a reference file when only some execution paths need it. | works | 規劃檔案結構那一步已寫明：只有部分流程用得到的內容放參考檔，每次都要的留在主檔。 | — |
| 5 | skill-judge's anti-pattern dimension states how its NEVER-list scoring relates to the positive-target rule, and a skill-consistency-check run over the creator writing guide plus skill-judge reports no contradiction on negative phrasing. | partly | 評分工具已補上一句說明兩者關係；但矛盾檢查工具本身規定必須另開獨立 agent 跑，這次被指示不得另開，所以沒有正式跑。我人工逐條讀過，沒找到直接矛盾，只有兩處小落差（見下方「不確定」）。 | — |
| 6 | description-design.md is unchanged, the existing skill-dev-toolkit test suite passes, and the plugin version is bumped. | works | 描述規則檔與改動前逐位元相同；這個 plugin 自己的 231 個測試全過；兩份 manifest 都升到 0.5.3。整個 repo 的完整測試由自動測試套件負責，它在變更被接受前執行，失敗就擋下。 | — |

## 對你既有的資料做了什麼

沒有 — 這次只改了 skill 說明文字、版本號與測試，不讀寫你任何既有資料。

## 我替你決定的事

- **矛盾檢查沒照工具規定的方式跑** — 該工具要求另開獨立 agent，而這次派工明確禁止再開 agent，我選擇人工通讀代替，並把第 5 條判為 partly 而非 works。要補正式結果，只需在主對話裡照該工具流程跑一次（約幾分鐘）。

## 你叫我跳過的步驟

沒有 — 沒有任何步驟被跳過。

## 我不確定你要不要的

- 評分工具仍把「完全沒有 NEVER 清單」當成重大缺口，而新指南說沒有隱藏陷阱就不必寫；一個真的沒有陷阱的 skill 照指南寫會被扣分。要不要讓評分工具也接受「沒有陷阱就不列」？
- 評分工具新句子說好的 NEVER 條目要附「改做什麼」，但最高分那一格和示範例子只要求寫原因、沒有替代做法。要不要把那格與例子對齊？
