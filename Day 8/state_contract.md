# Shared State Contract

| Field | Type | Purpose |
|---|---|---|
| message | string | Original customer message |
| tasks | list[str] | Specialist tasks selected |
| completed | list[str] | Finished tasks |
| current_task | string | Next specialist |
| steps | int | Supervisor step counter |
| answers | list[str] | Specialist responses |
| booking | dict | Structured booking request |
| final_reply | string | Combined response |

State is temporary demo data. Do not add secrets, payment details or real personal information.
