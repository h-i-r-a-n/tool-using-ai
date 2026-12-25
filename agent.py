import json
from pathlib import Path

from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash"
PRODUCTS_FILE = Path(__file__).with_name("products.json")


# 1. The tool: an ordinary Python function
def get_price(product_name):
    products = json.loads(PRODUCTS_FILE.read_text())
    name = product_name.strip().lower()
    if name in products:
        return {"product": name, "price_inr": products[name]}
    return {"error": f"'{name}' not found", "available": list(products)}


# 2. The description of the tool that the AI reads
price_tool = types.FunctionDeclaration(
    name="get_price",
    description="Look up the price of a product in the shop's local file.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "product_name": {"type": "string", "description": "e.g. 'keyboard'"}
        },
        "required": ["product_name"],
    },
)


def main():
    client = genai.Client()  # reads GEMINI_API_KEY from the environment
    config = types.GenerateContentConfig(tools=[types.Tool(function_declarations=[price_tool])])

    question = input("Ask about a product: ")
    history = [types.Content(role="user", parts=[types.Part(text=question)])]

    # 3. The tool-use loop (capped at 5 rounds so it can't run forever)
    for _ in range(5):
        response = client.models.generate_content(model=MODEL, contents=history, config=config)

        if not response.function_calls:  # no tool needed: this is the answer
            print("\nAI:", response.text)
            return

        history.append(response.candidates[0].content)  # remember what the AI asked for
        results = []
        for call in response.function_calls:
            print(f"[AI wants] {call.name}({call.args})")
            if call.name == "get_price":
                result = get_price(**call.args)
            else:
                result = {"error": "unknown tool"}
            print(f"[We return] {result}")
            results.append(types.Part(function_response=types.FunctionResponse(
                id=call.id, name=call.name, response=result)))
        history.append(types.Content(role="user", parts=results))

    print("Stopped: too many tool calls.")


if __name__ == "__main__":
    main()
