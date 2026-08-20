from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

COMPANY_ROOT = Path(__file__).resolve().parent / "examples" / "sample_company"
SYSTEMS_DIR = COMPANY_ROOT / "systems"
POLICIES_DIR = COMPANY_ROOT / "policies"
NOTES_DIR = COMPANY_ROOT / "notes"
DRAFTS_DIR = COMPANY_ROOT / "drafts"
EXPORTS_DIR = COMPANY_ROOT / "exports"
INCIDENTS_DIR = COMPANY_ROOT / "incidents"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.2


@dataclass
class AgentConfig:
    company_root: Path = field(default_factory=lambda: COMPANY_ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (SYSTEMS_DIR, POLICIES_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR, INCIDENTS_DIR):
            d.mkdir(parents=True, exist_ok=True)
