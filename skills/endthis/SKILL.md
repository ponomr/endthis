---
name: endthis
description: Close out an agent session — settle open work, save its durable results where the project keeps them, then end or archive the session. Use for `/endthis` or when the user ends a session ("wrap up", "we're done, close it", "save what matters and end", «завершай сессию», «архивируй тред»).
---

# endthis

A close-out has four steps: settle, harvest, save, report and close. The run
ends with the session closed or archived, or with one question to the user and
the session left open.

Reply in the user's language. Typical closing phrases, by kind:

- plain close: "wrap up", "close this out", "end the session", «завершай
  сессию», «архивируй тред», «закрывай»;
- conditional close: "if that's everything, end it", «если это всё,
  завершай»;
- close with a save: "save this to the docs and close", "write a handoff and
  end", "put the next steps in issues and close";
- close with remaining work: "finish what's left and close", "merge it and
  wrap up";
- pause: "let's stop here, I'll continue later". Same run; the handoff in
  step 3 carries the work forward.

Extra words in the phrase (a handoff, docs, issues, a merge) are part of the
request: carry each out in its matching step.

## 0. Learn the house rules

Read the instruction files that apply to this session: `AGENTS.md`,
`CLAUDE.md`, `.cursor/rules/`, `CONTRIBUTING.md`, the user's global
instructions. They own where knowledge goes, how commits and merges happen,
and which tracker holds work. A section named "Session close-out" (or any
equivalent) overrides the defaults below. Everything below is the default for
a project that says nothing.

Done when you know, for this project: the commit and merge rules, the tracker,
the handoff location, and any knowledge base the user keeps.

## 1. Settle open work

Take stock before saving anything:

- the session's own open items: unanswered questions, promised steps,
  background jobs and subagents (name each with its log or output path);
- each repository the session touched: `git status`, unpushed commits, the
  branch's pull request and its checks (`gh pr view --json
  state,statusCheckRollup` when GitHub CLI is available).

For hosts that archive threads or remove workspaces, check the closure scope
in [references/harnesses.md](references/harnesses.md) during this step.

Then:

- Uncommitted work of this session is committed to a task branch (create
  one when you are on the default branch) and pushed when a remote exists.
  Worktrees, containers and cloud sandboxes may be deleted with the session,
  so work there needs a recoverable copy outside that workspace. Where the
  house rules keep agents from committing, list the files for the user instead.
- Commit only files this session changed; the user's own uncommitted edits
  stay as they are and are named in the report.
- Merging happens when the user's phrase asked for it ("merge it") and the
  house rules allow it, with checks green.
- Work the phrase told you to finish ("finish what's left") is finished
  within the permissions you already hold.
- Stop here on any of: a conditional close with real open work, a background
  job or subagent still running, a step that needs the user. List what is
  open and give one sentence with the exact reply that continues ("close it
  as is" or that step's own reply). Leave the session open.

Done when every item is finished, pushed, or named as remaining work for
steps 2–3.

## 2. Harvest the session

Go through the whole conversation and list candidate items: decisions (with
the reason and who decided), verified results, findings, dead ends (what was
tried and why it failed), the user's general rules or preferences, deferred
work, and the paths, branches, pull requests and issues needed to find all of
it. Memory notes are hints for this list, not evidence.

Keep an item only when it passes the **durable bar**: a future agent reading
the final code, repo docs, git history, pull requests and the knowledge base
would still repeat the mistake or redo substantial investigation without it.
Effort, completion and diff size do not qualify an item. Routine work that its
artifacts already explain is dropped.

**Ground** every kept claim before writing it: read the defining file or run
the check at the current state. Cite a pull request or issue over a bare SHA;
unmerged work is written as pending. A claim you cannot verify is attributed
("per this session's output") or marked unverified.

Done when each kept item has its evidence and each dropped one a reason.

## 3. Save each item in its one home

One home per fact: before creating a page, search for the existing one and
**update** it. A fact that changed is replaced with a note of what it
replaced, never silently. Default homes:

| Item | Home |
|---|---|
| How the project works, a repo-specific lesson or gotcha | the repository: README, `AGENTS.md`/`CLAUDE.md` for agent-facing gotchas, `docs/` for the rest; committed on the step 1 branch |
| A solved non-obvious problem | the project's learnings folder if it has one (for example `docs/solutions/`), else the nearest `docs/` page |
| Deferred work | the project's tracker: search for duplicates first. GitHub: `gh issue list --search …`, then `gh issue create`. Without a reachable tracker, the "Next steps" of a handoff (next row), written for this alone if need be |
| Unfinished work someone will continue | a handoff in the project's handoff location; default `docs/handoffs/YYYY-MM-DD-<branch>.md` with goal, state, next steps, open questions and links, committed on the step 1 branch |
| A fact or decision in the user's knowledge base (wiki, vault, notes) | the page the base's own schema names, written by that schema |
| The user's general rule or preference | the agent memory the user controls, through its own tool; a change to a global instruction file is proposed as exact text and written only after the user approves it |

Every entry carries its source link: pull request, commit, issue or handoff.
Personal data the user has not put in scope, secrets, tokens and passwords
stay out of every home. Opening issues or writing to shared or public places
follows the house rules; when they are silent and the phrase did not ask for
it, list the item in the report and offer it.

When no item passed the durable bar, write nothing and say why.

Done when every kept item sits in its home and is linked from the page a
future agent will read first (handoff, README or card).

## 4. Verify, report and close

After saving, commit and push any additional session changes under the
project's rules. Verify that the results are recoverable before closing a
session that can remove its workspace. Recheck the affected workspaces for
ongoing merges or rebases and staged, unstaged or untracked work. Include
known local-only artifacts and work belonging to other people or sessions.
Verify pushed commits against freshly fetched remote refs. For a squash
merge with a deleted branch, verify that the merged result contains the
needed changes. If using another approved destination, verify the copy there.

Apply the host-specific checks in [references/harnesses.md](references/harnesses.md).
Distinguish verified results, known problems and incomplete checks. If work
could be lost and you cannot verify its recovery, report the blocker and
leave the session open, even when asked to close as-is.

Send the report first, short:

- what was saved and where, as links;
- what remains, with issue or task references;
- what was not saved and why, in one line.

Then close the session as the last action of the turn. Archiving or closing
can stop the agent within seconds, so nothing important comes after it.
A harness without a self-close command ends with the
report and one line telling the user the session is safe to close.
