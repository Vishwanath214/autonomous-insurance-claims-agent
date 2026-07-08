import argparse, json
from pathlib import Path
from src.agent import process_claim

def main():
    parser = argparse.ArgumentParser(description="Autonomous Insurance Claims Processing Agent")
    parser.add_argument("document", help="Path to FNOL PDF or TXT")
    parser.add_argument("-o", "--output", default=None, help="Optional JSON output path")
    args = parser.parse_args()

    result = process_claim(args.document)
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    print(payload)
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")

if __name__ == "__main__":
    main()
