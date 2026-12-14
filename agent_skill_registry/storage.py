"""JSON storage backend for the agent skill registry."""

from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

from .models import Skill

DEFAULT_DIR = Path.home() / ".agent_skill_registry"
DEFAULT_STORE = DEFAULT_DIR / "skills.json"


class SkillStore:
    """Persist skills to a local JSON file."""

    def __init__(self, path: str | Path | None = None) -> None:
        if path is None:
            path = os.environ.get("AGENT_SKILL_REGISTRY_STORE", str(DEFAULT_STORE))
        self.path = Path(path)
        self._skills: dict[str, Skill] = {}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            self._skills = {}
            return
        try:
            with self.path.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            self._skills = {}
            return
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict) and isinstance(data.get("skills"), list):
            items = data["skills"]
        else:
            items = []
        self._skills = {}
        for item in items:
            try:
                skill = Skill.from_dict(item)
                self._skills[skill.id] = skill
            except (KeyError, TypeError):
                continue

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = [skill.to_dict() for skill in self._skills.values()]
        tmp_path = self.path.with_suffix(self.path.suffix + ".tmp")
        with tmp_path.open("w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        tmp_path.replace(self.path)

    def add(self, skill: Skill) -> Skill:
        if not skill.id:
            skill.id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        if not skill.created_at:
            skill.created_at = now
        skill.updated_at = now
        self._skills[skill.id] = skill
        self.save()
        return skill

    def get(self, skill_id: str) -> Skill | None:
        return self._skills.get(skill_id)

    def list(self) -> list[Skill]:
        return sorted(self._skills.values(), key=lambda skill: skill.title.lower())

    def delete(self, skill_id: str) -> bool:
        if skill_id in self._skills:
            del self._skills[skill_id]
            self.save()
            return True
        return False

    def update_tags(
        self, skill_id: str, add: list[str] | None = None, remove: list[str] | None = None
    ) -> Skill | None:
        skill = self._skills.get(skill_id)
        if skill is None:
            return None
        tags = list(skill.tags)
        for tag in remove or []:
            while tag in tags:
                tags.remove(tag)
        for tag in add or []:
            if tag not in tags:
                tags.append(tag)
        skill.tags = tags
        skill.updated_at = datetime.now(timezone.utc).isoformat()
        self._skills[skill_id] = skill
        self.save()
        return skill
