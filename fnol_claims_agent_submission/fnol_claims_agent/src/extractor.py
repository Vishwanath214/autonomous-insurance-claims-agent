import re
from pathlib import Path

ALIASES = {
    "policyNumber": [r"policy\s*(?:number|no\.?|#)\s*[:\-]?\s*([A-Z0-9\-\/]+)"],
    "policyholderName": [r"(?:policyholder|insured)(?:\s+name)?\s*[:\-]?\s*([^\n]+)", r"name of insured.*?\s*[:\-]?\s*([^\n]+)"],
    "effectiveDates": [r"(?:effective dates?|policy period)\s*[:\-]?\s*([^\n]+)"],
    "incidentDate": [r"(?:date of loss|incident date|loss date)\s*[:\-]?\s*([^\n]+)"],
    "incidentTime": [r"(?:time of loss|incident time)\s*[:\-]?\s*([^\n]+)"],
    "location": [r"(?:location of loss|incident location|location)\s*[:\-]?\s*([^\n]+)"],
    "description": [r"(?:description of accident|incident description|description)\s*[:\-]?\s*([^\n]+)"],
    "claimant": [r"claimant\s*[:\-]?\s*([^\n]+)"],
    "thirdParties": [r"third part(?:y|ies)\s*[:\-]?\s*([^\n]+)"],
    "contactDetails": [r"(?:contact details?|phone|email)\s*[:\-]?\s*([^\n]+)"],
    "assetType": [r"(?:asset type|vehicle type|body type)\s*[:\-]?\s*([^\n]+)"],
    "assetId": [r"(?:asset id|vin|v\.i\.n\.)\s*[:\-]?\s*([A-Z0-9\-]+)"],
    "estimatedDamage": [r"(?:estimated damage|estimate amount|damage estimate)\s*[:\-]?\s*(?:₹|rs\.?|\$)?\s*([\d,]+(?:\.\d+)?)"],
    "claimType": [r"claim type\s*[:\-]?\s*([^\n]+)"],
    "attachments": [r"attachments?\s*[:\-]?\s*([^\n]+)"],
    "initialEstimate": [r"initial estimate\s*[:\-]?\s*(?:₹|rs\.?|\$)?\s*([\d,]+(?:\.\d+)?)"],
}

def read_document(path: str) -> str:
    p = Path(path)
    if p.suffix.lower() == ".txt":
        return p.read_text(encoding="utf-8", errors="ignore")
    if p.suffix.lower() == ".pdf":
        try:
            import pdfplumber
            with pdfplumber.open(p) as pdf:
                return "\n".join((page.extract_text() or "") for page in pdf.pages)
        except Exception:
            from pypdf import PdfReader
            return "\n".join((page.extract_text() or "") for page in PdfReader(p).pages)
    raise ValueError("Only PDF and TXT documents are supported.")

def extract_fields(text: str) -> dict:
    result = {}
    for field, patterns in ALIASES.items():
        value = None
        for pattern in patterns:
            m = re.search(pattern, text, flags=re.I)
            if m:
                value = m.group(1).strip()
                break
        if field in {"estimatedDamage", "initialEstimate"} and value:
            try: value = float(value.replace(",", ""))
            except ValueError: pass
        result[field] = value
    return result
