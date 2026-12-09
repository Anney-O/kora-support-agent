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

## Project structure

- `assistant.py`: chat loop, system prompt, tool definitions and tool loop
- `support_tools.py`: order lookup and ticket functions
- `rag.py`: document chunking and keyword search
- `embeddings.py`: embeddings search
- `memory_tools.py`: load and save customer notes
- `eval.py`: retrieval eval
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

End-to-end eval of Ada's behaviour, pytest tests, and an MCP server.