"""Tests for the JSON storage backend."""

import json
import os
import tempfile

from agent_skill_registry.models import Skill
from agent_skill_registry.storage import SkillStore


def test_add_and_get_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        store = SkillStore(os.path.join(tmp, "skills.json"))
        skill = store.add(Skill(id="", title="Chess", content="moves", tags=["chess"]))
        assert skill.id
        fetched = store.get(skill.id)
        assert fetched is not None
        assert fetched.title == "Chess"
        assert fetched.tags == ["chess"]
        assert fetched.created_at == fetched.updated_at


def test_update_tags_add_and_remove():
    with tempfile.TemporaryDirectory() as tmp:
        store = SkillStore(os.path.join(tmp, "skills.json"))
        skill = store.add(Skill(id="", title="A", content="x", tags=["chess"]))
        updated = store.update_tags(skill.id, add=["gaming"], remove=["chess"])
        assert updated is not None
        assert updated.tags == ["gaming"]
        persisted = store.get(skill.id)
        assert persisted.tags == ["gaming"]


def test_delete_removes_skill():
    with tempfile.TemporaryDirectory() as tmp:
        store = SkillStore(os.path.join(tmp, "skills.json"))
        skill = store.add(Skill(id="", title="A", content="x", tags=[]))
        assert store.delete(skill.id) is True
        assert store.get(skill.id) is None
        assert store.delete(skill.id) is False


def test_persists_across_store_instances():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "skills.json")
        store1 = SkillStore(path)
        skill = store1.add(Skill(id="fixed-id", title="A", content="x", tags=["a"]))
        store2 = SkillStore(path)
        fetched = store2.get("fixed-id")
        assert fetched is not None
        assert fetched.title == "A"


def test_store_creates_parent_directory():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "nested", "dir", "skills.json")
        store = SkillStore(path)
        store.add(Skill(id="id-1", title="A", content="x", tags=[]))
        assert os.path.exists(path)
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        assert isinstance(data, list)
        assert data[0]["id"] == "id-1"
