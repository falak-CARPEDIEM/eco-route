import difflib
import random
import re


LOCATION_DB = {
    "mira road": (19.2856, 72.8691),
    "mira road east": (19.2952, 72.8544),
    "mira road west": (19.2768, 72.8772),
    "bhayandar": (19.3000, 72.8500),
    "bhayandar west": (19.3015, 72.8518),
    "shanti nagar": (19.2882, 72.8631),
    "borivali": (19.2288, 72.8541),
    "kandivali": (19.2045, 72.8360),
    "city hall": (19.2900, 72.8600),
    "downtown": (19.3050, 72.8400),
}

COMMON_REPLACEMENTS = {
    "raod": "road",
    "rd.": "road",
    "rd": "road",
    "e.": "east",
    "w.": "west",
    "opp": "opposite",
    "nr": "near",
    "stn": "station",
}


def _normalize_text(text: str) -> str:
    cleaned = text.strip().lower()
    cleaned = re.sub(r"[^\w\s,/-]", " ", cleaned)
    tokens = [COMMON_REPLACEMENTS.get(token, token) for token in cleaned.split()]
    normalized = " ".join(tokens)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def _best_area_match(normalized_text: str) -> tuple[str, tuple[float, float], bool]:
    for location, coords in sorted(LOCATION_DB.items(), key=lambda item: len(item[0]), reverse=True):
        if location in normalized_text:
            return location.title(), coords, False

    compact_words = normalized_text.replace(",", " ").split()
    best_score = 0.0
    best_location = None
    for location in LOCATION_DB:
        location_words = location.split()
        phrase_limit = min(len(compact_words), max(2, len(location_words) + 1))
        for window_size in range(1, phrase_limit + 1):
            for idx in range(max(1, len(compact_words) - window_size + 1)):
                phrase = " ".join(compact_words[idx : idx + window_size])
                score = difflib.SequenceMatcher(None, phrase, location).ratio()
                if score > best_score:
                    best_score = score
                    best_location = location

    if best_location and best_score >= 0.72:
        return best_location.title(), LOCATION_DB[best_location], True

    fallback = "Mira Road"
    return fallback, LOCATION_DB[fallback.lower()], True


def _extract_reference(original_text: str, area: str) -> str:
    ref_indicators = ["near", "behind", "opposite", "beside", "next to"]
    for indicator in ref_indicators:
        match = re.search(rf"(?i){indicator}\s+([^,]+)", original_text)
        if match:
            reference = match.group(1).strip()
            reference = re.sub(rf"(?i)\b{re.escape(area)}\b", "", reference).strip(" ,")
            if reference:
                return f"{indicator.title()} {reference.title()}"
    return "None"


def _extract_landmark(original_text: str) -> str:
    keywords = ["school", "mall", "hospital", "station", "temple", "building", "mandir", "complex", "tower"]
    for keyword in keywords:
        match = re.search(rf"(?i)([a-zA-Z0-9\s]+?)\s+{keyword}", original_text)
        if match:
            words = match.group(1).split()
            if not words:
                return keyword.title()
            landmark_prefix = " ".join(words[-2:]) if len(words) > 1 else words[-1]
            return f"{landmark_prefix} {keyword}".strip().title()

    if "," in original_text:
        return original_text.split(",")[0].strip().title()
    if original_text:
        shortened = original_text[:30].strip()
        return shortened.title()
    return "Unknown"


def _clean_landmark(landmark: str, area: str) -> str:
    if not landmark or landmark == "Unknown":
        return "Unknown"

    lowered_landmark = landmark.lower().strip(" ,")
    lowered_area = area.lower().strip(" ,")
    if lowered_landmark == lowered_area:
        return "Unknown"

    similarity = difflib.SequenceMatcher(None, lowered_landmark, lowered_area).ratio()
    if similarity >= 0.82:
        return "Unknown"

    return landmark


def process_address_with_ai(text: str) -> dict:
    if not text or not text.strip():
        return {
            "OriginalAddress": "",
            "NormalizedAddress": "",
            "CorrectedAddress": "Mira Road",
            "Landmark": "Unknown",
            "Area": "Mira Road",
            "Reference": "None",
            "Latitude": 19.2856,
            "Longitude": 72.8691,
            "WasCorrected": True,
            "Confidence": "Low",
        }

    original_text = text.strip()
    normalized_text = _normalize_text(original_text)
    area, coords, corrected = _best_area_match(normalized_text)
    reference = _extract_reference(original_text, area)
    landmark = _clean_landmark(_extract_landmark(original_text), area)

    corrected_parts = []
    if landmark != "Unknown":
        corrected_parts.append(landmark)
    if reference != "None":
        corrected_parts.append(reference)
    corrected_parts.append(area)
    corrected_address = ", ".join(part for part in corrected_parts if part and part != "Unknown")

    lat, lng = coords
    lat += random.uniform(-0.005, 0.005)
    lng += random.uniform(-0.005, 0.005)

    confidence = "High"
    if corrected and area == "Mira Road":
        confidence = "Medium"
    if corrected and normalized_text not in original_text.lower():
        confidence = "Medium"

    return {
        "OriginalAddress": original_text,
        "NormalizedAddress": normalized_text.title(),
        "CorrectedAddress": corrected_address or area,
        "Landmark": landmark or "Unknown",
        "Area": area,
        "Reference": reference,
        "Latitude": round(lat, 5),
        "Longitude": round(lng, 5),
        "WasCorrected": corrected or normalized_text != original_text.lower(),
        "Confidence": confidence,
    }
