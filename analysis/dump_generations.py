"""
Dump RAW greedy generations (with the calculator tool calls visible) for a sample of validation problems.

Why: `scripts.evaluate --save-outputs` stores, for math, only the solver's aggregated "#### <answer>", so the
reasoning and the calculator calls are lost. This script reproduces the official decoding (greedy, 512 new tokens,
same prompt rendering, same Engine with calculator) and keeps the full decoded text, special tokens included.
It does not replace the official evaluation; it is only for error analysis.

Usage (GPU node, repo root, venv active, same NANOCHAT_BASE_DIR as training):
  python -m analysis.dump_generations --model sft:d12_baseline --per-subset 40 --out results/raw/d12_baseline_raw.jsonl
"""

import argparse
import json
import os
import random

import torch

from nanochat.common import compute_init, autodetect_device_type
from nanochat.checkpoint_manager import load_model_spec
from nanochat.inference import MeteredLM, item_seed
from tasks.eval_suite import load_suite, public_view, score_item

TOOL_TOKENS = ["<|python_start|>", "<|python_end|>", "<|output_start|>", "<|output_end|>"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True, help="model spec, e.g. sft:d12_baseline or sft:d12_baseline:25")
    p.add_argument("--suite", default="data/val")
    p.add_argument("--per-subset", type=int, default=40, help="problems per subset (random, seed 0)")
    p.add_argument("--max-new-tokens", type=int, default=512)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    device_type = autodetect_device_type()
    _, _, _, _, device = compute_init(device_type)
    model, tokenizer, _ = load_model_spec(args.model, device, phase="eval")
    lm = MeteredLM(model, tokenizer)

    items = load_suite(args.suite, families=("math", "code"))
    by_subset = {}
    for it in items:
        by_subset.setdefault(it["subset"], []).append(it)
    rng = random.Random(0)
    chosen = [it for s in sorted(by_subset) for it in rng.sample(by_subset[s], min(args.per_subset, len(by_subset[s])))]

    prompts = [lm.render_chat(public_view(it)["question"]) for it in chosen]
    with torch.inference_mode():
        comps = lm.generate_many(prompts, keys=[it["id"] for it in chosen], num_samples=1,
                                 max_tokens=args.max_new_tokens, temperature=0.0, top_k=50,
                                 seeds=[item_seed(it["id"]) for it in chosen])

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    stats = {}
    with open(args.out, "w", encoding="utf-8") as f:
        for it, c in zip(chosen, comps):
            ids = c[0]
            raw = lm.decode(ids)
            correct, extracted = score_item(it, raw)  # same extraction as the official scorer
            rec = {
                "id": it["id"], "subset": it["subset"], "question": it["question"],
                "reference": it.get("answer"), "correct": bool(correct), "extracted": extracted,
                "generated_tokens": len(ids), "hit_max_tokens": len(ids) >= args.max_new_tokens,
                "num_calculator_calls": raw.count("<|python_start|>"),
                "has_####": "####" in raw,
                "raw": raw,
            }
            f.write(json.dumps(rec) + "\n")
            s = stats.setdefault(it["subset"], {"n": 0, "correct": 0, "uses_calculator": 0, "has_####": 0, "hit_max": 0, "tokens": 0})
            s["n"] += 1
            s["correct"] += rec["correct"]
            s["uses_calculator"] += rec["num_calculator_calls"] > 0
            s["has_####"] += rec["has_####"]
            s["hit_max"] += rec["hit_max_tokens"]
            s["tokens"] += rec["generated_tokens"]
    print(f"Wrote {len(chosen)} raw generations to {args.out}")
    print(f"{'subset':>12} | n | correct | uses calculator | has #### | hit max tokens | mean gen. tokens")
    for name, s in sorted(stats.items()):
        print(f"{name:>12} | {s['n']} | {s['correct']} | {s['uses_calculator']} | {s['has_####']} | {s['hit_max']} | {s['tokens'] / s['n']:.0f}")
    with open(args.out.replace(".jsonl", "_stats.json"), "w") as f:
        json.dump(stats, f, indent=2)


if __name__ == "__main__":
    main()
