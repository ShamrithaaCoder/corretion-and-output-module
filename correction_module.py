def correct_claims(claim, status, evidence):
    """Return a correction note and the text that should appear in the output."""
    if status == "Supported":
        return {
            "correction": "No correction needed. This claim is supported by the retrieved PubMed evidence.",
            "output": claim,
        }

    if not evidence:
        return {
            "correction": "Automatic correction was skipped because no reliable PubMed evidence was found.",
            "output": claim,
        }

    if status == "Uncertain":
        return {
            "correction": "Automatic correction was skipped because the evidence is only partially relevant. Manual review is recommended.",
            "output": claim,
        }

    best_evidence = evidence[0]["title"]
    best_pmid = evidence[0]["pmid"]
    revised_output = f"{claim} [Needs revision based on PubMed evidence: PMID {best_pmid}]"
    return {
        "correction": (
            f"The claim may be incorrect. Based on PubMed evidence "
            f"({best_evidence}, PMID: {best_pmid}), this statement should be revised."
        ),
        "output": revised_output,
    }
