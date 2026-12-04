# Agent Role Cards

## Supervisor
Selects specialist tasks, tracks completed work, coordinates hand-offs and stops after the six-step safety limit.

## FAQ Agent
Retrieves relevant local FAQ content through ChromaDB and answers only from that context. Unknown details must be referred to staff.

## Menu Agent
Answers using the fixed sample menu and prices. It must not invent dishes, discounts or prices.

## Booking Agent
Uses Gemini structured output and Pydantic to extract name, guest count, requested date, time and optional notes. It cannot check live availability or confirm a table.

## Staff Review
A staff member chooses whether to save the extracted request as pending. The terminal yes/no prompt is not authentication.
