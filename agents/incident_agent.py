from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Incident agent for robotics safety governance.
Outline detect, contain, notify, learn. No advice to hide incidents.
"""


class IncidentAgent(BaseAgent):
    name = "incident"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"System: {system_id}\n\n## Hazards\n{self.memory.read_note(f'{system_id}_hazards')}\n\n"
            f"## Gates\n{self.memory.read_note(f'{system_id}_gates')}\n\nIncident readiness."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_incident(f"{system_id}_incident_plan", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
