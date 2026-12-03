# skill-creator-advance: positive-target phrasing and completion criteria — plan
intent: 2026-12-02-skill-writing-phrasing-completion@6ce69edba
charter: 1.1

## Current State Evidence
- Forward: `skill-creator-advance/references/skill-writing-guide.md:104-108` Writing Style has no positive-target or completion-criteria guidance; leading words and description rules unreferenced.
- Reverse: `skill-judge/SKILL.md:174-205` D3 rewards NEVER lists; `skill-refactor/references/ablation-mode.md:22` flags negative instructions — the two disagree today.
- Error: no completion-criteria rule anywhere in skill-dev-toolkit; ablation "premature completion claims" (ablation-mode.md:25) covers text claiming success, not task end conditions.
- Data: `description-design.md` is read whole by `improve_description.py:80` and pinned by `test_skill_description_standard.py:14,67`; it must stay byte-identical.
- Boundary: `skill-creator-advance/SKILL.md:83` Plan Structure references bullet lacks a branching criterion; SKILL.md is 2,995 words, under the ~3,750-word soft cap.

## Task DAG
Wave 1 — creator guidance, then judge reconciliation with release metadata.

**W1-01 Creator writing guide: positive-target and completion-criteria sections plus pointers**  after: none  acceptance: 1, 2, 3, 4
- Files: skill-dev-toolkit/skills/skill-creator-advance/references/skill-writing-guide.md, skill-dev-toolkit/skills/skill-creator-advance/SKILL.md
- Test: A1 positive: guide-positive-target-section; negative: never-list-without-alternative-flagged. A2 positive: guide-completion-two-failure-modes; boundary: completion-section-names-both-modes. A3 positive: pointers-present; negative: no-restated-leading-word-text. A4 positive: plan-structure-branching-line; boundary: skillmd-under-soft-cap.
- Risk: agent-decided — cite skill-refactor by plugin skill name, not filesystem path, keeping the creator self-contained; positive-target section capped at four sentences per critique.

**W1-02 skill-judge D3 reconciliation sentence and release metadata 0.5.3**  after: W1-01  acceptance: 5, 6
- Files: skill-dev-toolkit/skills/skill-judge/SKILL.md, skill-dev-toolkit/.claude-plugin/plugin.json, skill-dev-toolkit/.codex-plugin/plugin.json, skill-dev-toolkit/CHANGELOG.md
- Test: A5 positive: consistency-check-no-negation-contradiction; negative: d3-scoring-table-unchanged. A6 positive: package-suite-passes; negative: description-design-byte-identical.
- Risk: agent-decided — one D3 sentence, points unchanged; 0.5.3 patch bump also releases Unreleased W18 entries; codex manifest via scripts/sync_codex_manifests.py.

Wave 2 — graduate the adversarial probe that caught the NEVER-item WHY gap.

**W2-01 Graduate positive-target WHY probe into the skill-dev-toolkit suite**  after: W1-02  acceptance: 1, 5
- Files: scripts/test_creator_judge_d3_alignment.py, skill-dev-toolkit/tests/test_creator_judge_d3_alignment.py, docs/loom/2026-12-02-skill-writing-phrasing-completion/evidence/probes/test_positive_target_never_why.py
- Test: A1 positive: guide-never-items-ask-why; negative: negated-why-rejected-selftest. A5 positive: judge-d3-top-band-with-why; boundary: affirmative-why-accepted-selftest.
- Risk: agent-decided — move the probe unchanged except its repo-root path depth; it caught a defect, so closing-review requires graduation before finalize-review; lands in scripts/ because the package suite (`python3 -m pytest scripts/ -q`) must collect it.

## Simplicity check
- fold release-metadata task into W1-02 (reviewer nit) — taken

## Questions asked
① — consequence — 「是」 (answer to the restated intent, including automatic PR-opening authorization)

## Risks
1. Guidance additions are untested for output effect; A/B testing is out of scope, so benefit is inferred, not measured.
2. Consistency-check is an LLM detector; a clean result is evidence, not proof, of no contradiction.
