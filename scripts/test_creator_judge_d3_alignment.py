# concern: authoring-time guidance diverges from skill-judge D3 scoring, so an
# author who follows the creator guide is scored down by the judge.
"""Regression test (graduated adversarial probe): the creator guide's NEVER-item rule must ask for the WHY.

skill-judge D3 reserves its top band (12-15) for anti-patterns "with WHY".
The creator guide's Positive-target phrasing section tells authors to pair
each NEVER item with what to do instead, but a cold author following it can
drop the reason and land in the 8-11 band. This probe pins that the section
affirmatively asks for the reason alongside each kept NEVER item.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "skill-dev-toolkit/skills/skill-creator-advance/references/skill-writing-guide.md"
JUDGE = ROOT / "skill-dev-toolkit/skills/skill-judge/SKILL.md"

AFFIRMATIVE = re.compile(r"\b(pair|give|state|explain|add|include|say)\b", re.I)
NEGATION = re.compile(r"\b(not|no|never|without|don't|do not)\b", re.I)
WHY = re.compile(r"\b(why|reason)\b", re.I)


def _section(text, heading):
    m = re.search(rf"^### {re.escape(heading)}\n(.*?)(?=^#{{2,3}} |\Z)", text, re.S | re.M)
    assert m, f"section {heading!r} missing"
    return m.group(1)


def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def _affirms_why(sentence):
    w = WHY.search(sentence)
    if not w:
        return False
    head = sentence[: w.start()]
    return bool(AFFIRMATIVE.search(head)) and not NEGATION.search(
        re.sub(r"\"[^\"]*\"", "", sentence)
    )


def test_affirms_why_selftest_affirmative_accepted():
    """A sentence that asks authors to give the reason is accepted."""
    assert _affirms_why("Pair each item with what to do instead and say why it bites.")


def test_affirms_why_selftest_negated_rejected():
    """A sentence that waives the reason is rejected."""
    assert not _affirms_why("Pair each item with an alternative; no need to say why.")


def test_positive_target_section_never_items_ask_for_why():
    """The guide's NEVER-item rule asks for the reason D3's top band requires."""
    assert "with WHY" in JUDGE.read_text(encoding="utf-8")
    section = _section(GUIDE.read_text(encoding="utf-8"), "Positive-target phrasing")
    assert any(_affirms_why(s) for s in _sentences(section)), (
        "Positive-target phrasing never asks authors to state WHY each kept "
        "NEVER item matters; skill-judge D3 12-15 requires it"
    )
