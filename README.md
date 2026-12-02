# TicketPilot — Week 1 Tool-Calling LLM

A beginner-friendly Python demo that gives Google's Gemini API two tools:

- `lookup_order_status(order_id)` — returns status, carrier, and tracking data.
- `lookup_customer(email)` — optionally looks up a customer (stretch goal).

The script prints the raw response, shows the model's tool call, executes the matching Python function, sends the result back to Gemini, and prints the final grounded answer.

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Create a free Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey), then put it in `.env`:

```dotenv
GEMINI_API_KEY=your_actual_key
GEMINI_MODEL=gemini-2.5-flash
```

Never commit `.env`. It is excluded in `.gitignore`.

## Run

```bash
python main.py
```

Press Enter to try the default known-order question, or enter any prompt. Examples:

- `What's the status of order A123?`
- `What's the status of order UNKNOWN?`
- `Look up maya@example.com and tell me her tier.`

## Tests

```bash
python -m unittest -v
```

## What is a tool call?

A tool call is a structured request emitted by an LLM. Gemini decides whether to call a declared Python function and supplies arguments according to the function schema. The application executes the real function, returns the result to Gemini, and Gemini uses that result to produce the final natural-language response. This prevents the model from guessing application data.

## Known order IDs

| ID | Status |
|---|---|
| A123 | Shipped |
| B456 | Processing |
| C789 | Delivered |
| D012 | Cancelled |
| E345 | Out for delivery |
