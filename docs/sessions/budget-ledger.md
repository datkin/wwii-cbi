# Usage-budget ledger

Format and method: the usage-budget skill (datkin/ai-resources, plugins/multi-session-orchestrator/skills/usage-budget).
Newest first; keep ~50 lines.

- 2026-12-18T12:05Z u=0.30 reset=Sun04:00Z H=15.9 N=2 F=3.14%/h k=$17.7/% A=$27.7/h S=$10.0/h → OPEN
  (N = this session + Kursk orchestrator. k is a lower bound: root-session totals only, no child sessions, so A is conservative.
  S = this session's lifetime average ($78.77 since 04:18Z); the work runs in in-process subagents, not child sessions.)
