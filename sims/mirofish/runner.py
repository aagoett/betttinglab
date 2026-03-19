"""
Minimal stub for a MiroFish-style scenario run.
This does NOT include upstream MiroFish yet; it's a placeholder to integrate an agent debate loop.
"""

import json
import os
from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class HorseEntry:
    horse: str
    post: int
    odds_decimal: float
    notes: str | None = None


@dataclass
class RaceScenario:
    name: str
    track: str
    surface: str
    distance_furlongs: float
    date: str
    field: List[HorseEntry]


@dataclass
class MirofishConfig:
    agents: int = 16
    rounds: int = 4
    max_tokens: int = 800
    personas: List[str] = field(default_factory=list)
    temperature: float = 0.7


def load_config(path: str) -> Dict[str, Any]:
    import yaml
    with open(path, "r") as f:
        return yaml.safe_load(f)


def scenario_from_config(cfg: Dict[str, Any]) -> RaceScenario:
    race = cfg["race"]
    field = [HorseEntry(**h) for h in cfg.get("field", [])]
    return RaceScenario(
        name=race["name"],
        track=race.get("track", ""),
        surface=race.get("surface", ""),
        distance_furlongs=float(race.get("distance_furlongs", 0)),
        date=race.get("date", ""),
        field=field,
    )


def run_mirofish_stub(scenario: RaceScenario, mf_cfg: MirofishConfig) -> Dict[str, Any]:
    # Placeholder: random-ish consensus based on inverse odds weighting
    import random
    weights = []
    names = []
    for h in scenario.field:
        names.append(h.horse)
        weights.append(1.0 / max(h.odds_decimal, 1e-6))
    total = sum(weights)
    probs = [w / total for w in weights]
    consensus = [p * (0.95 + 0.1 * random.random()) for p in probs]
    s = sum(consensus)
    consensus = [p / s for p in consensus]
    rationale = "Stub consensus scaled from inverse odds; replace with MiroFish debate outputs."
    return {
        "race": scenario.name,
        "track": scenario.track,
        "date": scenario.date,
        "consensus": {n: p for n, p in zip(names, consensus)},
        "rationale": rationale,
        "mirofish_config": mf_cfg.__dict__,
    }


def save_output(payload: Dict[str, Any], path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(payload, f, indent=2)


def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True, help="YAML config with race and mirofish sections")
    args = p.parse_args()

    cfg = load_config(args.config)
    scenario = scenario_from_config(cfg)
    mf_cfg = MirofishConfig(**cfg.get("mirofish", {}))
    out_path = cfg.get("output", {}).get("path", "reports/mirofish/output.json")

    result = run_mirofish_stub(scenario, mf_cfg)
    save_output(result, out_path)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
