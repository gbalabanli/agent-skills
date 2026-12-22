---
name: init-workspace
description: Scaffold and initialize standard AI agent development workspace files (AGENTS.md at workspace root, plus .ai/LESSONS_LEARNED.md, .ai/FEATURE_HISTORY.md, .ai/TASKS.md, .ai/ARCHITECTURE.md) tailored to a project's codebase, tech stack, and git history. Use when initializing a new or existing codebase for optimal AI-agent collaboration based on Andrej Karpathy's agent principles.
---

# Init Workspace

Use this skill to bootstrap or repair the agent development workspace in any project.
`AGENTS.md` lives at the workspace root (where LLMs expect it); all other
memory files live in `<project_root>/.ai/`.

## Workflow

1. **Inspect Target Workspace**:
   - Detect project type, primary languages, build system (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.).
   - Check if `.ai/` directory or root documentation (`AGENTS.md`, `CLAUDE.md`, `README.md`) already exists.
   - Inspect git history to retrieve recent commits if available.

2. **Run Initialization CLI**:
    - Execute the workspace initialization script bundled with this skill
      (resolve `<skill-dir>` as the directory containing this `SKILL.md`):
      ```bash
      python <skill-dir>/scripts/init_workspace.py --path <project_root> --output-dir .ai
      ```
    - If overwriting existing files is required, pass `--overwrite`.

3. **Incremental Sync (update-workspace)**:
    - When code changes occur, new modules are added, or git commits need to be synced into `.ai/` without overwriting custom notes, run:
      ```bash
      python <skill-dir>/scripts/update_workspace.py --path <project_root> --output-dir .ai
      ```
    - It refreshes the directory tree in `.ai/ARCHITECTURE.md`, appends a dated git session log to `.ai/FEATURE_HISTORY.md`, creates missing standard folders, and preserves existing checkboxes and human-authored notes.

4. **Customize Workspace Files**:
    - Update `AGENTS.md` (workspace root) with explicit build/test commands, tools, and safety boundaries.
   - Update `.ai/ARCHITECTURE.md` with system entry points and core module descriptions.
   - Seed `.ai/TASKS.md` with initial task backlog items and verification criteria.
   - Initialize `.ai/FEATURE_HISTORY.md` with active features and initial session dev summaries.
   - Ensure `.ai/LESSONS_LEARNED.md` is clean and ready for recording pitfalls and corrections.

5. **Validate Workspace Setup**:
    - Confirm `AGENTS.md` exists at the workspace root and the other 4 files exist inside `.ai/`: `LESSONS_LEARNED.md`, `FEATURE_HISTORY.md`, `TASKS.md`, `ARCHITECTURE.md`.
    - Verify formatting and clickable file links (`AGENTS.md` links to memory files as `.ai/<name>.md`).

## Workspace Structure

`AGENTS.md` lives at the workspace root (same level as `.ai/`), where LLMs
look for it. All other workspace memory and agent instruction files reside in
`<project_root>/.ai/`:

```
<project_root>/
├── AGENTS.md              # Agent rules, setup commands, build/test scripts, safety rules (links to .ai/*.md)
└── .ai/
    ├── LESSONS_LEARNED.md    # Memory log for failures, gotchas, framework pitfalls, user rules
    ├── FEATURE_HISTORY.md    # Feature-centric development history & session summaries
    ├── TASKS.md              # Active task backlog, feature milestones, verification status
    └── ARCHITECTURE.md       # High-level architecture map, entry points, module descriptions
```

## Maintenance Rules for AI Agents

- **Failure Logging**: Record non-trivial build errors, framework traps, and user feedback in `.ai/LESSONS_LEARNED.md`.
- **Feature Session Logging**: Group session development summaries under their respective feature headers in `.ai/FEATURE_HISTORY.md`.
- **Task Tracking**: Update checkboxes in `.ai/TASKS.md` immediately upon completing items.

## Resource Usage

All paths below are relative to this skill's directory (the folder containing this `SKILL.md`):

- Script: `scripts/init_workspace.py`
- Sync script: `scripts/update_workspace.py`
- Templates: `assets/*.template`
- Guide: `references/karpathy_agent_workspace_guide.md`

## Validation

1. Run `python <skill-dir>/scripts/init_workspace.py --help` and `python <skill-dir>/scripts/update_workspace.py --help` to confirm script readiness.
2. Confirm `AGENTS.md` exists at the workspace root and the `.ai/` directory with all 4 markdown files exists, all containing non-empty project details.
