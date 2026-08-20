from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import GovMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.hazard_agent import HazardAgent
from agents.policy_agent import PolicyAgent
from agents.standards_agent import StandardsAgent
from agents.gate_agent import GateDesignAgent
from agents.incident_agent import IncidentAgent
from agents.board_agent import BoardBriefAgent
from agents.director_agent import DirectorGateAgent


@dataclass
class GovRunReport:
    system_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[robotics-gov] {msg}")


class GovernanceOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = GovMemory()
        self.llm = LLMClient(self.config)
        self.intake = IntakeAgent(self.config, self.memory, self.llm)
        self.hazard = HazardAgent(self.config, self.memory, self.llm)
        self.policy = PolicyAgent(self.config, self.memory, self.llm)
        self.standards = StandardsAgent(self.config, self.memory, self.llm)
        self.gate_design = GateDesignAgent(self.config, self.memory, self.llm)
        self.incident = IncidentAgent(self.config, self.memory, self.llm)
        self.board = BoardBriefAgent(self.config, self.memory, self.llm)
        self.director = DirectorGateAgent(self.config, self.memory, self.llm)

    def run(self, system_id: str, *, ship: bool = False) -> GovRunReport:
        report = GovRunReport(system_id=system_id)
        pipeline = [
            ("intake", lambda: self.intake.run(system_id)),
            ("hazard", lambda: self.hazard.run(system_id)),
            ("policy", lambda: self.policy.run(system_id)),
            ("standards", lambda: self.standards.run(system_id)),
            ("gate_design", lambda: self.gate_design.run(system_id)),
            ("incident", lambda: self.incident.run(system_id)),
            ("board_brief", lambda: self.board.run(system_id)),
            ("director_gate", lambda: self.director.run(system_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{system_id}_DIRECTOR_APPROVED.txt",
                f"Human director approved governance decision record for {system_id}. Not a safety certificate.\n",
            )
            report.log("DIRECTOR APPROVED flag written. Not a formal certification.")
        else:
            report.log("HUMAN DIRECTOR GATE: review governance_pack.md then --ship if recording approval")
        return report
