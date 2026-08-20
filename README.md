# Agentic Robotics AI Safety and Governance

Multi agent workflow for an **AI Safety and Governance Director** at a robotics company: system intake, hazard analysis, policy alignment, standards mapping, release gates, incident readiness, board brief, and a human approval gate.

This supports governance and documentation. It does not certify a robot as safe. It does not replace qualified safety engineers, legal counsel, or regulated conformity assessment.

## Quick start

```bash
cd agentic_robotics_governance
python3 run_governance.py --system warehouse-picker-v2 --offline
```

Live (optional):

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_governance.py --system warehouse-picker-v2 --live
```

## Agents

| Agent | Role |
|-------|------|
| Intake | System scope, ODD, stakeholders |
| Hazard | Robotics and AI related hazard classes |
| Policy | Internal policy and ethics alignment |
| Standards | High level standards and process map |
| Gate design | Release and change control gates |
| Incident | Detect, contain, notify, learn |
| Board brief | Executive summary for leadership |
| Director gate | Final pack and human approve checklist |

## Human gate

Nothing is marked approved for release or external claims unless you pass `--ship`.

## Stance

- Offline notes stay at category and process level  
- No instructions to disable safety systems or bypass guards  
- Physical deployment decisions stay with qualified humans  
