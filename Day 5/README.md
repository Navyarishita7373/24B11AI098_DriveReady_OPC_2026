# Day 5 – Restaurant AI Assistant with FAQ Search and Conversation Memory

## Project Overview

This project extends the restaurant AI assistant by adding a searchable FAQ knowledge base and conversation memory. Customers can ask questions about restaurant services and policies, such as delivery, payment methods, cancellations, vegetarian food, takeaway, pickup, discounts, allergens, and spice levels.

The AI assistant can use different tools to answer customer questions, check menu prices and opening hours, and save confirmed orders. It can also remember details shared earlier in the same conversation, such as a customer's name.

## Objectives

- Create a knowledge base containing restaurant FAQs and policies.
- Search the FAQ knowledge base to find information relevant to a customer's question.
- Build an AI agent that can choose and use the appropriate tools.
- Answer menu and price questions.
- Check restaurant opening hours.
- Save customer orders to Google Sheets after confirmation.
- Maintain conversation context using memory.
- Test the assistant with a set of sample questions.

## Technologies Used

- **Python** – Main programming language.
- **LangChain** – Used to create the AI agent and connect tools.
- **LangGraph** – Supports the agent workflow and conversation checkpointing.
- **Groq** – Provides the language model.
- **ChromaDB** – Stores and searches restaurant FAQ information.
- **Pydantic** – Validates order details.
- **Google Colab** – Notebook environment used for the project.
- **Google Sheets** – Stores confirmed restaurant orders.
- **gspread and Google authentication** – Connect the notebook to Google Sheets.
- **Pandas** – Reads the sample test questions.

## Restaurant Information

The sample menu contains:

| Food Item | Price |
|---|---:|
| Veg Biryani | ₹180 |
| Chicken Biryani | ₹250 |
| Paneer Butter Masala | ₹220 |
| Masala Dosa | ₹80 |
| Veg Fried Rice | ₹150 |

The FAQ knowledge base contains information about:

- Home delivery
- Payment methods
- Order cancellation
- Menu items
- Vegetarian and non-vegetarian food
- Allergens
- Spice levels
- Takeaway
- Discounts
- Store pickup

According to the sample FAQ information, the restaurant accepts UPI and cash payments. Delivery charges and service areas depend on the restaurant.

## Main Features

### 1. FAQ Knowledge Base

Restaurant questions and answers are stored in a ChromaDB collection. When a customer asks a policy-related question, the assistant searches the collection and retrieves relevant information.

### 2. AI Agent

The AI agent understands the customer's message and decides which tool is suitable for the request. It can use the price-checking, opening-hours, order-saving, and FAQ-search tools.

### 3. Menu Price Checking

The assistant checks the menu price and calculates the total amount based on the requested quantity. It does not treat an item outside the sample menu as available.

### 4. Opening Hours Checking

The assistant can look up the restaurant's timing information for a selected day. The notebook currently contains placeholder timing values, so actual opening and closing hours need to be updated before using this feature.

### 5. Order Management

The assistant collects the customer's name, food item, quantity, and requested date. Order details are validated, and the order is saved to the Restaurant Orders Google Sheet only after the customer confirms it.

### 6. Conversation Memory

The assistant uses conversation checkpointing to retain context within a conversation. For example, if a customer shares their name and later asks for it, the assistant can use the earlier message to respond.

### 7. English and Telugu Responses

The assistant is instructed to respond in English or Telugu based on the language used by the customer. Its responses are designed to be friendly and concise.

## How the System Works

1. The customer sends a message to the restaurant assistant.
2. The AI agent identifies what the customer wants.
3. For restaurant policy questions, it searches the FAQ knowledge base.
4. For food prices, it checks the menu and calculates the total.
5. For opening-hour questions, it checks the timing information.
6. For an order, it collects and validates the required details.
7. The assistant asks the customer to confirm the order before saving it.
8. After confirmation, the order is added to Google Sheets.
9. Conversation memory helps the assistant use information shared earlier in the same conversation.

## Testing

The notebook includes a small set of sample questions to check the assistant's responses. These cover:

- Whether home delivery is available
- Vegetarian food options
- Chicken biryani price
- Accepted payment methods
- Questions about items that are not on the menu

The test process compares the assistant's response with an expected keyword and reports whether each test passes or fails.

## Setup Requirements

Before running the notebook:

- Add the Groq API key securely to Google Colab secrets.
- Complete Google account authentication.
- Create or provide access to a Google spreadsheet named **Restaurant Orders**.
- Update the restaurant's opening hours with actual timings.
- Check the FAQ information and menu details to make sure they match the restaurant.
- Run the notebook's setup and data preparation steps before testing the assistant.

## Learning Outcomes

By completing this project, you learn how to store and retrieve information using ChromaDB, build an AI agent with LangChain, connect tools to an agent, maintain conversation context, validate order information, integrate Google Sheets, and test an AI assistant with sample questions.

## Conclusion

The Day 5 project develops the restaurant assistant into a more useful AI-powered system. It combines FAQ search, tool usage, menu and timing checks, order management, and conversation memory. These features help the assistant answer customer questions using stored restaurant information and handle basic restaurant tasks through a conversational interface.
