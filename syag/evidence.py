"""Read-only display of stored graph provenance, not verification of truth."""
from __future__ import annotations

import json
import math

from syag.build import edge_evidence

MAX_DISPLAY_RECORDS = 20
_MAX_FIELD_LENGTH = 512
_CONFIDENCE = {"EXTRACTED", "INFERRED", "AMBIGUOUS"}


def format_edge_evidence(edge: dict) -> list[str]:
    """Render distinct recorded observations without opening any source files.

    Missing or malformed classification is unknown; a confidence score is
    never promoted to extracted evidence or a proof of correctness.
    """
    records: dict[str, None] = {}
    for raw in edge_evidence(edge):
        tier = raw.get("confidence")
        row = {
            "classification": tier if isinstance(tier, str) and tier in _CONFIDENCE else "UNKNOWN",
        }
        for field in ("source_file", "source_location"):
            value = raw.get(field)
            if isinstance(value, str) and value:
                row[field] = value[:_MAX_FIELD_LENGTH]
        score = raw.get("confidence_score")
        if isinstance(score, (float, int)) and not isinstance(score, bool) and 0 <= score <= 1 and math.isfinite(score):
            row["confidence_score"] = score
        records[json.dumps(row, ensure_ascii=True, sort_keys=True)] = None
    ordered = sorted(records)
    lines = ["Stored evidence (not independently verified):"]
    lines.extend(f"evidence {record}" for record in ordered[:MAX_DISPLAY_RECORDS])
    if len(ordered) > MAX_DISPLAY_RECORDS:
        lines.append(f"... {len(ordered) - MAX_DISPLAY_RECORDS} additional distinct records omitted")
    return lines
