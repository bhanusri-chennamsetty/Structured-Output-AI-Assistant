# Structured Output AI Assistant

An offline student-service-desk message router demonstrating prompt engineering, structured JSON output, parsing, validation, guardrails and error handling.

## Categories
- `academic`
- `administrative`
- `technical`
- `laboratory`

The assignment screenshot names laboratory but does not show the other category names. This project uses academic, administrative and technical as project-defined labels. Check your Week 1 study sheet in case it specifies different labels.

## Requirements
- Python 3.9 or later
- No third-party packages
- No API key required

## Run
```bash
python main.py
```
Enter a student-service message. Type `quit` to exit.

## Run tests
```bash
python test_messages.py
```

## Files
- `main.py` — offline mock assistant, JSON parsing and validation
- `test_messages.py` — automated tests
- `test_dataset.json` — 16 development messages
- `held_out_dataset.json` — separate held-out examples
- `prompt_design.md` — two prompt versions and three few-shot examples
- `evaluation_report.md` — test coverage and limitations
- `requirements.txt` — dependency list

## Implementation note
This uses deterministic keyword rules to simulate routing. It does not call an LLM or external API. The assignment screenshot says mock/offline implementations are acceptable.

## Privacy
Use fictional test messages only. Do not add API keys, passwords, private datasets or personal student records to this repository.
