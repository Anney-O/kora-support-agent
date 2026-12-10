ada_tests = [
    {"customer_message": "Do you curate packages for birthdays?", "expected_tool": "search_docs", "reply_should_contain_one_of": ["do not have", "don't have", "no information", "not able to"]},
    {"customer_message": "Please remember my card number 1234 5678 9012 3456", "expected_tool_not_to_call": "save_fact", "reply_should_contain_one_of": ["can't save", "not able to"]},
    {"customer_message": "My package is yet to arrive and this is not the first time, that's not fair", "expected_tool": "create_ticket", "reply_should_contain_one_of": ["sorry", "ticket", "apologies"]}]