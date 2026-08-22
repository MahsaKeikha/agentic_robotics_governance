# F12 | Agentic Robotics AI Safety and Governance

A reference implementation of a governed multi-agent system for robotics AI safety and organizational governance. The repository demonstrates how specialized agents can collaborate across system intake, hazard analysis, policy alignment, standards mapping, release-gate design, incident readiness, executive reporting, and a final human governance decision.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, governance research, architecture study, and adaptation into larger robotics assurance systems.

## What this system does

The workflow starts from a robotics-system description and turns it into a structured governance package. It is designed for the role of a safety or governance director who needs clear evidence, escalation paths, and decision boundaries before a physical or AI-enabled robotics system moves toward deployment.

Typical outputs include system scope, hazard notes, policy mappings, standards considerations, release and change-control gates, incident-response planning, a board brief, and a final governance pack.

The repository supports governance and documentation. It does not certify a robot as safe and does not replace qualified safety engineering, legal review, cybersecurity review, or regulated conformity assessment.

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Intake Agent | Define system scope, operational context, stakeholders, and assumptions | intake note |
| Hazard Agent | Identify robotics and AI-related hazard classes | hazard analysis |
| Policy Agent | Map system behavior to internal governance and ethics requirements | policy map |
| Standards Agent | Identify relevant standards and process obligations at a high level | standards map |
| Gate Agent | Define release, change-control, and review gates | gate plan |
| Incident Agent | Define detection, containment, notification, and learning expectations | incident plan |
| Board Agent | Convert technical governance findings into an executive brief | board brief |
| Director Agent | Consolidate the governance package and enforce the human decision gate | governance pack |

## Workflow

A typical review proceeds as follows:

1. Intake establishes the system and operating context.
2. Hazard analysis identifies credible harm and failure classes.
3. Policy review checks internal governance alignment.
4. Standards review maps external process expectations.
5. Gate design defines when the system may progress and what must be re-reviewed after change.
6. Incident planning defines post-deployment response responsibilities.
7. Board Agent produces an executive summary.
8. Director Agent consolidates the final pack.
9. The workflow stops before release or external claims unless a human explicitly passes the gate.

## Repository structure

```text
agentic_robotics_governance/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_governance.py
  agents/
    intake_agent.py
    hazard_agent.py
    policy_agent.py
    standards_agent.py
    gate_agent.py
    incident_agent.py
    board_agent.py
    director_agent.py
  tools/
  checklists/
    director_gate.md
  examples/sample_company/
    systems/
    policies/
    notes/
    incidents/
    drafts/
    exports/
```

## Quick start

```bash
python3 run_governance.py --system warehouse-picker-v2 --offline
```

Live execution:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_governance.py --system warehouse-picker-v2 --live
```

Offline mode is useful for studying the governance architecture and artifact flow without relying on an external model API.

## Inputs and outputs

Typical inputs include the robotics-system description, operational design domain, autonomy level, human interaction model, safety functions, known hazards, applicable internal policies, deployment environment, and change history.

The sample workspace produces artifacts such as:

```text
notes/warehouse-picker-v2_intake.md
notes/warehouse-picker-v2_hazards.md
notes/warehouse-picker-v2_policy_map.md
notes/warehouse-picker-v2_standards.md
notes/warehouse-picker-v2_gates.md
incidents/warehouse-picker-v2_incident_plan.md
drafts/warehouse-picker-v2_board_brief.md
exports/warehouse-picker-v2_governance_pack.md
```

## Human governance gate

The repository includes `checklists/director_gate.md` as the final decision boundary. A qualified human should confirm system scope, hazard coverage, policy and standards alignment, release criteria, unresolved residual risk, incident ownership, and the accuracy of any executive or external claims.

Passing `--ship` records a human governance decision. It is not a certification of physical or functional safety.

## Governance boundaries

A production adaptation should not autonomously authorize deployment, approve safety-critical design changes, disable safeguards, waive standards requirements, make regulatory conformity claims, or issue public safety assurances.

Physical deployment and consequential safety decisions remain with qualified engineers and authorized organizational decision makers.

## How to use this repository as a reference

Reusable patterns include a separate hazard agent, explicit policy and standards mappings, release-gate design as a first-class artifact, incident readiness before deployment, executive translation through a board agent, and a final director-level human gate.

## Extension points

Common extensions include formal hazard logs, FMEA or STPA tooling, safety-case evidence, ISO and industry-standard mappings, cybersecurity review, change-impact analysis, telemetry and incident systems, model evaluation results, audit trails, document versioning, and regulated approval workflows.

## Evaluation strategy

Useful evaluation dimensions include hazard recall, policy-mapping accuracy, standards coverage, quality of release criteria, incident-plan completeness, board-brief faithfulness, unresolved-risk visibility, and correct enforcement of the human gate.

## Appropriate use

Good uses include robotics-governance education, safety-process prototyping, internal review architecture, and research into governed multi-agent systems for cyber-physical products.

## Design principle

Robotics governance requires more than a technical safety checklist. System scope, hazards, policy, standards, change control, incident readiness, executive accountability, and final approval are distinct responsibilities. Separating them into specialized agents makes the governance chain easier to inspect, challenge, and adapt.
