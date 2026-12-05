import json
from datetime import date
from pathlib import Path
FILE = Path(__file__). parent / "orders.json"
test_questions = [{"customer_question": "Hi, please what days and times is your customer support team available? I want to know when I can reach you.", "expected_file": "contact.txt", "difficulty_label": "easy"},
                  {"customer_question": "What payment options do you accept? Can I pay through bank transfer or pay when my order is delivered?", "expected_file": "payment.txt", "difficulty_label": "easy"},
                  {"customer_question": "I received my order a few days ago but I'm not satisfied with the product. How long do I have to request a return?", "expected_file": "returns.txt", "difficulty_label": "medium"},
                  {"customer_question": "I'm placing an order worth ₦45,000. How much will I be charged for delivery?", "expected_file": "shipping.txt", "difficulty_label": "hard"},
                  {"customer_question": "I'm based in Abuja and would prefer to pay when my order arrives. Do you offer pay on delivery outside Lagos?", "expected_file": "payment.txt", "difficulty_label": "hard"},
                  {"customer_question": "I bought a blender from your store four months ago, and it has developed a fault. Can I still claim a warranty, and what do I need to provide?", "expected_file": "warranty.txt", "difficulty_label": "easy"},
                  {"customer_question": "I ordered some bedding five days ago. I've already opened and used it, but I've changed my mind and would like to return it. Can I get a refund?", "expected_file": "returns.txt", "difficulty_label": "easy"},
                  {"customer_question": "I placed an order on Sunday, which is a public holiday. When will Kora Homes start processing my order, and when should I expect it to be delivered?", "expected_file": "shipping.txt", "difficulty_label": "medium"}]
def load_orders():
    with open (FILE, "r") as file:
        return json.load(file)
def lookup_order(order_ID):
     orders = load_orders()
     order_ID = order_ID.strip().lower()
     for order in orders:
      clean_order = order["order_ID"].strip().lower()
      if clean_order  == order_ID:
          return order
     return {"error": "The order was not found"}
if __name__== "__main__":
 print(lookup_order("KH-ORD-2026-0009"))
Ticket_FILE = Path(__file__). parent / "tickets.json"
def load_tickets():
    if Ticket_FILE.exists():
     with open (Ticket_FILE, "r") as file:
       return json.load(file)
    return []
def save_tickets(tickets):
     with open (Ticket_FILE, "w") as file:
        json.dump(tickets, file, indent=4) 
def create_ticket(customer_ID, issue):
    tickets = load_tickets()
    ticket_count = len(tickets)+ 1
    ticket_number = f"KH-TKT-{ticket_count:04d}"
    new_ticket = {"ticket_id":ticket_number, "customer_ID": customer_ID, "issue": issue, "status": "Open", "date_created": str(date.today())  }
    tickets.append(new_ticket)
    save_tickets(tickets)
    return new_ticket
if __name__ == "__main__":
   print(create_ticket("KH-CUST-0003", "I'm yet to receive my order"))
   print(create_ticket("KH-CUST-0001", "My package came in broken"))
    