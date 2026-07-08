from .extractor import read_document, extract_fields
from .validator import find_missing, find_inconsistencies
from .router import route_claim

def process_claim(path: str) -> dict:
    text = read_document(path)
    fields = extract_fields(text)
    missing = find_missing(fields)
    inconsistencies = find_inconsistencies(fields)
    route, reasoning = route_claim(fields, missing, inconsistencies)
    return {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reasoning
    }
