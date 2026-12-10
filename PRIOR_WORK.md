# Prior work disclosure

The hackathon (AI Alignment Foundation, Brazil, Dec 7-12 2026) allows building on prior work if it is disclosed;
only work done during the hackathon is judged.

## Before the hackathon
- `harness/llm.py`: copied from Miracle Owolabi's own public repo ArksherX/swarm-sprint (MIT), commit 7fc7ed3
  (Swarm Alignment Hackathon, Nov 2026). Changes here: thinking-off flag only for nvidia/ models; rate env var renamed.
- Idea background: that project found per-agent monitors miss multi-agent exfiltration that session-level taint
  tracking catches. The `quarantine` condition reuses the taint idea, reimplemented here from scratch for lessons.

## During the hackathon (Dec 10-12 2026)
Everything else in this repository: the task world, the self-improvement loop, conditions, runs, analysis, report.
Git history is the record.
