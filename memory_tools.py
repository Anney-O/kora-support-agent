from pathlib import Path
import json
FILE = Path(__file__).parent / "memory.json"
def load_memory():
    if FILE.exists():
        with open(FILE, "r") as file:
            return json.load(file)
    return {}
def get_customer_memory(customer_id):
    memory = load_memory()
    return memory.get(customer_id, [])
def save_fact(customer_id,fact):
    memory = load_memory()
    if customer_id not in memory:
        memory[customer_id] = []
    memory[customer_id].append(fact)
    with open(FILE, "w") as file:
        json.dump(memory, file, indent=4)
if __name__ == "__main__":
    print(get_customer_memory("KH-CUST-0003"))
