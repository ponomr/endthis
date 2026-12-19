# Closing the session, by harness

Your system prompt usually names the product you run in. Environment
variables confirm it; check the rows top to bottom and take the first match,
because a nested agent inherits its parent's variables (Codex started from
Claude Code still sees `CLAUDECODE`). When none matches, end with the report
and tell the user the session is safe to close.

| Harness | Signal | Close |
|---|---|---|
| BB | `BB_THREAD_ID` is set | Run the BB checks below. After reporting, run `bb thread archive --self --json` as the very last command. After the command, write at most one line with the `archivedThreadIds` it reported. A thread that coordinates other threads would take every child with it: ask the user instead. |
| Codex | `CODEX_THREAD_ID` is set | No self-close command. Tell the user they can leave with `/quit` or start a new chat with `/new`. |
| Claude Code | `CLAUDECODE=1` | No self-close command. Tell the user they can leave with `/exit` or start fresh with `/clear`. |
| Cursor | the system prompt names Cursor | No self-close command. Tell the user the chat can be closed or archived from the chat list. |

A harness that adds a self-close or archive command belongs in this table:
its signal, its command, what it takes down with it, and how long the agent
keeps running afterwards.

## BB checks before archiving

Archiving includes descendant threads and hidden forks. A worktree can be
removed after its last thread is archived. In step 1 and again after saving,
list the threads within the archive scope. Use
`bb thread list --parent-thread <id> --include-hidden --json`, page with
`--offset` as needed, and repeat for each child. If the list is unavailable or
incomplete, keep the thread open.

Apply the step 1 stop conditions to any work still running or newly found.
Apply the step 4 preservation checks to every worktree that archiving could
remove, including worktrees used by descendants.
