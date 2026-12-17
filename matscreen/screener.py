"""MatScreen: Sustainable material & alloy property screener."""
from typing import List, Dict, Any


def screen_materials(candidates: List[Dict[str, Any]], min_strength_mpa: float, max_co2_kg: float) -> List[str]:
    return [
        m["name"] for m in candidates
        if m.get("strength_mpa", 0.0) >= min_strength_mpa and m.get("co2_per_kg", 999.0) <= max_co2_kg
    ]
