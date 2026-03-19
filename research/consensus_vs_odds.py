"""
Compares agent consensus probabilities vs. market odds for a race.
"""
import json
import math
from typing import Dict


def implied_prob_from_decimal(odds: float) -> float:
    return 1.0 / odds if odds > 0 else 0.0


def load_consensus(path: str) -> Dict[str, float]:
    with open(path, "r") as f:
        data = json.load(f)
    return data.get("consensus", {})


def compare(consensus_path: str, odds: Dict[str, float]):
    consensus = load_consensus(consensus_path)
    rows = []
    for horse, prob in consensus.items():
        market_prob = implied_prob_from_decimal(odds.get(horse, 0))
        edge = prob - market_prob
        rows.append({"horse": horse, "consensus": prob, "market_prob": market_prob, "edge": edge})
    return sorted(rows, key=lambda x: x["edge"], reverse=True)


def main():
    import argparse, yaml
    p = argparse.ArgumentParser()
    p.add_argument("--consensus", required=True)
    p.add_argument("--config", required=True, help="same race config used for consensus")
    args = p.parse_args()

    cfg = yaml.safe_load(open(args.config))
    odds = {h["horse"]: h["odds_decimal"] for h in cfg.get("field", [])}
    rows = compare(args.consensus, odds)
    for r in rows:
        print(f"{r['horse']}: consensus={r['consensus']:.3f}, market={r['market_prob']:.3f}, edge={r['edge']:.3f}")


if __name__ == "__main__":
    main()
