# Evaluation Report

## How to run
Run `python test_messages.py` from this folder.

## Coverage
- 16 distinct development messages: four for each of the four categories.
- Four separate held-out messages in `held_out_dataset.json`.
- Invalid inputs: empty, whitespace-only and unclassifiable messages.
- JSON validation: invalid category, empty summary, malformed JSON and non-object JSON.

## Expected and actual results
The automated tests check that all 16 development messages receive their expected category and a permitted priority, and that invalid inputs and malformed outputs are rejected.

**Actual results:** Run the test command on your computer and record the output here. Do not state that tests passed until you have run them.

## Limitations
This is a rule-based mock implementation and does not perform real LLM inference. Keyword rules may misclassify ambiguous messages. Held-out examples are provided separately for additional evaluation.
