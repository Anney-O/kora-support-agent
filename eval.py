from rag import search_docs
from embeddings import search_by_embeddings
def run_eval(search_function, name):
  correct = 0
  for test in test_questions:
    result = search_function(test["customer_question"])
    if isinstance(result,dict):
        top_file = "no result"
    else:
        top_file = result[0]["source"]

    if top_file == test["expected_file"]:
        correct += 1
        print("PASS", test["difficulty_label"], "|", test["expected_file"])
    else:
        print("FAIL", test["difficulty_label"], "|expected", test["expected_file"], "|got", top_file)
  print(name, ":", correct, "out of", len(test_questions))
test_questions = [{"customer_question": "Hi, please what days and times is your customer support team available? I want to know when I can reach you.", "expected_file": "contact.txt", "difficulty_label": "easy"},
                  {"customer_question": "What payment options do you accept? Can I pay through bank transfer or pay when my order is delivered?", "expected_file": "payment.txt", "difficulty_label": "easy"},
                  {"customer_question": "I received my order a few days ago but I'm not satisfied with the product. How long do I have to request a return?", "expected_file": "returns.txt", "difficulty_label": "medium"},
                  {"customer_question": "I'm placing an order worth ₦45,000. How much will I be charged for delivery?", "expected_file": "shipping.txt", "difficulty_label": "hard"},
                  {"customer_question": "I'm based in Abuja and would prefer to pay when my order arrives. Do you offer pay on delivery outside Lagos?", "expected_file": "payment.txt", "difficulty_label": "hard"},
                  {"customer_question": "I bought a blender from your store four months ago, and it has developed a fault. Can I still claim a warranty, and what do I need to provide?", "expected_file": "warranty.txt", "difficulty_label": "easy"},
                  {"customer_question": "I ordered some bedding five days ago. I've already opened and used it, but I've changed my mind and would like to return it. Can I get a refund?", "expected_file": "returns.txt", "difficulty_label": "easy"},
                  {"customer_question": "I placed an order on Sunday, which is a public holiday. When will Kora Homes start processing my order, and when should I expect it to be delivered?", "expected_file": "shipping.txt", "difficulty_label": "medium"}]
run_eval(search_docs, "keyword")
run_eval(search_by_embeddings, "embedding")
