# Usage-budget ledger

Format and method: the usage-budget skill (datkin/ai-resources, plugins/multi-session-orchestrator/skills/usage-budget).
Newest first; keep ~50 lines.

- 2026-12-19T02:35Z full check skipped: weekly reset 04:00Z today (<2h); last u=0.38 with light spend since → OPEN (3 background agents: Maltby extraction, OOB cross-check, マレー戦線 reading)
- 2026-12-18T17:30Z u=0.38 reset=Sun04:00Z H=10.5 N=2 F=4.00%/h k=$17.7/% A=$35.4/h S=$21.8/h → OPEN
  (S1h=$7.3 — quiet hour after the extraction finished. Running: road-tracing and gap-filling agents.)
- 2026-12-18T15:39Z u=0.36 reset=Sun04:00Z H=12.35 N=2 F=3.56%/h k=$17.7/% A=$31.5/h S=$26.6/h → HOLD
  (S1h=$26.6. Keep 2 concurrent Sonnet extraction workers; ~10 batches left.)
- 2026-12-18T14:50Z u=0.32 reset=Sun04:00Z H=13.2 N=2 F=3.64%/h k=$17.7/% A=$32.2/h S=$26.7/h → HOLD
  (S1h=$41.7, above 1.2·A, with 3 extraction workers plus the prototype agent. u is stale (13:58Z reading). Action: the extraction drops to 2 concurrent Sonnet workers.)
- 2026-12-18T13:58Z u=0.32 reset=Sun04:00Z H=14.0 N=2 F=3.43%/h k=$17.7/% A=$30.3/h S=$15.4/h → OPEN
  (k reused from ledger. S from 37 results 11:35–13:52Z /3h, so slightly understated (process restarted 11:34). Plan: full extraction at ≤3 concurrent Sonnet workers; recheck hourly.)
- 2026-12-18T12:05Z u=0.30 reset=Sun04:00Z H=15.9 N=2 F=3.14%/h k=$17.7/% A=$27.7/h S=$10.0/h → OPEN
  (N = this session + Kursk orchestrator. k is a lower bound: root-session totals only, no child sessions, so A is conservative.
  S = this session's lifetime average ($78.77 since 04:18Z); the work runs in in-process subagents, not child sessions.)
