from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Board brief agent.
Write a short executive summary for leadership. Conservative on safety claims.
"""


class BoardBriefAgent(BaseAgent):
    name = "board_brief"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"System: {system_id}\n\n## Intake\n{self.memory.read_note(f'{system_id}_intake')}\n\n"
            f"## Hazards\n{self.memory.read_note(f'{system_id}_hazards')}\n\n"
            f"## Gates\n{self.memory.read_note(f'{system_id}_gates')}\n\nBoard brief."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{system_id}_board_brief", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
