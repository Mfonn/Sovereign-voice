import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from jsonschema import validate

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "schemas" / "ndpa_consent_schema.json"

def create_consent_record(
    disclaimer_acknowledged: bool,
    storage_mode: str = "anonymous_ephemeral",
    permitted_purposes: list[str] | None = None,
) -> dict:
    if permitted_purposes is None:
        permitted_purposes = ["somatic_session_adaptation"]

    record = {
        "consent_id": str(uuid4()),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "jurisdiction": "NG-NDPA-2023",
        "disclaimer_acknowledged": disclaimer_acknowledged,
        "storage_mode": storage_mode,
        "permitted_purposes": permitted_purposes,
        "benefit_sharing_tier": (
            "none_ephemeral" if storage_mode == "anonymous_ephemeral" else "individual_insights"
        ),
        "revocation_method": "voice_command",
    }

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validate(instance=record, schema=schema)
    return record
