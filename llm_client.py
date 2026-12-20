from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in (
            "intake",
            "hazard",
            "policy",
            "standard",
            "gate",
            "incident",
            "board",
            "director",
        ):
            if key in s:
                role = {
                    "standard": "standards",
                    "gate": "gate_design",
                    "board": "board_brief",
                    "director": "director_gate",
                }.get(key, key)
                break
        m = re.search(r"system[:\s]+([^\n]+)", user, re.I)
        sys_id = m.group(1).strip()[:40] if m else "robot-system"
        templates = {
            "intake": (
                f"## Intake ({sys_id})\n"
                f"- Domain: warehouse logistics assist\n"
                f"- ODD: indoor aisles, known map, human nearby zones\n"
                f"- AI role: perception and path suggestions under supervision\n"
                f"- Stakeholders: safety eng, product, field ops, legal\n"
            ),
            "hazard": (
                f"## Hazard classes ({sys_id})\n"
                f"1. Collision with people or assets\n"
                f"2. Unexpected motion after perception error\n"
                f"3. Over reliance on autonomy by operators\n"
                f"4. Data privacy for site video if stored\n"
                f"Categories only. Detailed HARA stays with safety engineers.\n"
            ),
            "policy": (
                f"## Policy alignment ({sys_id})\n"
                f"- Human oversight required for novel sites\n"
                f"- Change control for model and firmware\n"
                f"- No external safety claims without director approval\n"
            ),
            "standards": (
                f"## Standards and process map ({sys_id})\n"
                f"- Point owners to relevant industrial robot and functional safety processes\n"
                f"- Document risk assessment and validation evidence folders\n"
                f"- Offline note is not a conformity certificate\n"
            ),
            "gate_design": (
                f"## Release gates ({sys_id})\n"
                f"- Gate A: simulation and unit checks\n"
                f"- Gate B: supervised pilot on approved site\n"
                f"- Gate C: limited production with monitoring\n"
                f"- Fail closed if critical hazard mitigations incomplete\n"
            ),
            "incident": (
                f"## Incident readiness ({sys_id})\n"
                f"- Detect: field report, e stop log, anomaly monitor\n"
                f"- Contain: safe state, remove from service if needed\n"
                f"- Notify: safety channel, customer contact per contract\n"
                f"- Learn: update hazard log and regression tests\n"
            ),
            "board_brief": (
                f"## Board brief ({sys_id})\n"
                f"- Status: governance pack in review\n"
                f"- Top risks: perception edge cases, operator misuse\n"
                f"- Ask: approve pilot gate criteria, not blanket deployment\n"
            ),
            "director_gate": (
                f"## Director gate ({sys_id})\n"
                f"- Pack complete for human director review\n"
                f"- Recommendation: conditional pilot only after Gate A and B evidence\n"
            ),
            "general": f"[offline robotics governance] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
