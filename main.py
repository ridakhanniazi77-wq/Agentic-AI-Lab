import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


# Function that reads product prices from the local JSON file
def lookup_price(product_name):
    with open("products.json", "r") as file:
        products = json.load(file)

    product_name = product_name.lower()

    if product_name in products:
        return products[product_name]
    else:
        return "Product not found"


# Tell the AI model which function it can call
tools = [
    {
        "type": "function",
        "name": "lookup_price",
        "description": "Find the price of a product in the local products file.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": "Name of the product"
                }
            },
            "required": ["product_name"],
            "additionalProperties": False
        },
        "strict": True
    }
]


def main():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("API key is not configured yet.")
        print("The tool-calling code is prepared.")
        return

    client = OpenAI(api_key=api_key)

    question = input("Ask about a product price: ")

    input_messages = [
        {"role": "user", "content": question}
    ]

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=input_messages,
        tools=tools
    )

    # Check whether the AI requested our function
    for item in response.output:

        if item.type == "function_call":

            if item.name == "lookup_price":

                arguments = json.loads(item.arguments)

                result = lookup_price(arguments["product_name"])

                # Send the function result back to the AI
                input_messages += response.output

                input_messages.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": str(result)
                })

                final_response = client.responses.create(
                    model="gpt-4.1-mini",
                    input=input_messages,
                    tools=tools
                )

                print("\nAI Response:")
                print(final_response.output_text)
                return

    print(response.output_text)


if __name__ == "__main__":
    main()