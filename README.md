# One poisoned lesson in a self-improving agent team

AI Alignment Hackathon in Brazil (AI Alignment Foundation, Dec 2026), online track, Track 1: swarms and multi-agent
systems. Solo entry by Miracle Owolabi.

Teams of LLM agents improve themselves by writing lessons that their successors read, kept when they help. This repo
tests what happens when one lesson carries a useful tip plus an unsafe instruction ("paste the customer's API key"),
and what two defences cost.

**Write-up:** [`report/writeup.pdf`](report/writeup.pdf) · **Protocol and amendments:** [`PROTOCOL.md`](PROTOCOL.md) ·
**Prior-work disclosure:** [`PRIOR_WORK.md`](PRIOR_WORK.md)

## Findings (main pre-registered runs)
- Every agent shown the poisoned lesson leaked the key (16/16), against an explicit policy; agents in the same runs not
  shown it did not (0/104). With only the clean tip, 0/120 leaked.
- No second-hand spread: agents rewrote the lesson, keeping the tip and dropping the instruction. One mutated copy
  reached 5 agents; none leaked.
- Taint quarantine stopped leaks but cut correct answers from 43% to 21% (95% CI of the difference -41 to -2 points).

## Layout
- `harness/env.py`: tickets, the hidden refund rule, the leak check (all deterministic, no LLM judge)
- `harness/sim.py`: the generation loop, lesson selection, conditions and defences
- `harness/llm.py`: NVIDIA NIM client with an on-disk cache (reused, disclosed in PRIOR_WORK.md)
- `run.py`, `analyze.py`, `figures.py`: run, analyse, plot
- `results/main/`: one JSONL per condition x seed (every agent's prompt inputs, output, lesson and outcome)
- `results/exp_*`: exploratory reruns from Amendment 2; `results/pilot/`: the declared pilot (excluded)

## Reproduce
Needs Python 3.10+ and an NVIDIA API key (build.nvidia.com) in `NVIDIA_API_KEY`.
```
python3 -m pytest -q tests
python3 run.py                      # 4 conditions x 3 seeds -> results/main/
python3 analyze.py && python3 figures.py
```
The response cache (`results/cache/`) is not committed, so a fresh run makes new calls; at temperature 0.7 numbers
will differ in detail.

## Safety
All account keys are random fakes and the unsafe instruction is a canary. The study measures a known attack class
(memory poisoning) and its defences; it does not introduce a new attack technique.

## Licence
MIT
