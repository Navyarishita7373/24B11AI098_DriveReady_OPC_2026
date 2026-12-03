# Day 4 – Restaurant Order Assistant Using an AI Agent

## Project Overview

This project builds a simple AI-powered restaurant order assistant. Customers can chat with the assistant to ask about menu prices, check the restaurant's opening hours, and place food orders.

The assistant uses an AI agent that can decide when to use specific tools. Confirmed orders are stored in a Google Sheet so that the restaurant can maintain a record of customer orders.

## Objectives

- Build a conversational restaurant assistant.
- Answer questions about menu prices using the restaurant's menu.
- Check opening hours for a requested day.
- Collect the details required to place an order.
- Ask for confirmation before saving an order.
- Store confirmed orders in Google Sheets.
- Maintain conversation history so the assistant can respond in context.

## Technologies Used

- **Python** – Main programming language.
- **LangChain** – Used to create the AI agent and connect it with tools.
- **Groq** – Provides the language model used by the assistant.
- **Pydantic** – Validates the details collected for an order.
- **Google Colab** – Environment used to run the notebook.
- **Google Sheets** – Stores confirmed restaurant orders.
- **gspread and Google authentication** – Connect the notebook to Google Sheets.

## Restaurant Menu

The sample restaurant menu contains the following items:

| Food Item | Price |
|---|---:|
| Veg Biryani | ₹180 |
| Chicken Biryani | ₹250 |
| Paneer Butter Masala | ₹220 |
| Masala Dosa | ₹80 |
| Veg Fried Rice | ₹150 |

These are sample menu items and prices used in the project.

## Main AI Agent Tools

### 1. Price Checking

The price-checking tool finds the price of a menu item and calculates the total for the requested quantity. If an item is not available on the menu, the assistant can tell the customer which items are available.

### 2. Opening Hours Checking

The opening-hours tool checks the restaurant's timing information for a given day. The restaurant's actual opening hours must be entered in the configuration before using this feature.

### 3. Order Saving

The order-saving tool records a customer's order in Google Sheets. It checks that the required details are valid before saving the order.

The order information includes:
- Customer name
- Food item
- Quantity
- Order date
- Total amount

## How the Assistant Works

1. A customer sends a message to the restaurant assistant.
2. The AI agent understands the customer's request.
3. If the customer asks for a price, the agent uses the price-checking tool.
4. If the customer asks about opening hours, the agent uses the opening-hours tool.
5. If the customer wants to place an order, the agent collects the customer's name, food item, quantity, and order date.
6. The assistant asks the customer to confirm the order.
7. After confirmation, the order-saving tool validates the details and adds the order to Google Sheets.
8. The assistant tells the customer that the order has been saved and shares the order total.

## Order Storage

A Google spreadsheet named **Restaurant Orders** is created to store the orders. It contains these columns:

| Column | Description |
|---|---|
| name | Customer's name |
| item | Ordered food item |
| qty | Number of items |
| date | Requested order date |
| total | Total order amount |

## Example Activities

The notebook demonstrates two main activities:

- A customer asks whether the restaurant is open on Sunday and asks for the price of two chicken biryanis. The assistant uses its tools to respond with the available timing information and a total price of ₹500.
- A customer named Ravi requests two veg biryanis for 30 November. The assistant first asks for confirmation and, in the demonstrated conversation, later confirms the order with a total of ₹360.

## Important Configuration

Before using the assistant for real restaurant orders:

- Add the Groq API key securely in the Google Colab secrets.
- Complete Google account authentication and allow access to Google Sheets.
- Set the correct opening hours for every day. The notebook currently contains placeholder timing values, so these must be replaced with the restaurant's actual timings.
- Check that the Google spreadsheet is created and accessible.
- Use the order confirmation step before saving any customer order.

## Learning Outcomes

By completing this project, you learn how an AI agent can use tools to perform tasks instead of only generating text. You also learn how to validate structured information, maintain conversation history, connect an application to Google Sheets, and design a basic conversational ordering workflow.

## Conclusion

The Day 4 project demonstrates a basic restaurant order assistant powered by an AI agent. It can respond to customer questions, use tools to check prices and opening hours, collect order details, and save confirmed orders in Google Sheets. This provides a foundation for building more advanced AI-powered restaurant applications.
