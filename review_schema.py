"""Validate model responses without inventing fallback scores or sources."""
import json
import math

def parse_object(response):
    if not isinstance(response, str):
        raise ValueError("Expected JSON text")
    obj = json.loads(response)
    if not isinstance(obj, dict):
        raise ValueError("Expected JSON object")
    return obj

def score(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 100:
        raise ValueError("Expected numeric score between 0 and 100")
    return value

def text_field(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty text")
    return value

def writeup_result(obj):
    scores = obj.get("scores")
    if not isinstance(scores, dict):
        raise ValueError("Missing scores")
    result = {"scores": {k: score(scores.get(k)) for k in ("grammar", "clarity", "structure")},
              "overall_feedback": text_field(obj.get("overall_feedback"))}
    justifications = obj.get("justifications")
    result["justifications"] = {k: v for k, v in justifications.items() if isinstance(v, str)} if isinstance(justifications, dict) else {}
    result["per_paragraph_feedback"] = []
    return result

def screening_result(obj, is_code=False):
    result = {
        "plagiarism_score": score(obj.get("plagiarism_score")),
        "confidence": "Unverified",
        "summary": "Heuristic AI screening only; no sources were searched or verified. " + text_field(obj.get("summary")),
        "sources": [],
        "recommendations": ["Verify independently against actual source documents."],
    }
    if is_code:
        result["indicators"] = []
    else:
        result["matched_phrases"] = []
    return result
