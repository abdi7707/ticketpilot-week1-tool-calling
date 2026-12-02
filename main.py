import os
from typing import Callable, Any

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import lookup_order_status, lookup_customer


load_dotenv()


TOOLS: dict[str, Callable[..., dict[str, Any]]] = {
    "lookup_order_status": lookup_order_status,
    "lookup_customer": lookup_customer,
}


ORDER_TOOL = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current shipping status of an order by its exact order ID.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "order_id": types.Schema(
                type="STRING",
                description="The order ID, for example A123.",
            )
        },
        required=["order_id"],
    ),
)

CUSTOMER_TOOL = types.FunctionDeclaration(
    name="lookup_customer",
    description="Look up customer details by an exact email address.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "email": types.Schema(
                type="STRING",
                description="The customer's email address.",
            )
        },
        required=["email"],
    ),
)


def run_agent(user_message: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Copy .env.example to .env and add your key.")

    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    contents: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=user_message)])
    ]

    config = types.GenerateContentConfig(
        tools=[types.Tool(function_declarations=[ORDER_TOOL, CUSTOMER_TOOL])],
    )

    for turn in range(5):
        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=config,
        )

        print(f"\n--- Raw model response (turn {turn + 1}) ---")
        print(response)

        function_calls = response.function_calls or []
        if not function_calls:
            if response.text:
                return response.text
            return "The model did not return a final text answer."

        candidate = response.candidates[0]
        contents.append(candidate.content)

        for call in function_calls:
            tool = TOOLS.get(call.name)
            if tool is None:
                result = {"found": False, "message": f"Unknown tool: {call.name}"}
            else:
                result = tool(**dict(call.args))

            print(f"\nTool call: {call.name}({dict(call.args)})")
            print(f"Tool result: {result}")

            contents.append(
                types.Content(
                    role="tool",
                    parts=[
                        types.Part.from_function_response(
                            name=call.name,
                            response=result,
                        )
                    ],
                )
            )

    return "The tool-calling loop reached its maximum number of turns."


if __name__ == "__main__":
    message = input("Ask about an order or customer (or press Enter): ").strip()
    if not message:
        message = "What's the status of order A123?"

    try:
        answer = run_agent(message)
        print("\n--- Final answer ---")
        print(answer)
    except Exception as error:
        print(f"Error: {error}")
