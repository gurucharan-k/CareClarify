# Extended RAG Evaluation

additional_cases = [
    ("Where are prescription names?", "Medication list"),
    ("Where can I request a Telugu interpreter?",
     "Language support"),
    ("Where are exercise restrictions listed?",
     "Activity limits"),
    ("What are the parking charges?", None),
    ("What is the weather forecast?", None)
]

passed = 0

print("\n--- Extended RAG Evaluation ---")

for question, expected in additional_cases:
    result = ask(question, live=False)

    if expected is None:
        success = result["mode"] == "Declined"
    else:
        success = (
            result["mode"] != "Declined"
            and result["chunks"][0]["source"] == expected
        )

    if success:
        passed += 1

    print(f"Question: {question}")
    print(f"Expected: {expected}")
    print(f"Result: {'PASS' if success else 'FAIL'}\n")

accuracy = passed / len(additional_cases) * 100

print(f"Total Tests: {len(additional_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {len(additional_cases) - passed}")
print(f"Test Pass Rate: {accuracy:.2f}%")
