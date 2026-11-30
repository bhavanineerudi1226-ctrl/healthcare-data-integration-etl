
import pandas as pd
from pipeline import normalize_claims


def test_validation_and_deduplication():
    data = pd.DataFrame([
        {
            "claim_id": "A",
            "patient_id": "P",
            "provider_id": "V",
            "service_date": "2026-01-01",
            "amount": "10",
            "status": "ok"
        },
        {
            "claim_id": "A",
            "patient_id": "P",
            "provider_id": "V",
            "service_date": "2026-01-01",
            "amount": "10",
            "status": "ok"
        },
        {
            "claim_id": "B",
            "patient_id": "P",
            "provider_id": "V",
            "service_date": "bad",
            "amount": "10",
            "status": "ok"
        }
    ])

    good, bad = normalize_claims(data)

    assert len(good) == 1
    assert len(bad) == 1
