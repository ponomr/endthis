# endthis

English | [Русский](README.ru.md)

When an agent session ends, its results tend to stay in the chat: why a
decision was made, what was tried and failed, what is left to do. The next
session starts from scratch and repeats the same investigation.

endthis is a skill that closes out an AI agent session properly. When you say
"wrap up", the agent:

1. **Settles open work**: checks `git status`, unpushed commits, the pull
   request and its checks, and running background jobs; commits and pushes
   this session's work to a task branch.
2. **Harvests the session**: lists decisions, findings, dead ends and deferred
   work, keeps only what a future agent could not recover from the code, docs
   and git history, and re-checks every claim against the current state.
3. **Saves each item in its one home**: repo docs, the issue tracker, a
   handoff note, your knowledge base. It updates existing pages rather than
   adding duplicates, and writes nothing when nothing qualifies.
4. **Verifies, reports and closes**: checks that work will survive closure,
   sends a short report and archives the session where supported. If it
   cannot verify the safety of closing, it reports the blocker and keeps
   the session open.

It works in Claude Code, Codex and Cursor, and adapts to each project's own
rules (see [Customize](#customize)).

## Install

### Claude Code

```sh
claude plugin marketplace add ponomr/endthis
claude plugin install endthis@endthis
```

Run it with `/endthis:endthis`, or just say "wrap up".

### Codex

```sh
codex plugin marketplace add ponomr/endthis
codex plugin add endthis@endthis
```

Run it by choosing `endthis` from `$` or `/skills`, or just say "wrap up".
Restart Codex if the skill does not appear.

### Cursor

The repository is a Cursor plugin marketplace (`.cursor-plugin/`). Import it
from **Dashboard → Plugins & MCPs → Add Marketplace → Import from Repo**, then
install `endthis` from **Customize**. To test locally, copy the repository to
`~/.cursor/plugins/local/endthis` and reload the window. Run it with
`/endthis` in Agent chat.

### As a plain skill

Copy `skills/endthis` into the skills folder of your agent:
`~/.claude/skills/` for Claude Code; `~/.agents/skills/` for Codex and Cursor.
The skill is then called `/endthis` (Claude Code, Cursor) or `$endthis`
(Codex). Install it in one place per agent: Cursor also reads
`~/.claude/skills/`, so a second copy shows up twice there.

## Customize

The skill follows the instruction files it finds (`AGENTS.md`, `CLAUDE.md`,
`.cursor/rules/`, `CONTRIBUTING.md`, your global instructions). To change
where things go, add a section like this to one of them:

```markdown
## Session close-out

- Deferred work: Linear project ENG, via the Linear MCP.
- Handoffs: `notes/handoffs/`.
- Knowledge base: `~/notes`; follow `~/notes/SCHEMA.md`.
- Agents may commit and push to task branches; merging needs my approval.
```

Without such a section it uses these defaults: lessons go to the repo's
`docs/`, `AGENTS.md` or `CLAUDE.md`; deferred work goes to GitHub issues
through `gh`, or to a handoff; handoffs go to
`docs/handoffs/YYYY-MM-DD-<branch>.md`. It proposes changes to global
instruction files as exact text and writes them only after you approve.

## Closing the session

Each harness has its own close step, listed in
[`skills/endthis/references/harnesses.md`](skills/endthis/references/harnesses.md).
In BB the skill archives the thread, together with its child threads.
Claude Code, Codex and Cursor have no command an agent can use to close its
own session, so the skill ends with the report and the command you can use.

## Development

The skill lives in `skills/endthis/`; each agent has its own manifests
(`.claude-plugin/`, `.codex-plugin/` with `.agents/plugins/`, `.cursor-plugin/`).
A release bumps `version` in all three `plugin.json` files. `python3 scripts/check.py`
checks that names, versions and skill links agree; CI runs it on every pull
request.

## License

MIT
