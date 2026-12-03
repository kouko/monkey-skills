# Changelog

All notable changes to the `skill-dev-toolkit` plugin are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this plugin adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.5.3] — 2026-12-02

### Added

- Teach positive-target phrasing and completion criteria in the
  skill-creator-advance writing guide: state the wanted behaviour, keep NEVER
  items for non-obvious traps, each stating why it matters and what to do
  instead, and name both
  completion failure modes (stopping too early, doing unneeded work).
- Point the writing guide to skill-refactor's leading-word substitution and to
  `description-design.md` for description rules, without restating either.
- State in Plan the Skill Structure that content needed by only some execution
  paths belongs in a reference file.
- Clarify skill-judge D3: a plain "don't X" with an obvious positive form
  belongs in positive phrasing and scores at most the 4-7 generic-warning
  band.

### Changed

- Review each consistency-check candidate in isolation: finish one candidate's
  reason before starting the next, quoting the governing source verbatim and
  keeping any quoted example or parenthetical within the scope its source assigns.
- Replace the consistency-check caller's reason construction: establish original
  conditions, coverage and governing scope before reconciliation, keep selected
  branches fixed, and judge non-action claims without requiring incompatible actions.
  This instruction change still requires fresh behavioral validation.
- Prepare an advisory preview requiring human source/reason review before edits
  or release decisions. Disclose the unresolved overbroad-claim false positive
  in existing report limits and live guides; reports and exit codes are not
  automatic release gates. This does not claim repaired model judgment.
- Require hash-bound decisions for every original consistency-check candidate;
  preserve raw detector files and retain all review reasons in report JSON.
  Any confirmed conflict now requires revision, regardless of confidence.
  Separately report reviewed but unresolved candidates as indeterminate (exit 3).
  Missing, stale or malformed review is an input error (exit 2), with no new report.
  This changes the CLI contract: `--decisions` is required with no legacy bypass.

### Fixed

- Clarify the refactor marginal reduction band as at least 5% and below 10%,
  keeping exactly 10% in the existing strong-win band across live guides.
- Complete optimizer HTML reports with `--holdout 0`; show unavailable cohort
  scores as neutral N/A.
- Keep creator commands in the user's project execution context while resolving
  bundled imports through command-local paths.

## [0.5.2] — 2026-11-03

### Fixed

- Apply the shared contextual description policy during packaging, retaining
  qualified exceptions and rejecting ineligible descriptions before delivery.
- Require the existing reporting caller to verify independent candidates
  against full cited files and governing authorities before merge, recording
  entry-file delegation, scope/exception quotes (or ranges searched) and reasons
  before subset selection. Judge original claims without substituting narrower
  concerns. Require supported incompatible actions after qualifications, while
  preserving conflicting facts, field definitions and values. Preserve raw
  outputs, exclusion reasons and reviewed empty groups; give no verdict when
  required review is incomplete. Consolidate duplicate review instructions;
  historical calibration does not validate caller review.
- Qualify model-family metadata when exact child runtime identity is unobserved.
- Define quick Gate 2 access, redesign setup without historical cases, and
  bounded optimization/timing stops when model identity or telemetry is absent.
- Restore skill packaging, benchmark aggregation, and bounded description
  optimization commands.
- Fail trigger evaluation on backend errors, explicit aborts, incomplete
  output, and timeouts before a conclusive decision; read completed output
  buffers and verify the real command entries.
- Keep missing token capture distinct from zero, expose observation counts,
  and suppress token deltas when either comparison population is incomplete.
- Generate optimizer descriptions from the current authority, exclude
  mechanically ineligible candidates, and require contextual review before
  applying the result.
- Reject reordered tool-call traces while preserving the documented one-call
  count tolerance and tool vocabulary.
- Keep truncated full-output viewing paths blind and mask version identities
  in session records until a choice is locked.
- Continue interactive clarification within the same displayed blind round;
  another invocation starts a new round without a pre-lock identity file.
- Export valid explicit baseline preferences and align usable-record readiness
  counts with preference-pair generation; training remains inactive.
- Reconcile description, evaluation metadata, refactor, human-choice, and blind
  auditor instructions with their operative policies.
- Synchronize translated readiness documentation and qualify golden-anchor
  comparisons so they cannot replace required human review.
- Qualify consistency reports above the nominal 25k-token bound without
  changing the 30k grouping threshold; add regression coverage and a dedicated
  toolkit CI workflow.

## [0.5.0] — 2026-09-24

### Added — `skill-consistency-check`

- **Finds rules inside a skill folder that contradict each other** by LLM
  direct detection: independent detectors read the text, with no formal
  translation step.
- **Two detection methods, one run each by default**: a read-through
  detector reports conflicts between files; a walk-through detector acts as
  the agent in 3–5 situations and reports where the next step cannot be
  followed. A four-run thorough mode is opt-in only.
- **Grouping above 30,000 estimated tokens**: larger packages are split into
  groups, each read by its own detectors.
- **High-confidence-only verdict**: only high-confidence findings block;
  medium and low findings are reported as advisory.
- The Z3 (SMT solver) prototype developed earlier on this branch was never
  released and has been removed; detection is LLM-only.

## [0.4.1] — 2026-08-28

### Changed — `skill-refactor` test pins assert invariants, not wording

- The package-mode verdict criteria pin no longer requires one exact sentence.
  It windows the RESHAPE bullet and asserts the criteria tokens co-occur there,
  so rewording the bullet does not fail while dropping a criterion does.
- No skill instruction text changed; this is a test-side change only.

## [0.4.0] — 2026-08-26

### Added — `skill-refactor` package-resource mode

- **Package-resource mode for bundled files**: captures an immutable baseline
  before an isolated candidate is edited, then reports both target-resource
  and package net accounting so moved text is not reported as a reduction.
- **Layered gates with dual-host evidence**: resource and owning-skill checks
  run before package evidence; when requested, Claude and Codex each provide
  gradeable replay evidence. Any host error is `UNGRADABLE` and blocks a pass.

## [0.3.2] — 2026-07-17

### Changed

- **`skill-judge` domain-team-adaptation reference states the two-tier token
  budget**: `references/domain-team-adaptation.md` now documents the softer
  aim of ~5,000 tokens / ~3,750 words per the official standard, alongside
  the existing CHK-SKL-010 structural budget — clarifying that the two are
  distinct (hard machine-enforced gate vs. soft calibration aim), not to be
  conflated.

## [0.3.1] — 2026-07-15

### Changed

- **`skill-judge` SKILL.md 5,459 → 4,533 words (−17.0%)**: the domain-team
  adaptation rules extracted to `references/domain-team-adaptation.md`
  (loaded only for `domain-teams/skills/{team}/` targets, with a "Do NOT
  load" guard) and the nine Common Failure Pattern bodies to
  `references/failure-patterns.md` (loaded at Step 5 diagnosis); the
  score-history section compressed to a pointer at the script docstring.
  Clears the pre-existing over-budget disclosed in #566. Behavior
  equivalence proven via 4 test prompts × 3-judge ensemble (12/12
  EQUIVALENT); `test-prompts.json` gained prompt id:4 covering the
  adaptation path. Slim round 2 of the Pocock token-economy roadmap.

## [0.3.0] — 2026-07-14

### Changed — two-tier description length standard + Pocock token-economy rules

- **Two-tier length standard, single SSOT** in `skill-creator-advance`'s
  `description-design.md` §Principle 5: normal skills ≤150 chars target
  (250 soft lint); router/CONDITIONAL skills ≤500 chars **only with a
  firing-evidence note** — an evidence-less new router stays in the
  normal band until telemetry earns the extension. Rescinds the flat
  250-char cap (provenance recorded in-section); calibrated against an
  n=88 industry description survey.
- **Pocock token-economy cutting rules ported** into the same SSOT: one
  trigger phrase per decision branch; synonyms are duplication (with a
  carve-out for the multilingual trigger belt); cut identity prose beyond
  the one-sentence WHAT. Framed as context-load vs cognitive-load — the
  description spends the reader's context budget, not just their
  attention. Attribution: [mattpocock/skills](https://github.com/mattpocock/skills) (MIT).
- `skill-creator-advance/SKILL.md` body now defers all length numbers to
  the SSOT (no second copy to drift).
- `skill-judge` D4 rescored against the two-tier standard (router-band
  lengths no longer penalized when evidence-backed).
- Description drift guard now encodes the two-tier property itself:
  section-scoped digit ban + semantic pin, injection-tested.

## [0.2.1] — 2026-07-13

### Changed — skill-creator-advance token refactor (equivalence-gated, first 0.2.0-machinery run)

- `skill-creator-advance/SKILL.md` 6,069 → 4,497 words (−25.9%), back under the
  4,500 CHK-SKL-010 cap. First real-world run of 0.2.0's taxonomy-guided
  candidate pre-pass (ranked 16 moves; estimates within ±20% of actuals) +
  the skill-refactor Q1/Q2/Q3 gate (4 test prompts, sonnet runners, 3-judge
  opus ensemble: P1/P3/P4 equivalent 3/3, P2 pass at moderate confidence —
  2 equivalent + 1 uncertain on a pre-existing doc ambiguity both versions
  carry, now BACKLOG'd).
- Extractions absorbed into existing references (no new files):
  `description-design.md` +479w (§Trigger eval query design, §triggering
  mechanism), `asking-user-questions.md` +328w (§Empty-Prompt Onboarding).
- User-approved sediment removals: §Description Best Practices → ~70w pointer
  (killed the items-6/7 contradiction with §House standard), "make
  descriptions a little 'pushy'" sentence deleted (contradicted the
  anti-over-trigger MUST).
- `test-prompts.json`: +P4 (description-optimization coverage, added
  pre-baseline so both gate sides ran identical prompts).

## [0.2.0] — 2026-07-13

### Added — Pocock compression-philosophy candidate-generation techniques

- `skill-refactor`'s `refactor-moves-catalog`: new **Leading-Word Substitution**
  move, gated by a mandatory weakest-tier equivalence guard.
- `skill-refactor`'s `ablation-mode`: a taxonomy-guided candidate pre-pass that
  ranks sections by bloat-taxonomy hits before the leave-one-out runs.
- `skill-creator-advance`: new `references/writing-lean.md` authoring reference,
  plus a net-negative pointer edit to its `SKILL.md` (6,085 → 6,069 words).

Rationale: [mattpocock/skills](https://github.com/mattpocock/skills)
`writing-great-skills` (MIT, © 2026 Matt Pocock — license verified in-session
against mattpocock/skills' own `LICENSE` file) contributes candidate-generation
techniques; `skill-refactor`'s existing equivalence gate verifies them — he
generates, our gate verifies.

## [0.1.0] — 2026-06-20

### Added — extracted from dev-workflow as a self-contained plugin

The skill-authoring lifecycle was extracted from `dev-workflow` into this
standalone, **zero-cross-plugin-dependency** plugin so it can be distributed on
its own. Skills: `skill-creator-advance`, `skill-judge`, `dogfood-skill-testing`,
`skill-refactor`, `skill-tuning`.

Self-sufficiency was achieved by **inlining** the worth-it / smallest-skill check
(previously delegated to dev-workflow's complexity-critique / proposal-critique gates,
which are general coding gates that stay in dev-workflow) and **genericizing**
documentation references (e.g. skill-judge's boundary notes vs domain-team
convention gates) — no `plugin:skill` reference to any other plugin remains.

Skill behavior is unchanged from their dev-workflow versions; only
dependency-severing edits + the `dev-workflow:` → `skill-dev-toolkit:` self-rename
were applied. The intra-set CI gates (description-standard grep guard;
skill-refactor↔skill-tuning shared-conventions drift) moved in with the skills.
