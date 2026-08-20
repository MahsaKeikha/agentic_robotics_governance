from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the Director gate agent for AI safety and governance.
Assemble readiness for director decision: pilot, hold, or block. Humans decide.
"""


class DirectorGateAgent(BaseAgent):
    name = "director_gate"

    def run(self, system_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import DRAFTS_DIR
        brief = ""
        p = DRAFTS_DIR / f"{system_id}_board_brief.md"
        if p.exists():
            brief = p.read_text(encoding="utf-8")
        user = (
            f"System: {system_id}\n\n## Board brief\n{brief}\n\n"
            f"## Gates\n{self.memory.read_note(f'{system_id}_gates')}\n\n"
            f"## Policy map\n{self.memory.read_note(f'{system_id}_policy_map')}\n\nDirector summary."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("director_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{system_id}_governance_pack.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("pack ready. human director gate required")
        return result
