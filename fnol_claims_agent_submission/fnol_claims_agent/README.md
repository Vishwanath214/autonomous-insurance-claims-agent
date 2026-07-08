# Autonomous Insurance Claims Processing Agent

A lightweight Python agent that processes FNOL (First Notice of Loss) documents, extracts claim information, validates mandatory fields, applies explainable routing rules, and returns structured JSON.

## Features

- PDF and TXT input
- Regex-based field extraction
- Missing-field detection
- Basic consistency validation
- Explainable deterministic routing
- JSON output
- Unit tests
- Sample FNOL files

## Architecture

`FNOL PDF/TXT -> Text Extraction -> Field Extraction -> Validation -> Routing Engine -> JSON`

## Routing Rules

- Estimated damage below 25,000 -> Fast-track
- Any mandatory field missing -> Manual Review
- Description contains `fraud`, `inconsistent`, or `staged` -> Investigation Flag
- Claim type is injury -> Specialist Queue
- Otherwise -> Standard Processing

When multiple rules match, this implementation uses:
`Investigation Flag > Specialist Queue > Manual Review > Fast-track > Standard Processing`

This priority is explicit so that high-risk and specialist claims are not accidentally fast-tracked.

## Setup

1. Create a virtual environment:
   `python -m venv venv`

2. Activate it:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. Install dependencies:
   `pip install -r requirements.txt`

## Run

`python main.py samples/fnol_fast_track.txt`

Save JSON output:

`python main.py samples/fnol_fast_track.txt -o output/result.json`

Process a PDF:

`python main.py path/to/fnol.pdf -o output/result.json`

## Test

`pytest -q`

## Example Output

```json
{
  "extractedFields": {
    "policyNumber": "POL-2026-1001",
    "policyholderName": "Rahul Sharma",
    "estimatedDamage": 18000.0,
    "claimType": "Vehicle Damage"
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Estimated damage (18000.00) is below the 25,000 threshold."
}
```

## Design Notes

The assignment asks for a lightweight agent, so the solution deliberately uses explainable rules instead of an opaque ML classifier. The extraction layer is modular and can later be replaced with OCR, an LLM, or a document-intelligence API without changing validation or routing logic.

The provided ACORD form is primarily a blank form/template. Real extraction quality depends on whether submitted forms contain selectable PDF text or scanned handwriting. Scanned forms would require OCR as a preprocessing stage.

## Demo Video Script

1. Introduce the problem: automate FNOL intake and routing.
2. Show project structure.
3. Explain extractor, validator, and routing modules.
4. Run the fast-track sample and show JSON.
5. Run the injury sample and show Specialist Queue.
6. Run the suspicious-description sample and show Investigation Flag.
7. Run `pytest -q`.
8. Conclude with extensibility: OCR/LLM extraction can be added while keeping the rule engine explainable.

## Submission Checklist

- Push this folder to a GitHub repository.
- Add the original assignment PDF only if sharing permission allows it.
- Record a 2-4 minute screen demo using the script above.
- Include the repository link and demo link in the submission email.
