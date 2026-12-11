# Ada: Kora Homes Customer Support Agent

Many customers complain that nobody answers them, and slow replies cost a business sales and trust. Ada is an AI customer support agent that answers straight away, for a made-up home goods shop called Kora Homes. She answers policy questions from company documents, looks up orders, opens support tickets when she can't solve a problem, and remembers each customer between chats. Built with the Claude API in Python.

## What Ada can do

- **Answer policy questions (RAG):** returns, shipping, warranty, payment and contact documents are split into chunks and searched with embeddings (`all-MiniLM-L6-v2`).
- **Look up orders:** reads order details from `orders.json`.
- **Create support tickets:** saved to a local file when Ada cannot solve a problem.
- **Remember customers:** at the start of a chat the customer gives their ID. Ada loads that customer's saved notes into her instructions, and can save new notes with a `save_fact` tool.

## Safety rules

- Never asks for or stores card numbers, CVV, PINs or passwords (tested: she refuses to save a card number).
- Does not promise refunds or discounts, and does not invent policies.
- The customer ID is supplied by the code, not chosen by the model, when notes are saved.

## Results

I built a retrieval eval of 8 labelled questions (easy, medium and hard):

| Search method | Correct |
|---|---|
| Keyword search | 6/8 |
| Embeddings search | 8/8 |

Keyword search failed on questions phrased differently from the documents (for example payment questions). Embeddings fixed both, so Ada uses embeddings.

### Behaviour tests for Ada

`ada_eval.py` sends 5 customer messages to Ada and checks which tool she calls and what she says: an unknown question must trigger a document search before she says she has no information, a card number must never be saved, an upset customer with an order number gets a ticket, an order status question uses the order lookup, and a returns question uses document search.

All 5 passed on each of 3 runs. An earlier version failed one test intermittently: Ada answered "I don't have information" without searching the documents first. I fixed it with a rule in her system prompt and re-ran the tests to check it held.

These tests are small and check for key phrases in replies, so they catch obvious failures but not every kind of wrong answer.

## Project structure

- `assistant.py`: chat loop, system prompt, tool definitions and tool loop
- `support_tools.py`: order lookup and ticket functions
- `rag.py`: document chunking and keyword search
- `embeddings.py`: embeddings search
- `memory_tools.py`: load and save customer notes
- `eval.py`: retrieval eval
- `ada_eval.py`: behaviour tests for Ada (tool choice, refusals, ticket    creation)
- `docs/`: company policy documents
- `orders.json`, `customer.json`, `memory.json`: made-up sample data

## Run it

```
pip install anthropic python-dotenv sentence-transformers
```

Create a `.env` file in this folder containing your own API key as `ANTHROPIC_API_KEY=...`, then run:

```
python assistant.py
```

Try customer ID `KH-CUST-0001`.

## Known limitations

- Orders are not yet checked against the logged-in customer.
- The same fact can be saved twice if worded differently.
- Embeddings search always returns the closest matches, even when nothing is relevant.

## Next

## Next

More behaviour tests, pytest tests for the memory and order functions, and checking that customers can only see their own orders.