"""Tests for tag and search logic."""

from agent_skill_registry.models import Skill
from agent_skill_registry.search import match_tag, search_skills


def _skill(skill_id, title, content, tags):
    return Skill(id=skill_id, title=title, content=content, tags=list(tags))


def test_match_tag_case_insensitive():
    skill = _skill("1", "Chess explainer", "explain openings", ["Chess", "Gaming"])
    assert match_tag(skill, "chess") is True
    assert match_tag(skill, "CHESS") is True
    assert match_tag(skill, "gaming") is True
    assert match_tag(skill, "books") is False


def test_match_tag_whitespace():
    skill = _skill("1", "T", "c", ["  padding  "])
    assert match_tag(skill, "padding") is True


def test_search_skills_by_keyword_title():
    skills = [_skill("1", "Chess openings", "explain the sicilian", ["chess"])]
    results = search_skills(skills, query="sicilian")
    assert [s.id for s in results] == ["1"]


def test_search_skills_by_keyword_content():
    skills = [_skill("1", "Chess", "the sicilian opening is sharp", ["chess"])]
    results = search_skills(skills, query="sharp")
    assert [s.id for s in results] == ["1"]


def test_search_skills_by_keyword_tags():
    skills = [_skill("1", "Chess", "moves", ["chess", "tactics"])]
    results = search_skills(skills, query="tactics")
    assert [s.id for s in results] == ["1"]


def test_search_skills_empty_query_returns_all():
    skills = [_skill("1", "A", "x", []), _skill("2", "B", "y", [])]
    assert len(search_skills(skills, query="")) == 2


def test_search_skills_tag_filter():
    skills = [
        _skill("1", "A", "x", ["chess"]),
        _skill("2", "B", "y", ["books"]),
    ]
    results = search_skills(skills, tag="chess")
    assert [s.id for s in results] == ["1"]


def test_search_skills_tag_and_query():
    skills = [_skill("1", "Chess", "sicilian defense", ["chess"])]
    results = search_skills(skills, query="defense", tag="chess")
    assert [s.id for s in results] == ["1"]
    results = search_skills(skills, query="defense", tag="books")
    assert results == []
