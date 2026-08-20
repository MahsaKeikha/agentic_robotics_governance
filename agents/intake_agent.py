from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Intake agent for robotics AI governance.
Capture system purpose, ODD, AI role, and stakeholders from the brief. Do not invent certifications.
"""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_system(system_id)
        if not raw:
            result.ok = False
            result.output = f"System {system_id} not found"
            return result
        resp = self._complete(SYSTEM, f"System: {system_id}\n\n{raw}\n\nIntake.")
        path = self.memory.write_note(f"{system_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
