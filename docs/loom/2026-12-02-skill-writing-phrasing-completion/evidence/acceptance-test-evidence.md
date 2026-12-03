# skill-creator-advance: positive-target phrasing and completion criteria — acceptance test evidence

Tried on 2026-12-03, in a clean copy of the project at f620c83438b286fc206f3d61c9c4154201befb15.

Re-run after fix (f28255542..f620c83438b286fc206f3d61c9c4154201befb15): fresh `git worktree add --detach <scratchpad>/wt HEAD`, HEAD verified `f620c83438b286fc206f3d61c9c4154201befb15`; worktree removed afterwards. `git diff --name-only f28255542 HEAD` outside this change's docs folder lists only `scripts/test_creator_judge_d3_alignment.py`; `git diff --stat f28255542 HEAD -- skill-dev-toolkit/skills` is empty, so all skill prose is byte-identical and lines 1-5 carry over. Line 6 re-tested in full (setup check: tree loads, tests import cleanly):
- `python3 -m pytest scripts/ -q` → `718 passed in 49.31s`
- `python3 -m pytest skill-dev-toolkit -q` → `228 passed in 17.77s` (231 before; the 3 graduated tests moved out)
- `python3 -m pytest scripts/test_creator_judge_d3_alignment.py -q` → `3 passed in 0.09s`
- description-design.md and plugin manifests untouched by the fix (the diff contains no skill-dev-toolkit/ paths), so their earlier results stand.

Original run below (at f28255542).

Setup: `git worktree add <scratchpad>/wt f28255542` (fresh tree, no build step; the plugin is Markdown plus a Python test suite). All checks below ran inside that tree; worktree removed afterwards.

## 1. The skill-creator-advance writing guide contains a section telling authors to state the wanted behaviour, keeping "never" lists only for traps the model would not otherwise know and pairing each with what to do instead.
- How I tried it: `git diff 02b758144 HEAD -- skill-dev-toolkit/skills/skill-creator-advance/references/skill-writing-guide.md`; read the new section.
- What came back: new `### Positive-target phrasing` section (skill-writing-guide.md:114-116): "State the behaviour you want, not the one you forbid ... Keep a NEVER list only for traps the model would not otherwise know about. Have each kept item state why it matters and what to do instead."
- Evidence: skill-writing-guide.md:116; `skill-dev-toolkit/tests/test_creator_judge_d3_alignment.py` (3 passed).

## 2. The writing guide contains a section on completion criteria that names both failure modes: a vague criterion makes the model stop too early; an over-demanding one makes it do unneeded work.
- How I tried it: read the new section in the same diff.
- What came back: `### Completion criteria` (skill-writing-guide.md:118-120): "A vague criterion ("until it looks good") lets the model stop too early ... An over-demanding one ("check every file, run every variant") sends it on legwork the task does not need."
- Evidence: skill-writing-guide.md:120.

## 3. The writing guide points to skill-refactor's leading-word substitution (including its weakest-model-tier guard) and to description-design.md for description rules, without restating either.
- How I tried it: read guide lines 110-112; followed the pointer to `skill-refactor/references/refactor-moves-catalog.md`.
- What came back: guide:110 points to "the Leading-Word Substitution move in skill-dev-toolkit:skill-refactor (refactor-moves-catalog), including its rule that the substitution is verified on the weakest model tier"; target exists at refactor-moves-catalog.md:118 with its "Guard (mandatory)" weakest-tier paragraph at :125-131. guide:112 is a one-line pointer "Description (frontmatter) rules live in references/description-design.md" — no description rules restated.
- Evidence: skill-writing-guide.md:110,112; refactor-moves-catalog.md:118,125.

## 4. The Plan Structure step states that content belongs in a reference file when only some execution paths need it.
- How I tried it: diff of `skill-creator-advance/SKILL.md`.
- What came back: SKILL.md:83 `references/` bullet now ends "Put a block here when only some execution paths need it; content every run needs stays in the body".
- Evidence: skill-creator-advance/SKILL.md:83.

## 5. skill-judge's anti-pattern dimension states how its NEVER-list scoring relates to the positive-target rule, and a skill-consistency-check run over the creator writing guide plus skill-judge reports no contradiction on negative phrasing.
- How I tried it (part a): read skill-judge/SKILL.md D3. Line 181 (new): "Strong NEVER items pair a trap with why and what to do instead; plain "don't X" with an obvious positive form belongs in positive-target phrasing (max 4-7)." — states the relation. Satisfied.
- How I tried it (part b): read `skill-consistency-check/SKILL.md`. Its step 3 requires detectors to run as independent fresh-context subagents and says "detections produced in your own context are not independent and are not what was validated; if the host has no subagents at all, say so to the user and stop." This run was dispatched with the instruction not to spawn further agents, so the skill could not be run as written; `plan_groups.py` / `merge_report.py` were not run and no consistency report exists.
- Substitute (not the skill's verdict): a manual read-through of skill-writing-guide.md (full), skill-judge/SKILL.md (D3 lines 173-207, green flags :95-101, "NEVER Do When Evaluating" :513-523, checklist :657) and skill-refactor/references/ablation-mode.md:7-27.
  - No direct contradiction: guide:116 keeps NEVER items for non-obvious traps with why + alternative; judge D3 rewards exactly those (12-15 row) and puts plain "don't X" in 4-7; ablation-mode.md:22-24 lists negative instructions only as a candidate-ordering taxonomy ("produces no verdicts by itself", :11), so it does not delete trap-lists the judge rewards.
  - Residual tension N1 (nit): judge:520 "if there's no NEVER list, that's a significant gap" and checklist :657 "[ ] Has explicit NEVER list" vs guide:116 "Keep a NEVER list only for traps the model would not otherwise know about" — an author of a skill with no such traps, following the guide, omits the list and loses D3 points.
  - Residual tension N2 (nit): judge:181 asks strong items to give "what to do instead", but the 12-15 rubric row (:188) and the "Expert anti-patterns" exemplar (:191-197) require only WHY and show no alternative.
- Evidence: skill-judge/SKILL.md:181,188,191-197,520,657; skill-writing-guide.md:116; ablation-mode.md:11,22-24; skill-consistency-check/SKILL.md step 3.
- Re-run 2026-12-03 (part b, re-tested in full; no functional change since f28255542 — `git diff --stat f28255542 88b19920a` touches only this report and this evidence file): the main session ran skill-dev-toolkit:skill-consistency-check per its SKILL.md with two independent detector subagents (read-through, walk-through), model identity recorded as unknown. Target package (scratchpad `ccheck/pkg/`): SKILL.md, references/skill-writing-guide.md, references/ablation-mode.md.
  - Byte check by me: `cmp pkg/SKILL.md skill-dev-toolkit/skills/skill-judge/SKILL.md`, `cmp pkg/references/skill-writing-guide.md skill-dev-toolkit/skills/skill-creator-advance/references/skill-writing-guide.md`, `cmp pkg/references/ablation-mode.md skill-dev-toolkit/skills/skill-refactor/references/ablation-mode.md` — all three identical at HEAD 88b19920a.
  - Run outputs read: plan.json (3 files, 8,574 tokens, one group, not over limit); read-1.json `{"findings": []}`; simulate-1.json `{"findings": []}`; decisions.json no decisions; merge_report.py exit 0 (per dispatcher).
  - Report: verdict **pass**, confirmed 0, excluded 0, indeterminate 0; `"model": "unknown"`, `"model_matches_reference": false` with "Accuracy with this model is not validated"; report states it is advisory and not a release gate. Copied verbatim to `evidence/consistency-report.md` and `evidence/consistency-report.json`.
  - My judgment: the run satisfies the line's wording (a run reports no contradiction). It agrees with the manual read: N1 and N2 above are scoring/exemplar gaps, not contradictions, and they stay open as nits. Caveats carried into the report row: advisory tool, unvalidated model identity, known blind spot for conditional contradictions (N1 is of that shape: conflicts only for a skill with no non-obvious traps).
  - Result: works (was partly).

## 6. description-design.md is unchanged, the existing skill-dev-toolkit test suite passes, and the plugin version is bumped.
- How I tried it:
  - `git diff --stat 02b758144 HEAD -- .../description-design.md` → empty; blob ids at both commits `31f64ff69ab06b67f3736c86ca3dc8cfb39d2a6f` (byte-identical).
  - `python3 -m pytest skill-dev-toolkit -q -p no:cacheprovider` → `231 passed in 19.01s`.
  - `skill-dev-toolkit/.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`: `"version": "0.5.2"` → `"0.5.3"`; CHANGELOG.md:7 `## [0.5.3] — 2026-12-02`.
  - Repo package suite `python3 -m pytest scripts/ -q` NOT run here — left to finalize-review, which runs it and blocks on failure.
- Evidence: commands and output above.
