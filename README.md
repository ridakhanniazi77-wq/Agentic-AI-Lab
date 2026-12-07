# AI Tool-Calling Project

## Project Overview

This project demonstrates how an AI model can use a Python function to retrieve product prices from a local JSON file.

The AI model can request the `lookup_price()` function when a user asks about a product's price.

## Technologies Used

- Python
- OpenAI Python Library
- JSON
- python-dotenv

## Project Files

- `main.py` – Contains the product lookup function and AI tool-calling logic.
- `products.json` – Stores product names and their prices.
- `requirements.txt` – Lists the required Python packages.
- `.env` – Stores the API key securely.
- `.gitignore` – Prevents sensitive and unnecessary files from being uploaded.

## How the Tool-Use Loop Works

1. **User Input:** The user asks a question, such as "What is the price of a laptop?"
2. **AI Decision:** The AI model receives the question and the available tool description.
3. **Function Call:** If the model decides it needs the product price, it requests the `lookup_price` function with the product name.
4. **Function Execution:** Python executes the function and searches the local `products.json` file.
5. **Tool Result:** The function returns the product price or "Product not found".
6. **AI Response:** Python sends the result back to the AI model, which generates a response for the user.

## Example Product Data

The `products.json` file contains:

- Laptop: 150000
- Mouse: 2500
- Keyboard: 5000
- Monitor: 35000
- Headphones: 4500

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Add an authorized API key to the `.env` file:

```text
OPENAI_API_KEY=your_api_key_here
```

Run the project:

```bash
python main.py
```

## Expected Example

**User:** What is the price of a laptop?

**AI:** The price of a laptop is 150000.

## Security

The API key is stored in the `.env` file and should never be uploaded to GitHub.