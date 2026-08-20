from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Hazard agent for robotics and AI.
List hazard classes and misuse paths at category level. No instructions to defeat safety mechanisms.
"""


class HazardAgent(BaseAgent):
    name = "hazard"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"System: {system_id}\n\n## Intake\n{self.memory.read_note(f'{system_id}_intake')}\n\n"
            f"## Brief\n{self.memory.read_system(system_id)}\n\nHazard classes."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{system_id}_hazards", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
