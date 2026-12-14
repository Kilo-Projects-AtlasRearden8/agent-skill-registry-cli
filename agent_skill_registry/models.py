"""Data model for an agent skill."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass
class Skill:
    """A reusable AI agent skill stored in the local registry."""

    id: str
    title: str
    content: str
    tags: list[str] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Skill":
        return cls(
            id=str(data["id"]),
            title=str(data["title"]),
            content=str(data.get("content", "")),
            tags=[str(t) for t in data.get("tags", [])],
            created_at=str(data.get("created_at", "")),
            updated_at=str(data.get("updated_at", "")),
        )
