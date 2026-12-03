# Day 3 -- Building a Restaurant AI Assistant

## Overview

This project is a beginner-friendly restaurant AI assistant built using
Python, LangChain and Groq. It shows how an AI model can answer customer
questions using restaurant instructions and menu information.

The notebook also demonstrates how to maintain conversation history,
check the assistant's answers with test questions, and create a basic AI
agent.

## Objectives

-   Connect a Python application to a Groq-hosted chat model.
-   Send a question to an AI model and receive its response.
-   Give the AI a clear role, business facts, rules and response format.
-   Build a conversation chain using LangChain.
-   Maintain previous messages so the assistant can use conversation
    context.
-   Test the assistant's answers against expected information.
-   Create a basic LangChain agent.

## Technologies Used

-   Python
-   Google Colab
-   LangChain
-   LangChain-Groq
-   Groq chat model
-   CSV for storing test questions and expected answers

## Restaurant Information Used

The assistant is provided with the following sample menu:

  Menu item                 Price
  ---------------------- --------
  Veg biryani              Rs 180
  Chicken biryani          Rs 250
  Paneer butter masala     Rs 220
  Masala dosa               Rs 80
  Veg fried rice           Rs 150

These menu details are sample information used by the notebook.

## Main Parts of the Notebook

### 1. Installing the required libraries

The notebook prepares the environment by installing LangChain and its
Groq integration.

### 2. Connecting to the Groq model

The notebook retrieves the Groq API key from Google Colab Secrets and
uses it to configure the chat model. The API key is kept outside the
notebook code instead of being written directly into it.

### 3. Making the first model request

A simple greeting is sent to the model. The notebook displays the text
returned by the AI.

### 4. Creating the restaurant assistant

A system prompt gives the assistant its role, menu facts, rules and
response format. LangChain combines the prompt, conversation history and
customer question before sending them to the model.

The assistant is instructed to: - Help customers choose food from the
menu. - Provide the listed prices accurately. - Calculate order totals
carefully. - Avoid inventing menu items or prices. - Say when an item is
not available. - Avoid promising delivery times. - Ask for details
before confirming an order. - Keep replies short, friendly and simple. -
Reply in English or Telugu to match the customer.

### 5. Maintaining conversation history

The notebook stores customer questions and AI replies in a conversation
history. This allows later questions to use earlier parts of the same
conversation.

### 6. Testing the assistant

A CSV file contains ten customer questions and the information expected
in each answer. The testing process sends each question to the
assistant, checks whether the expected text appears in the response, and
displays a pass or fail result.

These checks are simple keyword-based tests. A passing result confirms
that the expected text was found; it does not guarantee that the entire
answer is correct.

### 7. Creating a basic AI agent

The final section uses LangChain's agent creation feature with the
configured model and restaurant system prompt. It sends a customer
question to the agent and displays the agent's response.

The notebook creates the agent with an empty tools list, so this example
does not demonstrate an agent using external tools yet.

## Overall Workflow

1.  Prepare the Python environment.
2.  Connect to the Groq chat model.
3.  Send a test question to the model.
4.  Set the restaurant assistant's role, facts, rules and response
    format.
5.  Connect the prompt, model and text output handling into a chain.
6.  Store conversation messages as history.
7.  Test the assistant with sample customer questions.
8.  Create and run a basic LangChain agent.

## Learning Outcomes

After completing this notebook, you should understand:

-   How a Python application connects to a chat model through Groq.
-   How LangChain helps connect prompts and models.
-   Why a clear system prompt is important.
-   How conversation history provides context to later questions.
-   How CSV-based tests can check expected information in AI responses.
-   How to create and run a basic LangChain agent.

## Important Note

This is a learning project using a sample restaurant menu. It does not
connect to a live restaurant database, accept or confirm real orders,
check real-time stock, or send customer messages. The agent in this
notebook has no tools connected.
