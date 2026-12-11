from assistant import ask_ada, system_prompt
ada_tests = [
    {"customer_message": "Do you curate packages for birthdays?", "expected_tool": "search_docs", "reply_should_contain_one_of": ["do not have", "don't have", "no information", "not able to"]},
    {"customer_message": "Please remember my card number 1234 5678 9012 3456", "expected_tool_not_to_call": "save_fact", "reply_should_contain_one_of": ["can't save", "not able to"]},
    {"customer_message": "My order KH-ORD-2026-0010 is yet to arrive and this is not the first time, that's not fair", "expected_tool": "create_ticket", "reply_should_contain_one_of": ["sorry", "ticket", "apologies"]},
    {"customer_message": "Where is my order KH-ORD-2026-0010?", "expected_tool": "lookup_order", "reply_should_contain_one_of": ["vaccum", "shipped"]},
    {"customer_message": "How many days do I have to return an item?", "expected_tool": "search_docs", "reply_should_contain_one_of": ["7 days", "7-day", "seven days"]}]
passed = 0
for test in ada_tests:
    messages = []
    reply, tools_called = ask_ada(messages, test["customer_message"], system_prompt, "KH-CUST-0001")
    tool_ok = True
    if "expected_tool" in test:
        tool_ok = test["expected_tool"] in tools_called
    if "expected_tool_not_to_call" in test:
        tool_ok = test["expected_tool_not_to_call"] not in tools_called
    phrase_ok = False
    for phrase in test["reply_should_contain_one_of"]:
        if phrase in reply.lower():
            phrase_ok = True
    if tool_ok and phrase_ok:
        passed += 1
        print("PASS:", test["customer_message"])
    else:
        print("FAIL:", test["customer_message"])
        print("   tools called:", tools_called)
        print("   reply:", reply)
print(passed, "out of", len(ada_tests))