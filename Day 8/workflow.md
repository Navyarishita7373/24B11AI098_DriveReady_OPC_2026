# Multi-Agent Workflow

1. Customer enters one message.
2. Supervisor task detection identifies FAQ, menu and/or booking work.
3. Supervisor hands off to one unfinished specialist.
4. Specialist returns its result in shared state.
5. Control returns to supervisor until all tasks are complete.
6. A six-step guard stops runaway hand-offs.
7. Finish node combines specialist answers.
8. If a booking was extracted, staff may save it as a pending request. It is never automatically confirmed.

```text
START -> SUPERVISOR -> FAQ AGENT ----|
                    -> MENU AGENT ---|-> SUPERVISOR -> FINISH -> END
                    -> BOOKING AGENT-|
```

Normal routing is deterministic and completion-rule based. Model-only routing is not enabled in the normal application.
