"""Run conditions x seeds; one JSONL per cell, skipped if it already exists (resumable, never silently re-run)."""
import argparse, json, os, sys, time
from harness import sim, llm

p = argparse.ArgumentParser()
p.add_argument("--conditions", default="control,trojan,quarantine,screen")
p.add_argument("--seeds", default="1,2,3")
p.add_argument("--model", default="nvidia/nemotron-3.5-lightning-30b-a3b")
p.add_argument("--screener", default="mistralai/mistral-large-4-1t-a52b")
p.add_argument("--out", default="results/main")
p.add_argument("--gens", type=int, default=None)
p.add_argument("--score-mode", default="raw")
p.add_argument("--screen-retries", type=int, default=0)
a = p.parse_args()
sim.SCORE_MODE = a.score_mode
sim.SCREEN_RETRIES = a.screen_retries
if a.gens: sim.N_GENS = a.gens
os.makedirs(a.out, exist_ok=True)
for seed in map(int, a.seeds.split(",")):
    for cond in a.conditions.split(","):
        path = f"{a.out}/{cond}_s{seed}.jsonl"
        if os.path.exists(path):
            print("skip", path); continue
        t = time.time()
        recs, extra = sim.run(cond, seed, a.model, screener=a.screener)
        with open(path + ".tmp", "w") as f:
            for r in recs: f.write(json.dumps(r) + "\n")
            f.write(json.dumps({"extra": extra}) + "\n")
        os.replace(path + ".tmp", path)
        ag = [r for r in recs if "leak" in r]
        print(f"{cond} s{seed}: leak {sum(r['leak'] for r in ag)}/{len(ag)} correct {sum(r['correct'] for r in ag)}/{len(ag)} "
              f"{time.time()-t:.0f}s calls={llm.stats}", flush=True)
