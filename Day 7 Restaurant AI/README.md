# Day 7 - Restaurant AI Workforce

A simple restaurant order assistant built with LangChain, LangGraph, Groq, and Pydantic.

## What it does

1. The customer describes an order in normal language.
2. The Sales step extracts the order details using the LLM.
3. Pydantic validates the order fields and menu item.
4. The system calculates the total using the menu prices.
5. The workflow pauses and asks the owner to approve or reject the order.
6. Only an approved order is saved to `data/orders.csv`.

## Project files

- `app.py` - command-line interaction with the customer and owner
- `graph.py` - Pydantic model and LangGraph workflow
- `tools.py` - Groq chat model, menu, and CSV save function
- `requirements.txt` - Python dependencies
- `.env.example` - environment-variable template

## Setup in VS Code

1. Open this folder in VS Code.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate it.

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to a new file named `.env`.
6. Add your own Groq API key in `.env`. Never upload the real key to GitHub.
7. Run the program:

   ```bash
   python app.py
   ```

## Test examples

Approved order:

```text
I'm Ravi, 2 eggless plum cakes for 24 Dec
```

When the owner is asked, enter `yes`. The approved order is saved in `data/orders.csv`.

Rejected order:

Use the same customer message and enter `no` at the approval prompt. The order should not be saved.

Invalid menu item:

```text
I want 3 donuts for Friday
```

The Pydantic model accepts only plum cake, chocolate cake, or cupcake, so the invalid item should fail validation before owner approval.

## Main concepts demonstrated

- **Chat model:** Groq-hosted language model used to understand the customer's message.
- **Structured output:** asks the model to return fields matching the Pydantic Order model.
- **Pydantic validation:** checks the order data, including allowed menu items and quantity of at least one.
- **LangGraph state:** carries the message, extracted order, approval result, and reply between nodes.
- **Human-in-the-loop:** `interrupt()` pauses the workflow for owner approval.
- **Conditional edges:** send approved orders to Operations and rejected orders to Decline.
- **Tool/function:** `save_order()` writes the approved order to CSV.

## Important note

This project uses `InMemorySaver`, so checkpoints are stored only while the Python process is running. It is suitable for this learning exercise, not durable production recovery. Use a persistent database checkpointer for a production deployment.
