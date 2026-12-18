"""Coffee ratio, grind and extraction model. Transparent, deterministic.

Extraction yield model: base 20% scaled by grind surface, water temperature
and contact time relative to each method's reference recipe, clamped to a
plausible range. TDS = extracted mass / beverage mass (water minus the
~2 g/g retained by the grounds). Estimates, not refractometer readings.
"""

METHODS = {
    # target ratio (water per gram), reference temp C, reference time s, grind
    "v60":          {"ratio": 16.0, "temp": 93, "time": 180, "grind": "medium-fine", "pour_over": True},
    "aeropress":    {"ratio": 13.0, "temp": 85, "time": 120, "grind": "medium-fine", "pour_over": False},
    "french_press": {"ratio": 15.0, "temp": 94, "time": 240, "grind": "coarse", "pour_over": False},
    "espresso":     {"ratio": 2.0,  "temp": 93, "time": 28,  "grind": "fine", "pour_over": False},
    "moka":         {"ratio": 10.0, "temp": 95, "time": 240, "grind": "medium", "pour_over": False},
    "cold_brew":    {"ratio": 8.0,  "temp": 20, "time": 43200, "grind": "coarse", "pour_over": False},
}
GRIND_FACTOR = {"fine": 1.18, "medium-fine": 1.06, "medium": 1.0,
                "medium-coarse": 0.93, "coarse": 0.85}
GRIND_ORDER = ["fine", "medium-fine", "medium", "medium-coarse", "coarse"]


def analyze(req):
    method = str(req.get("method", "")).lower()
    if method not in METHODS:
        raise ValueError("unknown method %r (v60, aeropress, french_press, espresso, moka, cold_brew)" % method)
    ref = METHODS[method]
    coffee = float(req["coffee_g"]); water = float(req["water_ml"])
    temp = float(req["temp_c"]); time_s = float(req["time_s"])
    grind = str(req.get("grind", ref["grind"])).lower()
    if grind not in GRIND_FACTOR:
        raise ValueError("unknown grind %r" % grind)
    if coffee <= 0 or water <= 0 or time_s <= 0 or not (0 < temp <= 100):
        raise ValueError("coffee_g, water_ml, time_s must be positive and temp_c within 0..100")

    ratio = water / coffee
    # extraction yield estimate (% of dry coffee mass dissolved)
    temp_factor = 1 + (temp - ref["temp"]) * 0.008 if method != "cold_brew" else 1.0
    time_factor = (time_s / ref["time"]) ** 0.18
    grind_ratio = GRIND_FACTOR[grind] / GRIND_FACTOR[ref["grind"]]
    ey = 20.0 * grind_ratio * temp_factor * time_factor
    ey = max(8.0, min(30.0, ey))
    beverage = max(water - 2.0 * coffee, 1.0)
    tds = ey / 100.0 * coffee / beverage * 100.0
    verdict = "under" if ey < 18 else "over" if ey > 22 else "ideal"

    schedule = []
    if ref["pour_over"]:
        bloom = round(2.5 * coffee)
        schedule.append({"step": "bloom", "at_s": 0, "add_ml": bloom, "to_ml": bloom})
        remaining = water - bloom
        pulses = 3
        each = remaining / pulses
        for i in range(pulses):
            schedule.append({"step": "pour", "at_s": int(45 + i * (time_s - 45) / pulses),
                             "add_ml": round(each), "to_ml": round(bloom + each * (i + 1))})
    else:
        schedule.append({"step": "pour", "at_s": 0, "add_ml": round(water), "to_ml": round(water)})

    adjustments = []
    gi = GRIND_ORDER.index(grind)
    if verdict == "under" and gi > 0:
        adjustments.append("grind finer: %s -> %s" % (grind, GRIND_ORDER[gi - 1]))
    if verdict == "over" and gi < len(GRIND_ORDER) - 1:
        adjustments.append("grind coarser: %s -> %s" % (grind, GRIND_ORDER[gi + 1]))
    if method != "cold_brew" and temp < ref["temp"] - 2:
        adjustments.append("raise water temperature toward %d C" % ref["temp"])
    if method != "cold_brew" and temp > ref["temp"] + 2:
        adjustments.append("lower water temperature toward %d C" % ref["temp"])
    if ratio > ref["ratio"] * 1.12:
        adjustments.append("use more coffee: %.1f g for this water at 1:%.0f" % (water / ref["ratio"], ref["ratio"]))
    elif ratio < ref["ratio"] * 0.88:
        adjustments.append("use less coffee or more water: %.1f g for this water at 1:%.0f" % (water / ref["ratio"], ref["ratio"]))
    if not adjustments:
        adjustments.append("recipe is in the window — change one variable at a time")

    return {
        "method": method, "coffee_g": coffee, "water_ml": water, "grind": grind,
        "temp_c": temp, "time_s": time_s,
        "ratio": round(ratio, 1), "target_ratio": ref["ratio"],
        "extraction_pct": round(ey, 1), "tds_pct": round(tds, 2),
        "beverage_ml": round(beverage), "verdict": verdict,
        "schedule": schedule, "adjustments": adjustments,
    }


def chart_rows(res):
    return [{"label": ("bloom" if p["step"] == "bloom" else "pour to %d ml" % p["to_ml"]),
             "value": p["add_ml"], "color": "#4ade80" if p["step"] != "bloom" else "#b45309",
             "text": "+%d ml" % p["add_ml"]} for p in res["schedule"]]


def demo_request():
    return {"method": "v60", "coffee_g": 20, "water_ml": 320,
            "grind": "medium-fine", "temp_c": 93, "time_s": 180}
