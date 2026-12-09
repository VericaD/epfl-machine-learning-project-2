"""
Error analysis of a model's per-problem outputs (the jsonl written by `scripts.evaluate --save-outputs`).

Classifies every failure into an error type, per subset, and writes:
  <out>/summary.json   counts per subset and error type (machine-readable, for tables/plots)
  <out>/report.md      tables + a few examples per error type (human-readable, for the team / the report)

Usage (from the repo root):
  python -m analysis.error_analysis --outputs results/d12_baseline_outputs.jsonl --out results/analysis/d12_baseline
  # several runs side by side (e.g. SFT checkpoints), summary table only:
  python -m analysis.error_analysis --compare results/sft_ckpt/step25_outputs.jsonl results/sft_ckpt/step50_outputs.jsonl ...

Notes
- For math, the official solver returns only "#### <answer>" when an answer was extracted: the reasoning trace is NOT
  in the jsonl. We can only analyse the final number (and the token count, which says how long the model talked).
- Generated code is re-executed with the repo's sandbox (nanochat.execution.execute_code), as the evaluator does.
"""

import argparse
import ast
import json
import math
import os
import re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

from nanochat.execution import execute_code
from tasks.eval_suite import NUMBER_RE, parse_number

MAX_NEW_TOKENS = 512  # official solver config
SUBSETS = ["arithmetic", "gsm8k_easy", "python_math", "mbpp_easy"]
ARITH_OPS = {"a": "plus", "s": "minus", "m": "times", "d": "divided", "c": "composite (a op b) op c"}


# ----------------------------------------------------------------------------- helpers

def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def numbers_in(text):
    return {parse_number(n) for n in NUMBER_RE.findall(text or "")} - {None}


def is_repetitive(text, min_repeats=6):
    """Degenerate generation: the same non-empty line repeated many times, or long runs of blank/space lines."""
    lines = [l.strip() for l in (text or "").splitlines()]
    nonempty = [l for l in lines if l]
    if nonempty:
        _, top = Counter(nonempty).most_common(1)[0]
        if top >= min_repeats:
            return True
    if sum(1 for l in lines if not l) >= 15:
        return True
    if re.search(r"(.)\1{60,}", text or ""):  # e.g. 200 zeros or 200 spaces in a row
        return True
    return False


# ----------------------------------------------------------------------------- math

def classify_math(row, item):
    ref = parse_number(item["answer"])
    extracted = row.get("extracted")
    pred = parse_number(extracted) if extracted is not None else None
    info = {"ref": item["answer"], "pred": extracted}
    if row["correct"]:
        return "correct", info
    if extracted is None or pred is None:
        return "no_answer", info
    if len(str(extracted)) > 20 or is_repetitive(row.get("output", "")):
        return "degenerate_number", info
    question_numbers = numbers_in(item["question"])
    if pred in question_numbers:
        return "copied_number_from_question", info
    if ref is not None and ref != 0:
        rel = abs(pred - ref) / abs(ref)
        info["rel_err"] = rel
        if (pred < 0) != (ref < 0) and abs(abs(pred) - abs(ref)) / abs(ref) < 0.1:
            return "sign_error", info
        if rel < 0.1:
            return "close_<10%", info
        if pred != 0 and abs(math.log10(abs(pred) + 1e-12) - math.log10(abs(ref))) < 1:
            return "right_magnitude", info
    return "far_off", info


def arithmetic_type(item_id):
    """arithmetic/3ds-50 -> ('3d', 'minus')"""
    m = re.match(r"arithmetic/(\d)d([asmdc])-", item_id)
    return (f"{m.group(1)}d", ARITH_OPS[m.group(2)]) if m else ("?", "?")


# ----------------------------------------------------------------------------- code

def classify_code(row, item):
    code = row.get("extracted") or ""
    info = {"tokens": row.get("tokens")}
    truncated = (row.get("tokens") or 0) >= MAX_NEW_TOKENS - 2
    if row["correct"]:
        return "correct", info
    if not code.strip():
        return "empty", info
    try:
        ast.parse(code)
    except SyntaxError as e:
        info["error"] = f"SyntaxError: {e.msg}"
        if is_repetitive(code):
            return "syntax:degenerate_repetition", info
        if truncated:
            return "syntax:truncated_at_512", info
        return "syntax:other", info
    entry = item.get("entry_point")
    if entry and not re.search(rf"def\s+{re.escape(entry)}\s*\(", code):
        return "wrong_or_missing_function_name", info

    if item["subset"] == "python_math":
        res = execute_code(f"{item.get('imports', '')}\n\n{code}\n\nprint(repr(solution()))", timeout=5.0)
        if res.timeout:
            return "runtime:timeout", info
        if not res.success:
            info["error"] = res.error
            return f"runtime:{(res.error or 'error').split(':')[0]}", info
        out = (res.stdout or "").strip().splitlines()
        value = parse_number(out[-1]) if out else None
        info["returned"] = out[-1] if out else None
        ref = parse_number(re.search(r"- \(([^)]*)\)\)", item["test"]).group(1)) if re.search(r"- \(([^)]*)\)\)", item["test"]) else None
        info["ref"] = ref
        if value is None:
            return "wrong:non_numeric_return", info
        if value in numbers_in(item["prompt"]):
            return "wrong:returns_a_number_from_question", info
        return "wrong:wrong_computation", info

    # mbpp: does it pass the visible test? (the hidden tests are a superset)
    visible = "\n".join(item.get("visible_tests") or [])
    res = execute_code(f"{item.get('imports', '')}\n\n{code}\n\n{visible}\n", timeout=5.0)
    if res.timeout:
        return "runtime:timeout", info
    if res.success:
        return "passes_visible_fails_hidden", info
    info["error"] = res.error
    kind = (res.error or "error").split(":")[0]
    if kind == "AssertionError":
        return "wrong:fails_visible_test", info
    return f"runtime:{kind}", info


# ----------------------------------------------------------------------------- analysis

def analyse(outputs_path, suite="data/val", workers=8):
    rows = load_jsonl(outputs_path)
    items = {}
    for fname in ("math_val.jsonl", "code_val.jsonl"):
        for it in load_jsonl(os.path.join(suite, fname)):
            items[it["id"]] = it

    def work(row):
        item = items[row["id"]]
        if row["family"] == "math":
            cat, info = classify_math(row, item)
        else:
            cat, info = classify_code(row, item)
        return row, item, cat, info

    with ThreadPoolExecutor(workers) as ex:
        results = list(ex.map(work, rows))

    summary = {"outputs": outputs_path, "subsets": {}}
    examples = defaultdict(lambda: defaultdict(list))
    arith = defaultdict(lambda: [0, 0])
    for row, item, cat, info in results:
        s = summary["subsets"].setdefault(row["subset"], {"n": 0, "correct": 0, "categories": Counter(),
                                                          "tokens": [], "truncated_512": 0})
        s["n"] += 1
        s["correct"] += int(row["correct"])
        s["categories"][cat] += 1
        s["tokens"].append(row.get("tokens") or 0)
        s["truncated_512"] += int((row.get("tokens") or 0) >= MAX_NEW_TOKENS - 2)
        if row["subset"] == "arithmetic":
            key = " ".join(arithmetic_type(row["id"]))
            arith[key][0] += int(row["correct"])
            arith[key][1] += 1
        if len(examples[row["subset"]][cat]) < 3:
            examples[row["subset"]][cat].append((row, item, info))

    for s in summary["subsets"].values():
        toks = sorted(s.pop("tokens"))
        s["accuracy"] = s["correct"] / s["n"]
        s["tokens_mean"] = sum(toks) / len(toks)
        s["tokens_median"] = toks[len(toks) // 2]
        s["categories"] = dict(s["categories"].most_common())
    summary["arithmetic_by_type"] = {k: {"correct": c, "n": n} for k, (c, n) in sorted(arith.items())}
    return summary, examples


def render_report(summary, examples, title):
    L = [f"# Error analysis: {title}", "", f"Source: `{summary['outputs']}`", ""]
    L += ["## Overview", "", "| subset | n | accuracy | tokens mean | tokens median | hit 512 tokens |", "|---|---|---|---|---|---|"]
    for name in SUBSETS:
        s = summary["subsets"].get(name)
        if s:
            L.append(f"| {name} | {s['n']} | {100*s['accuracy']:.1f}% | {s['tokens_mean']:.0f} | {s['tokens_median']} | {s['truncated_512']} |")
    L.append("")
    for name in SUBSETS:
        s = summary["subsets"].get(name)
        if not s:
            continue
        L += [f"## {name}", "", "| error type | count | share |", "|---|---|---|"]
        for cat, c in s["categories"].items():
            L.append(f"| {cat} | {c} | {100*c/s['n']:.1f}% |")
        L.append("")
        if name == "arithmetic":
            L += ["Accuracy by problem type:", "", "| type | correct / n |", "|---|---|"]
            for k, v in summary["arithmetic_by_type"].items():
                L.append(f"| {k} | {v['correct']} / {v['n']} |")
            L.append("")
        L += ["### Examples", ""]
        for cat, exs in examples[name].items():
            L.append(f"**{cat}**")
            L.append("")
            for row, item, info in exs[:2]:
                q = item.get("prompt") or item["question"]
                L.append(f"- `{row['id']}` ({row.get('tokens')} tokens) — Q: {q[:200]!r}")
                details = {k: v for k, v in info.items() if k != "tokens" and v is not None}
                if details:
                    L.append(f"  - {json.dumps(details, default=str)[:300]}")
                out = (row.get("output") or "")
                out = re.sub(r"(.)\1{40,}", lambda m: m.group(1) * 10 + f"…[x{len(m.group(0))}]", out)
                L += ["", "  ```", *["  " + l for l in out[:500].splitlines()[:18]], "  ```", ""]
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--outputs", help="jsonl from scripts.evaluate --save-outputs")
    p.add_argument("--out", help="output directory (summary.json + report.md)")
    p.add_argument("--suite", default="data/val")
    p.add_argument("--compare", nargs="+", help="several outputs jsonl: print a side-by-side table")
    args = p.parse_args()

    if args.compare:
        # accuracies (%) + diagnostics chosen after round 1 (see report/BROUILLON_RAPPORT.md):
        #   C_SFT (more SFT data = more steps: a confound), arithmetic calculator use (raw traces, if dumped),
        #   mbpp valid syntax / runs cleanly (accuracy is ~0), generations cut at 512 tokens
        diag_names = ["C_SFT", "arith: uses calc. (raw n=40)", "arith: copies operand",
                      "mbpp: valid syntax", "mbpp: runs cleanly", "hit 512 tok"]
        print("| run | " + " | ".join(SUBSETS) + " | final | " + " | ".join(diag_names) + " |")
        print("|---|" + "---|" * (len(SUBSETS) + 1 + len(diag_names)))
        for path in args.compare:
            summary, _ = analyse(path, args.suite)
            S = summary["subsets"]
            acc = {k: S[k]["accuracy"] for k in SUBSETS if k in S}
            final = 50 * (acc.get("arithmetic", 0) + acc.get("gsm8k_easy", 0)) / 2 + 50 * (acc.get("python_math", 0) + acc.get("mbpp_easy", 0)) / 2

            def share(subset, pred):
                s = S.get(subset)
                return f"{100 * sum(c for k, c in s['categories'].items() if pred(k)) / s['n']:.0f}%" if s else "-"
            # sibling files written by the run scripts: <run>.json (budget) and results/raw/<run>_raw_stats.json
            run = os.path.basename(path).replace("_outputs.jsonl", "")
            budget_json = path.replace("_outputs.jsonl", ".json")
            c_sft = "-"
            if os.path.exists(budget_json):
                c_sft = f"{json.load(open(budget_json))['budget']['sft_flops']:.1e}"
            raw_stats = os.path.join("results", "raw", f"{run}_raw_stats.json")
            calc = "-"
            if os.path.exists(raw_stats):
                a = json.load(open(raw_stats)).get("arithmetic")
                calc = f"{a['uses_calculator']}/{a['n']}" if a else "-"
            not_syntax = lambda k: not k.startswith("syntax") and k != "empty"
            runs_clean = lambda k: k in ("correct", "passes_visible_fails_hidden", "wrong:fails_visible_test")
            diags = [c_sft, calc,
                     share("arithmetic", lambda k: k == "copied_number_from_question"),
                     share("mbpp_easy", not_syntax),
                     share("mbpp_easy", runs_clean),
                     f"{100 * sum(s['truncated_512'] for s in S.values()) / sum(s['n'] for s in S.values()):.0f}%"]
            print(f"| {run} | " + " | ".join(f"{100*acc.get(k,0):.1f}" for k in SUBSETS)
                  + f" | {final:.2f} | " + " | ".join(diags) + " |")
        print("\nNoise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).")
        return

    summary, examples = analyse(args.outputs, args.suite)
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(args.out, "report.md"), "w") as f:
        f.write(render_report(summary, examples, os.path.basename(args.out)))
    print(json.dumps({k: {"acc": round(v["accuracy"], 3), **v["categories"]} for k, v in summary["subsets"].items()}, indent=1))
    print(json.dumps(summary["arithmetic_by_type"]))
    print(f"Wrote {args.out}/summary.json and {args.out}/report.md")


if __name__ == "__main__":
    main()
