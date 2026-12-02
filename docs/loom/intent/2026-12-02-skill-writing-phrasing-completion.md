# skill-creator-advance: positive-target phrasing and completion criteria
originator: kouko
kind: engineering
needs-design: no — edits skill reference prose (skill artifact type); no interface surface, single-state wording change
evidence: [skill-dev-toolkit/skills/skill-creator-advance/references/skill-writing-guide.md, skill-dev-toolkit/skills/skill-judge/SKILL.md, skill-dev-toolkit/skills/skill-refactor/references/ablation-mode.md, skill-dev-toolkit/skills/skill-refactor/references/refactor-moves-catalog.md, skill-dev-toolkit/skills/skill-creator-advance/references/description-design.md]
status: confirmed 2026-12-02
intent_confirmed_sha: 8e3349feccf68202b49a6f6e06538c9665e210bd
publication: automatic — authorized 2026-12-02 by kouko

## Problem
When skill-creator-advance is used to write a new skill, its writing guide says nothing about two failure modes the toolkit already knows: instructions phrased as "don't do X" instead of the wanted behaviour, and a skill that never states when its task is finished. skill-refactor only catches the first after the fact (ablation taxonomy), and nothing covers the second, so new skills are written with them and fixed later, if at all. The toolkit also disagrees with itself: skill-judge D3 rewards NEVER lists while skill-refactor flags negative instructions, so an author who follows one is penalised by the other. Leading-word substitution and the description rules exist elsewhere in the toolkit but the writing guide does not point to them.

## Proposed outcome
The skill-creator-advance writing guide teaches positive-target phrasing and completion criteria at authoring time, points to the existing leading-word and description rules instead of restating them, and the creator, judge and refactor skills give one consistent answer about negative phrasing.

## Acceptance
1. The skill-creator-advance writing guide contains a section telling authors to state the wanted behaviour, keeping "never" lists only for traps the model would not otherwise know and pairing each with what to do instead.
2. The writing guide contains a section on completion criteria that names both failure modes: a vague criterion makes the model stop too early; an over-demanding one makes it do unneeded work.
3. The writing guide points to skill-refactor's leading-word substitution (including its weakest-model-tier guard) and to description-design.md for description rules, without restating either.
4. The Plan Structure step states that content belongs in a reference file when only some execution paths need it.
5. skill-judge's anti-pattern dimension states how its NEVER-list scoring relates to the positive-target rule, and a skill-consistency-check run over the creator writing guide plus skill-judge reports no contradiction on negative phrasing.
6. description-design.md is unchanged, the existing skill-dev-toolkit test suite passes, and the plugin version is bumped.

## Constraints
- description-design.md stays the single authority for description rules (spec REQ-5 of the earlier repair change); its content is not moved or merged.
- skill-creator-advance SKILL.md stays under the repo's ~5,000-token soft cap.
- Skill content changes require a plugin version bump (repo rule).

## Out of scope
- Merging description-design.md with body-writing rules.
- A cognitive-load / user-invoked-only (`disable-model-invocation`) section.
- A progressive-disclosure checklist in writing-lean.md, and merging or deleting writing-lean.md.
- Porting any mattpocock/skills file verbatim.
- A/B output testing of the new guidance.

## Open questions
- none
