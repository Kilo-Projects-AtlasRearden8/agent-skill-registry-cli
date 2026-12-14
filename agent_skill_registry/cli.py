"""Command-line interface for the agent skill registry."""

from __future__ import annotations

import argparse
import sys

from .search import match_tag, search_skills
from .storage import DEFAULT_STORE, SkillStore
from .models import Skill


def _read_content(args) -> str:
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as fh:
                return fh.read()
        except OSError as exc:
            print(f"error: cannot read file {args.file}: {exc}", file=sys.stderr)
            sys.exit(1)
    if args.content is not None:
        return args.content
    print("error: provide --content or --file", file=sys.stderr)
    sys.exit(1)


def cmd_register(args) -> None:
    store = SkillStore(args.store)
    content = _read_content(args)
    tags = [t for t in (args.tag or []) if t]
    skill = Skill(id=args.id or "", title=args.title, content=content, tags=tags)
    store.add(skill)
    print(f"registered: {skill.id}  {skill.title}")


def cmd_update(args) -> None:
    store = SkillStore(args.store)
    skill = store.get(args.id)
    if skill is None:
        print(f"error: skill not found: {args.id}", file=sys.stderr)
        sys.exit(1)
    if args.title:
        skill.title = args.title
    if args.content is not None:
        skill.content = args.content
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as fh:
                skill.content = fh.read()
        except OSError as exc:
            print(f"error: cannot read file {args.file}: {exc}", file=sys.stderr)
            sys.exit(1)
    if args.tag is not None:
        skill.tags = [t for t in args.tag if t]
    store.add(skill)
    print(f"updated: {skill.id}  {skill.title}")


def cmd_list(args) -> None:
    store = SkillStore(args.store)
    skills = store.list()
    if args.tag:
        skills = [s for s in skills if match_tag(s, args.tag)]
    if not skills:
        print("no skills found")
        return
    for skill in skills:
        tags = ",".join(skill.tags) if skill.tags else "-"
        print(f"{skill.id}  {skill.title}  [{tags}]")


def cmd_search(args) -> None:
    store = SkillStore(args.store)
    skills = search_skills(store.list(), query=args.query, tag=args.tag)
    if not skills:
        print("no skills found")
        return
    for skill in skills:
        tags = ",".join(skill.tags) if skill.tags else "-"
        print(f"{skill.id}  {skill.title}  [{tags}]")


def cmd_show(args) -> None:
    store = SkillStore(args.store)
    skill = store.get(args.id)
    if skill is None:
        print(f"error: skill not found: {args.id}", file=sys.stderr)
        sys.exit(1)
    tags = ",".join(skill.tags) if skill.tags else "-"
    print(f"id:     {skill.id}")
    print(f"title:  {skill.title}")
    print(f"tags:   {tags}")
    print(f"created:{skill.created_at}")
    print(f"updated:{skill.updated_at}")
    print()
    print(skill.content)


def cmd_tag(args) -> None:
    store = SkillStore(args.store)
    skill = store.update_tags(args.id, add=args.add or [], remove=args.remove or [])
    if skill is None:
        print(f"error: skill not found: {args.id}", file=sys.stderr)
        sys.exit(1)
    tags = ",".join(skill.tags) if skill.tags else "-"
    print(f"tags for {skill.id}: {tags}")


def cmd_export(args) -> None:
    store = SkillStore(args.store)
    skills = store.list()
    if args.format == "json":
        payload = [s.to_dict() for s in skills]
        text = __import__("json").dumps(payload, indent=2, ensure_ascii=False)
    else:
        lines = ["# Agent Skills Export", ""]
        for skill in skills:
            lines.append(f"## {skill.title}")
            lines.append(f"- id: {skill.id}")
            lines.append(f"- tags: {', '.join(skill.tags) if skill.tags else 'none'}")
            lines.append(f"- created: {skill.created_at}")
            lines.append("")
            lines.append(skill.content)
            lines.append("")
        text = "\n".join(lines)
    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(text)
        except OSError as exc:
            print(f"error: cannot write {args.output}: {exc}", file=sys.stderr)
            sys.exit(1)
        print(f"exported {len(skills)} skills to {args.output}")
    else:
        print(text)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agent-skill-registry",
        description="Register, tag, search, and export AI agent skills locally.",
    )
    parser.add_argument(
        "--store",
        default=None,
        help=f"Path to the JSON skills store (default: {DEFAULT_STORE}, or AGENT_SKILL_REGISTRY_STORE)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_register = sub.add_parser("register", help="Register a new skill")
    p_register.add_argument("title", help="Skill title")
    p_register.add_argument("--content", help="Skill content text")
    p_register.add_argument("--file", help="Read skill content from a file")
    p_register.add_argument("--tag", action="append", help="Tag to apply (repeatable)")
    p_register.add_argument("--id", help="Explicit skill id (optional)")
    p_register.set_defaults(func=cmd_register)

    p_update = sub.add_parser("update", help="Update an existing skill by id")
    p_update.add_argument("id", help="Skill id to update")
    p_update.add_argument("title", nargs="?", help="New skill title (optional)")
    p_update.add_argument("--content", help="New skill content text")
    p_update.add_argument("--file", help="Read new skill content from a file")
    p_update.add_argument("--tag", action="append", help="Replace all tags (repeatable)")
    p_update.set_defaults(func=cmd_update)

    p_list = sub.add_parser("list", help="List registered skills")
    p_list.add_argument("--tag", help="Filter by tag")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Search skills by tag or keyword")
    p_search.add_argument("query", help="Keyword to match in title, content, or tags")
    p_search.add_argument("--tag", help="Also filter by tag")
    p_search.set_defaults(func=cmd_search)

    p_show = sub.add_parser("show", help="Show a skill's full content")
    p_show.add_argument("id", help="Skill id")
    p_show.set_defaults(func=cmd_show)

    p_tag = sub.add_parser("tag", help="Add or remove tags on a skill")
    p_tag.add_argument("id", help="Skill id")
    p_tag.add_argument("--add", action="append", help="Tag to add (repeatable)")
    p_tag.add_argument("--remove", action="append", help="Tag to remove (repeatable)")
    p_tag.set_defaults(func=cmd_tag)

    p_export = sub.add_parser("export", help="Export all skills to JSON or Markdown")
    p_export.add_argument("--format", choices=["json", "md"], default="json")
    p_export.add_argument("--output", help="Write export to a file instead of stdout")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
