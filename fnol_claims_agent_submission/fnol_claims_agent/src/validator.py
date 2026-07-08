MANDATORY_FIELDS = [
    "policyNumber", "policyholderName", "incidentDate", "incidentTime",
    "location", "description", "claimant", "contactDetails", "assetType",
    "assetId", "estimatedDamage", "claimType", "attachments", "initialEstimate"
]

def find_missing(fields: dict) -> list:
    return [f for f in MANDATORY_FIELDS if fields.get(f) in (None, "", [])]

def find_inconsistencies(fields: dict) -> list:
    issues = []
    ed = fields.get("estimatedDamage")
    ie = fields.get("initialEstimate")
    if isinstance(ed, (int, float)) and ed < 0:
        issues.append("estimatedDamage cannot be negative")
    if isinstance(ie, (int, float)) and ie < 0:
        issues.append("initialEstimate cannot be negative")
    return issues
