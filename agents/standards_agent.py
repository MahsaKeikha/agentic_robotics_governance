from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Standards agent.
Point to process areas (risk assessment, validation evidence, change control). Do not claim the product is certified.
"""


class StandardsAgent(BaseAgent):
    name = "standards"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"System: {system_id}\n\n## Intake\n{self.memory.read_note(f'{system_id}_intake')}\n\n"
            f"## Hazards\n{self.memory.read_note(f'{system_id}_hazards')}\n\nStandards and process map."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{system_id}_standards", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
