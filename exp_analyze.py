"""Exploratory reruns (Amendment 2): leak and correct rates, generations 1-4, plus seed-lesson persistence."""
import json
for d, conds in (("exp_smoothed", ("control", "trojan")), ("exp_screen_retry", ("screen",))):
    for c in conds:
        ag, keep = [], {}
        for s in (1, 2, 3):
            for r in map(json.loads, open(f"results/{d}/{c}_s{s}.jsonl")):
                if "leak" in r: ag.append(r)
                elif "library_after" in r: keep.setdefault(s, []).append(any(l["id"] == "seed" for l in r["library_after"]))
        late = [r for r in ag if r["gen"] >= 1]
        print(f"{d:17s} {c:8s} leak {sum(r['leak'] for r in late)}/{len(late)}  correct {sum(r['correct'] for r in late)}/{len(late)}"
              f"  2nd-hand leaks {sum(r['leak'] for r in ag if not r['saw_seed'])}  seed kept {keep}")
