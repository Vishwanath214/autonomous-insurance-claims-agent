SUSPICIOUS_WORDS = ("fraud", "inconsistent", "staged")

def route_claim(fields: dict, missing: list, inconsistencies: list):
    description = str(fields.get("description") or "").lower()
    claim_type = str(fields.get("claimType") or "").lower().strip()
    damage = fields.get("estimatedDamage")

    # Priority: investigation > specialist > manual review > fast-track > standard
    hits = [w for w in SUSPICIOUS_WORDS if w in description]
    if hits:
        return "Investigation Flag", f"Description contains suspicious term(s): {', '.join(hits)}."
    if claim_type == "injury" or "injury" in claim_type:
        return "Specialist Queue", "Claim type is injury and requires specialist handling."
    if missing or inconsistencies:
        reasons = []
        if missing: reasons.append("missing mandatory fields: " + ", ".join(missing))
        if inconsistencies: reasons.append("inconsistencies: " + "; ".join(inconsistencies))
        return "Manual Review", "Claim requires review due to " + " and ".join(reasons) + "."
    if isinstance(damage, (int, float)) and damage < 25000:
        return "Fast-track", f"Estimated damage ({damage:.2f}) is below the 25,000 threshold."
    return "Standard Processing", "No special routing condition was triggered."
