# Day 6 – Restaurant AI Multi-Agent System

## Project Overview

This project builds a restaurant assistant using an AI-based multi-agent workflow. Instead of sending every customer message to the same assistant, the system first identifies the customer's intent and then routes the message to the appropriate agent.

The system has separate agents for restaurant questions and food orders. It can answer questions about restaurant policies, search a FAQ knowledge base, check menu prices, provide timing information, and collect details for confirmed orders.

## Objectives

- Identify the intent behind a customer's message.
- Separate food-order requests from frequently asked questions and general messages.
- Build individual agents for FAQ handling and order handling.
- Search restaurant information stored in a FAQ knowledge base.
- Check food prices and calculate order totals.
- Check the restaurant's timing information.
- Collect and validate the details required for an order.
- Save confirmed orders in Google Sheets.
- Use a workflow graph to control how customer messages are processed.

## Technologies Used

- **Python** – Main programming language.
- **LangChain** – Used to create the language-model agents and tools.
- **LangGraph** – Manages the workflow, nodes, and conditional routing.
- **Groq** – Provides the language model.
- **Pydantic** – Defines and validates the intent classification result.
- **ChromaDB** – Stores and searches restaurant FAQ information.
- **Google Colab** – Notebook environment used to run the project.
- **Google Sheets** – Stores confirmed customer orders.

## Restaurant Menu

The sample restaurant menu contains the following items:

| Food Item | Price |
|---|---:|
| Veg Biryani | ₹180 |
| Chicken Biryani | ₹250 |
| Paneer Butter Masala | ₹220 |
| Masala Dosa | ₹80 |
| Veg Fried Rice | ₹150 |

## Main Components

### 1. Intent Classification

The first step is to understand what the customer wants. The classifier places each message into one of three categories:

- **Order** – The customer wants to order food.
- **FAQ** – The customer asks about menu items, prices, timings, or restaurant policies.
- **Other** – The customer sends a greeting or an unrelated message.

### 2. Restaurant FAQ Knowledge Base

Frequently asked questions and restaurant information are stored in ChromaDB. The information covers delivery, payment methods, cancellations, menu items, vegetarian and non-vegetarian options, allergens, spice levels, takeaway, discounts, and pickup.

When a customer asks a policy-related question, the FAQ search tool retrieves relevant information from this knowledge base.

### 3. FAQ Agent

The FAQ agent handles questions about the restaurant. It can use the FAQ search tool, menu price tool, and opening-hours tool. It is instructed not to guess prices, timings, or policies. If the required information is not available, it should tell the customer that it will check with the owner.

### 4. Order Agent

The order agent handles food-order requests. It collects the customer's name, food item, quantity, and requested date. It checks the menu and calculates the total amount.

The agent must receive all required details and customer confirmation before saving an order.

### 5. Menu Price Tool

This tool checks whether a requested food item is available on the sample menu and calculates the total price for the requested quantity. It informs the customer if an item is not listed.

### 6. Opening-Hours Tool

This tool checks the timing information for the requested day. In this notebook, the timing entries ask customers to confirm the actual timings with the restaurant. They should be updated with real opening hours before practical use.

### 7. Order-Saving Tool

After the customer confirms an order, this tool checks that the food item is on the menu and that the quantity is at least one. It calculates the total and saves the order details to Google Sheets.

The saved information includes the customer's name, food item, quantity, requested date, and total amount.

### 8. General Response

If the message is a greeting or does not match an order or FAQ request, the system gives a welcome message and explains the types of restaurant help it can provide.

## Workflow

1. The customer sends a message.
2. The intent classifier identifies whether it is an order, FAQ, or other message.
3. LangGraph uses conditional routing to send the message to the correct workflow.
4. FAQ messages are handled by the FAQ agent.
5. Order messages are handled by the order agent.
6. Other messages receive a general welcome response.
7. The selected agent uses the required tools to complete the task.
8. For orders, the assistant collects the required details and asks for confirmation before saving.
9. The final response is returned to the customer.

## Testing

The notebook includes sample customer messages to test different routes and features, including:

- Asking whether home delivery is available.
- Requesting two veg biryanis for the next day.
- Sending a greeting.
- Asking whether the food contains nuts.

These examples help check whether the system classifies messages and routes them to the appropriate workflow.

## Setup Requirements

Before running the notebook:

- Add the Groq API key securely to Google Colab Secrets.
- Complete the required package installations.
- Ensure the FAQ knowledge base is populated.
- Set up Google Sheets access and the worksheet used for storing orders.
- Update the restaurant's actual opening hours and verify the FAQ information.
- Run the notebook setup and initialization steps before testing the workflow.

## Learning Outcomes

By completing this project, you learn how to classify customer intent, create tools for an AI agent, build separate agents for different tasks, store and retrieve FAQ information with ChromaDB, and manage a conditional workflow using LangGraph. You also learn how to connect an order workflow to Google Sheets and test different customer request types.

## Conclusion

The Day 6 project develops the restaurant assistant into a multi-agent system. It first identifies the customer's intent and then directs the request to the FAQ agent, order agent, or general response. By separating responsibilities and connecting the agents to useful tools, the system provides a structured way to answer restaurant questions and handle food orders.
