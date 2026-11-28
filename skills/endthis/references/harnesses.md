# Closing the session, by harness

Your system prompt usually names the product you run in. Environment
variables confirm it; check the rows top to bottom and take the first match,
because a nested agent inherits its parent's variables (Codex started from
Claude Code still sees `CLAUDECODE`). When none matches, end with the report
and tell the user the session is safe to close.

| Harness | Signal | Close |
|---|---|---|
| BB | `BB_THREAD_ID` is set | `bb thread archive --self --json` as the very last command. It archives the thread with its child threads and hidden forks; check `bb thread list --parent-thread "$BB_THREAD_ID" --json` in step 1. The archived thread keeps running for about 30 seconds, and a BB worktree is removed a few minutes after its last thread is archived, so everything must be pushed first. After the command, write at most one line with the `archivedThreadIds` it reported. A thread that coordinates other threads (a manager or coordinator) would take every child with it: ask the user instead. |
| Codex | `CODEX_THREAD_ID` is set | No self-close command. Tell the user they can leave with `/quit` or start a new chat with `/new`. |
| Claude Code | `CLAUDECODE=1` | No self-close command. Tell the user they can leave with `/exit` or start fresh with `/clear`. |
| Cursor | the system prompt names Cursor | No self-close command. Tell the user the chat can be closed or archived from the chat list. |

A harness that adds a self-close or archive command belongs in this table:
its signal, its command, what it takes down with it, and how long the agent
keeps running afterwards.
