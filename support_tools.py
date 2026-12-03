import json
from datetime import date
from pathlib import Path
# A function that opens orders.json and returns the list of orders
FILE = Path(__file__). parent / "orders.json"
def load_orders():
    with open (FILE, "r") as file:
        return json.load(file)
# used to print  and confirm if my code works
# if __name__ == "__main__":
    # print(len(load_orders()))
# A function that looks up order_ID
def lookup_order(order_ID):
# 1. load all the orders using load_orders()
     orders = load_orders()
# 2. clean up the order_id the customer typed (remove extra spaces, make the case match)
     order_ID = order_ID.strip().lower()
 # 3. go through the orders one at a time
     for order in orders:
 # 4. clean up this order's ID in the same way and compare it with the customer's
      clean_order = order["order_ID"].strip().lower()
    # 5 . if they match, return this whole order
      if clean_order  == order_ID:
          return order
# 6. after the loop has finished with no match, return an error dict saying the order was not found
     return {"error": "The order was not found"}
if __name__== "__main__":
 print(lookup_order("KH-ORD-2026-0009"))

# A function that opens a support ticket
Ticket_FILE = Path(__file__). parent / "tickets.json"
def load_tickets():
# 1. if tickets.json does not exist yet, return an empty list
# 2. otherwise open it and return the list inside
    if Ticket_FILE.exists():
     with open (Ticket_FILE, "r") as file:
       return json.load(file)
    return []
#used the code below to test the function
#print(load_tickets())
def save_tickets(tickets):
 # 3. open tickets.json for writing and save the list into 
     with open (Ticket_FILE, "w") as file:
        json.dump(tickets, file, indent=4) 
# used the code below to test the function 
#save_tickets([{"test":1}])
def create_ticket(customer_ID, issue):
    # 1. load the existing tickets
    tickets = load_tickets()
    # 2. make a ticket number, based on how many tickets there are already (KH-TKT-0001 style)
    ticket_count = len(tickets)+ 1
    ticket_number = f"KH-TKT-{ticket_count:04d}"
    # 3. build a new ticket dict: ticket_id, customer_id, issue, status "Open", date_created (today)
    new_ticket = {"ticket_id":ticket_number, "customer_ID": customer_ID, "issue": issue, "status": "Open", "date_created": str(date.today())  }
    # 4. add it to the list and save the list
    tickets.append(new_ticket)
    save_tickets(tickets)
    # 5. return the new ticket (or a short confirmation dict with the ticket_id), so Ada can tell the customer
    return new_ticket
if __name__ == "__main__":
   print(create_ticket("KH-CUST-0003", "I'm yet to receive my order"))
   print(create_ticket("KH-CUST-0001", "My package came in broken"))
    