import json
from datetime import date
from pathlib import Path
FILE = Path(__file__). parent / "orders.json"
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
    