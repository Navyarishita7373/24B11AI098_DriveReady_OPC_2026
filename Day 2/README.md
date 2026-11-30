# Restaurant Management AI Chatbot

## Overview

This project is a simple AI-powered restaurant chatbot. It uses a large
language model (LLM) to answer customer questions and provide
information about the restaurant's menu.

The chatbot allows customers to ask questions, explore menu items, ask
about prices, and have a conversation with the assistant.

## Tools and Technologies

-   Google Colab -- environment used to run the application.
-   Python -- programming language used to build the chatbot.
-   Groq -- platform used to access the language model.
-   Groq API key -- used to authenticate the application.
-   `openai/gpt-oss-120b` -- model used for the Groq chat requests.
-   `langchain_groq` -- integration used in the initial LLM connection.

## Main Features

### 1. LLM Connection

Connects the Python application to a language model through the Groq
API.

### 2. Restaurant System Prompt

Defines the assistant's role, restaurant information, rules, and
response format.

The assistant is expected to: - Help customers with restaurant-related
questions. - Respond politely and in a friendly tone. - Use the provided
menu information. - Avoid inventing menu items, prices, opening hours,
or delivery times. - Say when requested information is not available.

### 3. Restaurant Menu

Uses a Python dictionary to represent menu items and their sample
prices. The sample menu should be replaced with the restaurant's actual
approved menu before real-world use.

### 4. Price Calculation

Calculates the total price of an item based on its menu price and
requested quantity. The quantity defaults to one when it is not
specified.

### 5. Logging Decorator

Uses a decorator to display when the price-calculation function is
called and what value it returns.

### 6. Conversation History

Stores customer and assistant messages so the model can use earlier
messages when responding to follow-up questions.

### 7. Interactive Chatbot

Provides an interactive chat experience. Customers can continue asking
questions until they enter `bye`, `exit`, or `quit`.

## Example Customer Interaction

A customer can ask whether vegetarian food is available, ask about a
menu item, choose an item, specify a quantity, and ask for the total
price.

The chatbot responds using the menu information provided to it. Any
order confirmation in this practice application is only a demonstration;
it does not send an order to a real restaurant or payment system.

## Important Notes

-   Keep the Groq API key in Google Colab Secrets. Do not write the key
    directly in the notebook or publish it.
-   The sample menu and prices are for learning purposes.
-   The chatbot should not claim that a real order has been placed
    unless a real ordering system has been connected and has confirmed
    it.
-   Check the chatbot's responses, especially when handling prices,
    availability, and customer orders.
-   A new Colab runtime may require the setup and initialization cells
    to be run again.

## Learning Outcomes

-   Connect a Python application to an LLM using an API.
-   Create a system prompt with a role, facts, rules, and response
    format.
-   Use Python dictionaries to store menu information.
-   Create functions to calculate prices.
-   Use decorators to add logging.
-   Maintain conversation history.
-   Build an interactive chatbot using Python.
