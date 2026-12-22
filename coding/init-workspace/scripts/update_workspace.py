#!/usr/bin/env python3
"""
update_workspace.py - Automated workspace update CLI script for AI agent development.
Refreshes .ai/ agent documentation (ARCHITECTURE.md tree map, FEATURE_HISTORY.md git session log)
and syncs missing design specs/folder structures without clobbering existing custom content.
"""

import argparse
import datetime
import json
import os
import re
import subprocess
import sys

IGNORE_DIRS = {
    ".git", ".svn", ".hg", ".ai", "node_modules", "venv", ".venv", "env",
    "__pycache__", ".pytest_cache", ".ruff_cache", "dist", "build", "target",
    ".idea", ".vscode", ".next", ".nuxt", "bin", "obj"
}

def get_git_commits(root_path, max_commits=10):
    git_commits = []
    try:
        res = subprocess.run(
            ["git", "log", "-n", str(max_commits), "--oneline"],
            cwd=root_path,
            capture_output=True,
            text=True,
            check=True
        )
        lines = res.stdout.strip().split("\n")
        for l in lines:
            if l.strip():
                git_commits.append(l.strip())
    except Exception:
        pass
    return git_commits

def generate_dir_tree(root_path, max_depth=2):
    lines = [f"{os.path.basename(os.path.abspath(root_path))}/"]

    def _walk(current_dir, depth):
        if depth > max_depth:
            return
        try:
            entries = sorted(os.listdir(current_dir))
        except Exception:
            return

        dirs = [e for e in entries if os.path.isdir(os.path.join(current_dir, e)) and e not in IGNORE_DIRS]
        files = [e for e in entries if os.path.isfile(os.path.join(current_dir, e))]

        indent = "│   " * depth
        for d in dirs[:10]:
            lines.append(f"{indent}├── {d}/")
            _walk(os.path.join(current_dir, d), depth + 1)

        for f in files[:10]:
            lines.append(f"{indent}├── {f}")

    _walk(root_path, 1)
    return "\n".join(lines)

def update_architecture_md(arch_file, dir_tree):
    if not os.path.exists(arch_file):
        return False, "File does not exist"

    with open(arch_file, "r", encoding="utf-8") as f:
        content = f.read()

    tree_pattern = r"(```\n(?:[^\n]*[\/\\].*\n)+```)"
    new_tree_block = f"```\n{dir_tree}\n```"

    if "```" in content:
        updated_content = re.sub(r"```(?:\w+)?\n(?:[^\n]*\/.*\n)+```", new_tree_block, content, count=1)
        if updated_content == content:
            updated_content = re.sub(r"```\n.*?```", new_tree_block, content, flags=re.DOTALL, count=1)
    else:
        updated_content = content + f"\n\n## Target Directory Structure\n\n{new_tree_block}\n"

    with open(arch_file, "w", encoding="utf-8") as f:
        f.write(updated_content)

    return True, "Updated directory tree map"

def update_feature_history_md(feature_file, git_commits):
    if not os.path.exists(feature_file) or not git_commits:
        return False, "No git commits or file missing"

    with open(feature_file, "r", encoding="utf-8") as f:
        content = f.read()

    today_str = datetime.date.today().strftime("%Y-%m-%d")
    commit_list_str = "\n".join([f"  - `{c}`" for c in git_commits])

    session_header = f"### Session Log: Update {today_str}"

    if session_header in content:
        return False, "Today's session log already up to date"

    new_session_block = f"""

### Session Log: Update {today_str}
- **Date**: {today_str}
- **Summary**: Incremental workspace update & commit synchronization.
- **Git Commits**:
{commit_list_str}
"""
    updated_content = content.strip() + new_session_block + "\n"

    with open(feature_file, "w", encoding="utf-8") as f:
        f.write(updated_content)

    return True, f"Appended new session log with {len(git_commits)} commit references"

def sync_missing_directories(root_path):
    folders = [
        "docs/design/screenshots",
        "src/components",
        "src/navigation",
        "src/screens",
        "src/services",
        "src/templates",
        "src/types",
        "src/utils"
    ]
    created = []
    for folder in folders:
        full_path = os.path.join(root_path, folder)
        if not os.path.exists(full_path):
            os.makedirs(full_path, exist_ok=True)
            created.append(folder)
            placeholder = os.path.join(full_path, ".gitkeep")
            if not os.path.exists(placeholder):
                with open(placeholder, "w", encoding="utf-8") as gf:
                    gf.write("")
    return created

def main():
    parser = argparse.ArgumentParser(description="Update and synchronize .ai/ workspace documentation and project folder structure.")
    parser.add_argument("--path", default=".", help="Root path of target repository (default: current directory)")
    parser.add_argument("--output-dir", default=".ai", help="Subfolder for workspace files (default: .ai)")

    args = parser.parse_args()
    abs_path = os.path.abspath(args.path)

    if not os.path.isdir(abs_path):
        print(f"Error: Target path '{abs_path}' is not a directory.", file=sys.stderr)
        sys.exit(1)

    ai_dir = os.path.join(abs_path, args.output_dir)
    arch_file = os.path.join(ai_dir, "ARCHITECTURE.md")
    feature_file = os.path.join(ai_dir, "FEATURE_HISTORY.md")

    print(f"Updating workspace memory & structure in '{abs_path}'...\n")

    created_dirs = sync_missing_directories(abs_path)
    if created_dirs:
        print("Created missing project directories:")
        for d in created_dirs:
            print(f"  - {d}/")

    dir_tree = generate_dir_tree(abs_path)
    arch_success, arch_msg = update_architecture_md(arch_file, dir_tree)
    print(f"\n[ARCHITECTURE.md]: {arch_msg}")

    git_commits = get_git_commits(abs_path)
    feat_success, feat_msg = update_feature_history_md(feature_file, git_commits)
    print(f"[FEATURE_HISTORY.md]: {feat_msg}")

    print("\nWorkspace update complete!")

if __name__ == "__main__":
    main()
