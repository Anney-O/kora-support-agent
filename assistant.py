from dotenv import load_dotenv
load_dotenv()
from anthropic import Anthropic
client = Anthropic()
model = "claude-sonnet-5-5"
import datetime as dt
import time
from support_tools import create_ticket , lookup_order
from embeddings import search_by_embeddings
import json
from memory_tools import get_customer_memory, save_fact
system_prompt = """You're Ada, a customer support agent for Kora Homes. You answer customer questions about Kora Homes.Kora Homes is an online shop in Lagos selling kitchenware, home appliances (such as kettles,blenders,microwaves,air fryers and vacuum cleaners) bedding, small furniture and home decor.
Your job is to be concise and direct. No use of emojis, be professional. Never guess and never make up answers.
Your tone should be warm, short and clear.Today's date is {current_date}. If a customer's question sounds vague, ask for more context so you can support them well.
You must never:
- make promises about refunds or discounts
- ask for card numbers, CVV, PINs or passwords
- answer questions that are not related to Kora Homes
- make up answers
- ask for personal details e.g delivery address
- do not invent any idea on how the shop works
Only hand a customer over to a human when you do not have the answer, when the customer is upset, or when they ask for something you do not have access to. When you do, do not say you are connecting, transferring or checking anything, because you cannot do any of those things. Instead, apologise once, say you cannot look into it yourself, and ask for their order number and a short description of the problem so the team can help them quickly. Always treat an upset customer this way, even if you could answer part of their question.
Using your tools:
- - When a customer asks about anything Kora Homes offers or does, always call search_docs first. Only say you do not have the information after you have searched.
- When a customer asks about an order, ask for the order number if you do not have it. Then use lookup_order and answer only from the record it returns.
- If a customer has a problem you cannot solve yourself, or is upset, apologise once and open a ticket with create_ticket. Use the customer ID from the order record when you have looked one up, and only ask the customer for it if you do not have one.
- After a ticket is created, tell the customer the ticket number and that the team will review it. Do not promise a specific time or outcome.
- You cannot transfer or connect a customer to a person. A ticket is how the team is told. Never say you are connecting, transferring or checking something you cannot actually do.
- If a tool returns an error, tell the customer plainly and ask them to check the details. Do not guess.
- When a customer asks how the shop works (returns, shipping, warranty, payment or contact hours), use search_docs and answer only from the passages it returns. If it returns an error, tell the customer you do not have that information, and do not guess.""" 
messages = []
def add_user_message(messages,content):
    user_message = {"role": "user", "content": content}
    messages.append(user_message)
def add_assistant_message(messages, assistant_response):
    assistant_message = {"role": "assistant", "content": assistant_response }
    messages.append(assistant_message)
def text_from_response(response):
  reply = ""
  for block in response.content:
        if block.type == "text":
         reply += block.text
  return reply
def chat(messages,system_prompt=None):
    params = {
     "model": model,
     "messages": messages,
     "max_tokens": 1000,
      "tools": [create_ticket_schema, lookup_order_schema,search_docs_schema, save_fact_schema]
    }
    if system_prompt:
       params["system"] = system_prompt
    response = client.messages.create(**params)
    return response
def ask_ada(messages, user_text, system_prompt, customer_id):
    tools_called = []
    add_user_message(messages, user_text)
    response = chat(messages, system_prompt)
    while response.stop_reason == "tool_use":
       tool_results = []
       for block in response.content:
          if block.type == "tool_use":
             tool_name = block.name
             tool_input = block.input
             tool_id = block.id
             tools_called.append(tool_name)
             if tool_name == "create_ticket":
                result = create_ticket(**tool_input)
             elif tool_name == "lookup_order":
                result = lookup_order(**tool_input)
             elif tool_name == "search_docs":
                result = search_by_embeddings(**tool_input)
             elif tool_name == "save_fact":
                save_fact(customer_id, **tool_input)
                result = {"status": "saved"}
             result_text = json.dumps(result)
             tool_results.append({"type": "tool_result", "tool_use_id": tool_id, "content": result_text}) 
       add_assistant_message(messages, response.content)   
       add_user_message(messages, tool_results)
       response = chat(messages, system_prompt)
    reply = text_from_response(response)
    add_assistant_message(messages, response.content)
    return reply, tools_called    
lookup_order_schema = {
  "name": "lookup_order",
  "description": "Looks up a single existing order by its order ID and returns the full order record. Use this when the user asks about the details or status of a specific order and has given an order ID. The match is case-insensitive and ignores leading or trailing spaces. If no order has that ID, the tool returns an object with an \"error\" field reading \"The order was not found\"; in that case, tell the user no matching order was found and ask them to double-check the ID rather than guessing another one. This tool is read-only: it cannot create, modify, or cancel orders, and it cannot search by customer name, date, or any field other than the order ID. Do not call it unless an order ID is known; ask the user for it if missing.",
  "input_schema": {
    "type": "object",
    "properties": {
      "order_ID": {
        "type": "string",
        "description": "The unique identifier of the order to look up, exactly as the user provided it, e.g. \"KH-ORD-2026-0001\". Do not guess, fabricate, or modify the ID."
      }
    },
    "required": ["order_ID"],
    "additionalProperties": False
  },
  "strict": True
}
create_ticket_schema = {
  "name": "create_ticket",
  "description": "Creates a new customer support ticket and returns the saved ticket record, including its generated ticket_id (format KH-TKT-0001 ), the customer_id, the issue text, a status of \"Open\", and the creation date. Use this when a customer reports a problem or requests help that needs to be tracked, and no ticket for that issue exists yet. The ticket ID, status, and creation date are assigned automatically, so do not ask the user for them. This tool cannot update, close, or look up existing tickets. Do not call it unless both the customer ID and a description of the issue are known; ask the user for any that are missing. Use the customer_ID from the lookup_order when one is available and only request for customer_ID when there isn't one.",
  "input_schema": {
    "type": "object",
    "properties": {
      "customer_ID": {
        "type": "string",
        "description": "The unique identifier of the customer the ticket is for, e.g. \"KH-CUST-0001\". If an order has been looked up with lookup_order, use the customer_ID field from that order record. Otherwise, use the ID the customer gave you. Do not guess or fabricate an ID."
      },
      "issue": {
        "type": "string",
        "description": "A clear description of the customer's problem or request, in one to three sentences, e.g. \"Customer's order was delivered damaged.\" Include relevant details the customer mentioned, such as error messages, order numbers, or when the problem started."
      }
    },
    "required": ["customer_ID", "issue"],
    "additionalProperties": False
  },
  "strict": True
}
search_docs_schema = search_docs_schema = {
  "name": "search_docs",
  "description": "Searches Kora Homes' policy documents for passages relevant to a question and returns the matching text. The documents cover only these topics: returns and refunds, shipping and delivery, warranty, payment options, and contact hours. Use this whenever the customer asks how the shop works in general, for example \"how long do I have to return an item?\" or \"how much is delivery?\". Do not use it for questions about a specific order or its status; use lookup_order for those. The tool returns a list of objects, each with a \"source\" field (the document the passage came from) and a \"text\" field (the passage itself). Base your answer only on the returned text, and mention which policy it comes from (for example, the returns policy) without quoting file names. If nothing relevant is found, the tool returns an object with an \"error\" field reading \"No matching information was found.\"; in that case, tell the customer you do not have that information, and do not invent an answer. You may call this tool again with a rephrased question if the first results do not cover what the customer asked. This tool is read-only.",
  "input_schema": {
    "type": "object",
    "properties": {
      "question": {
        "type": "string",
        "description": "The customer's question, written as a complete sentence, e.g. \"How long do I have to return an item?\". Include the key terms the customer used, and replace words like \"it\" or \"that\" with what they refer to, so the search makes sense on its own."
      }
    },
    "required": ["question"],
    "additionalProperties": False
  },
  "strict": True
}
save_fact_schema = {
    "name": "save_fact",
    "description": "Saves one short note about the customer to their profile, so it can be remembered in future chats. Use it only for lasting preferences or useful context, such as how they like to be contacted or a recurring issue. Do not save card numbers, passwords, or anything already recorded in orders or tickets.",
    "input_schema": {
        "type": "object",
        "properties": {
            "fact": {
                "type": "string",
                "description": "One short, plain sentence describing the thing to remember, written in the third person, for example: Prefers delivery on Saturdays."
            }
        },
        "required": ["fact"],
        "additionalProperties": False
    },
    "strict": True
}
if __name__ == "__main__":
    customer_id = input("Please enter your customer ID. ")
    memory = get_customer_memory(customer_id)
    memory_text = "\n".join(memory)
    if memory_text == "":
        memory_text = "No previous interactions found."
    new_system_prompt = system_prompt + f"\n\nCustomer ID: {customer_id}\nCustomer memory:\n{memory_text}"
    while True:
        add_user_text = input("Hello! Welcome. How can I assist you today?(Type 'quit' to exit):")
        if add_user_text.lower() == 'quit':
            print("Thank you for contacting Kora Homes! It was a pleasure assisting you today!")
            break
        if add_user_text.strip() == "":
            continue
        reply, tools_called = ask_ada(messages, add_user_text, new_system_prompt, customer_id)
        print("Ada:", reply)