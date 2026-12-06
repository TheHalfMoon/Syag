from syag.evidence import format_edge_evidence


def test_unknown_invalid_and_duplicates():
    edge = {"confidence": ["EXTRACTED"], "confidence_score": True,
            "source_file": "x\n\x1b[31m", "also_seen": [
                {"confidence": None, "source_file": "x\n\x1b[31m"},
                {"confidence": "INFERRED", "confidence_score": float("nan")},
            ]}
    lines = format_edge_evidence(edge)
    assert len(lines) == 3
    assert "UNKNOWN" in lines[2]
    assert all("confidence_score" not in line for line in lines)
    assert all("\x1b" not in line and "\n" not in line for line in lines)


def test_display_is_deterministic_and_bounded():
    edge = {"confidence": "EXTRACTED", "also_seen": [
        {"source_file": str(i), "confidence": "AMBIGUOUS"} for i in range(30)
    ]}
    output = format_edge_evidence(edge)
    assert len(output) == 22
    assert output[-1] == "... 11 additional distinct records omitted"
    edge["also_seen"].reverse()
    assert format_edge_evidence(edge) == output
