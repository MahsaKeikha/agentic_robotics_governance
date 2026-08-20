from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Gate design agent.
Define staged release gates for robotics AI features. Prefer fail closed language.
"""


class GateDesignAgent(BaseAgent):
    name = "gate_design"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"System: {system_id}\n\n## Policy map\n{self.memory.read_note(f'{system_id}_policy_map')}\n\n"
            f"## Standards\n{self.memory.read_note(f'{system_id}_standards')}\n\nRelease gates."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{system_id}_gates", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
