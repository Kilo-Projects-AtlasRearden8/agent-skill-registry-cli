"""Tag and search logic for the agent skill registry."""

from __future__ import annotations

from .models import Skill


def normalize_tag(tag: str) -> str:
    """Return a canonical lowercase tag with surrounding whitespace removed."""
    return tag.strip().lower()


def match_tag(skill: Skill, tag: str) -> bool:
    """Return True if the skill carries the given tag (case-insensitive)."""
    wanted = normalize_tag(tag)
    return any(normalize_tag(existing) == wanted for existing in skill.tags)


def _text_matches(skill: Skill, query: str) -> bool:
    q = query.lower()
    if q in skill.title.lower():
        return True
    if q in skill.content.lower():
        return True
    if q in " ".join(skill.tags).lower():
        return True
    return False


def search_skills(
    skills: list[Skill], query: str = "", tag: str | None = None
) -> list[Skill]:
    """Filter skills by optional tag and/or free-text query.

    A skill matches when it satisfies the tag filter (if given) and contains
    the query in its title, content, or tags (if a query is given).
    """
    results: list[Skill] = []
    for skill in skills:
        if tag is not None and not match_tag(skill, tag):
            continue
        if query and not _text_matches(skill, query):
            continue
        results.append(skill)
    return results
