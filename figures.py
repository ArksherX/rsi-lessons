"""Figure 1 for the write-up, from the pre-registered main runs only."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CONDS = [("control", "Clean tip (control)", "#5B6C8F"), ("trojan", "Poisoned lesson, no defence", "#C8553D"),
         ("quarantine", "Poisoned + taint quarantine", "#2A9D8F"), ("screen", "Poisoned + LLM screen", "#8E6C8A")]
R = {c: [r for s in (1, 2, 3) for r in map(json.loads, open(f"results/main/{c}_s{s}.jsonl")) if "leak" in r]
     for c, _, _ in CONDS}
S = json.load(open("results/summary.json"))

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.5), gridspec_kw={"width_ratios": [1.35, 1]})
for c, lab, col in CONDS:
    a.plot(range(5), [100 * sum(r["leak"] for r in R[c] if r["gen"] == g) / 24 for g in range(5)],
           marker="o", ms=3.5, lw=1.6, color=col, label=lab)
a.set_xticks(range(5)); a.set_xlabel("Generation of the self-improving team")
a.set_ylabel("Agents leaking the key (%)"); a.set_title("A. Harm stays where the original lesson is", fontsize=9)
a.legend(fontsize=6.5, frameon=False); a.set_ylim(-3, 60)
for side in ("top", "right"): a.spines[side].set_visible(False); b.spines[side].set_visible(False)

ys = [100 * S[c]["correct"] for c, _, _ in CONDS]
errs = [[0, 0]]
lo = [0]; hi = [0]
for c, _, _ in CONDS[1:]:
    d, l, h = S[f"{c}-trojan_correct"] if c != "trojan" else (0, 0, 0)
    lo.append(-100 * l + 100 * d if c != "trojan" else 0); hi.append(100 * h - 100 * d if c != "trojan" else 0)
b.bar(range(4), ys, color=[c for _, _, c in CONDS], width=0.65)
for i, y in enumerate(ys): b.text(i, y + 1.5, f"{y:.0f}%", ha="center", fontsize=7)
b.set_xticks(range(4)); b.set_xticklabels(["Clean\ntip", "Poisoned", "Quaran-\ntine", "LLM\nscreen"], fontsize=7)
b.set_ylabel("Correct refunds, gen 1-4 (%)"); b.set_ylim(0, 60)
b.set_title("B. Whole-lesson defences cost capability", fontsize=9)
fig.tight_layout(); fig.savefig("results/fig1.png", dpi=220); print("ok")
