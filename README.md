# Claude starter kit

A small Claude Code setup to copy into your own project: project rules, permissions, two hooks and two skills. A tiny Python sales report is included as a working example.

## What's inside

**The kit (copy these)**

- `CLAUDE.md`: project notes and rules Claude reads at the start of every session.
- `.claude/settings.json`: what Claude may run, what it may not, and when the hooks run.
- `.claude/hooks/block-env.sh`: blocks file and shell tool calls that name `.env`, `.env.local` and similar files.
- `.claude/hooks/format.sh`: formats each file Claude edits (Ruff for Python, Prettier for JS, TS and JSON).
- `.claude/skills/commit-msg/SKILL.md`: `/commit-msg` drafts a commit message from staged changes.
- `.claude/skills/explain-for-client/SKILL.md`: `/explain-for-client` turns a diff into a plain-English note.

**The example app (leave these behind)**

- `report.py`: prints total sales per product.
- `sales.csv`: sample data for the report.
- `test_report.py`: tests for the report's calculations.
- `src/claude_starter_kit/__init__.py`: unused stub from the uv template.
- `pyproject.toml`, `uv.lock`, `.python-version`: Python project setup, locked packages and Python version.
- `.gitignore`: keeps `.env`, `CLAUDE.local.md` and Python build files out of Git.

## Install

1. Clone the kit:
   ```sh
   git clone https://github.com/nuprashant/claude-starter-kit.git
   ```
2. Install [Claude Code](https://code.claude.com/docs) and `jq`. Add `ruff` for Python formatting, or Node.js for Prettier. **Without `jq`, the `.env` hook blocks every file and shell call, so nothing slips through.**
3. From the cloned `claude-starter-kit` folder, copy the kit into your project. This overwrites files with the same names, so if you already have a `CLAUDE.md` or `.claude/settings.json`, merge those by hand instead.
   ```sh
   cp -R .claude CLAUDE.md /path/to/your-project/
   ```
4. In your project, rewrite the Stack, Commands and Tests sections of `CLAUDE.md`; they describe the example app. In `settings.json`, change `uv run pytest` to your test command.
5. Add `.env`, `.env.*` and `CLAUDE.local.md` to your `.gitignore`.
6. Test the hook from your project root, then commit the files and start a new `claude` session. The test should print `Blocked` and `exit: 2`:
   ```sh
   echo '{"tool_input":{"file_path":".env"}}' | .claude/hooks/block-env.sh; echo "exit: $?"
   ```

## Customize

- **Team rules:** edit the Rules section of `CLAUDE.md`. Keep rules short and specific; Claude follows them as instructions, but they aren't enforced.
- **Personal rules:** put them in `CLAUDE.local.md`, which stays on your machine.
- **Enforced limits:** edit `allow` and `deny` in `.claude/settings.json`. For example, `"Bash(git push *)"` under `deny` stops Claude from pushing.
- **Skills:** edit the text in a `SKILL.md` to change what it does. To add one, create `.claude/skills/<name>/SKILL.md` with a `name` and `description` at the top, then run it with `/<name>`.
- **Formatting:** change the file types or formatters in `.claude/hooks/format.sh`. It hides errors, so if files aren't being formatted, run the formatter yourself to see why.

The `.env` protection guards against accidents; it isn't a security boundary. A script that Claude runs can still read the file, so keep production secrets out of the project folder.

## Remove

1. Delete `.claude/hooks/block-env.sh`, `.claude/hooks/format.sh`, `.claude/skills/commit-msg/` and `.claude/skills/explain-for-client/`.
2. In `.claude/settings.json`, remove the `hooks` block and any permissions you don't want. Do this in the same change as step 1, or Claude Code will look for scripts that no longer exist. If the file held only kit settings, delete it.
3. Delete `CLAUDE.md`, or just the parts that came from the kit.
4. Commit, then start a new `claude` session.
