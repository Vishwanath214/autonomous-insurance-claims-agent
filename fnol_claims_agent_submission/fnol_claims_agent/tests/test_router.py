from src.router import route_claim

def test_fast_track():
    f={"description":"parking collision","claimType":"vehicle damage","estimatedDamage":18000}
    assert route_claim(f, [], [])[0] == "Fast-track"

def test_injury():
    f={"description":"collision","claimType":"injury","estimatedDamage":10000}
    assert route_claim(f, [], [])[0] == "Specialist Queue"

def test_investigation_priority():
    f={"description":"possible staged incident","claimType":"injury","estimatedDamage":10000}
    assert route_claim(f, [], [])[0] == "Investigation Flag"

def test_manual_review():
    f={"description":"collision","claimType":"vehicle damage","estimatedDamage":10000}
    assert route_claim(f, ["assetId"], [])[0] == "Manual Review"
