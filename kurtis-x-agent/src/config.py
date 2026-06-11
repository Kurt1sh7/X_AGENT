from __future__ import annotations

from pathlib import Path
import os
import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
PROMPTS_DIR = ROOT / "prompts"
DATA_DIR = ROOT / "data"
OUTPUTS_DIR = ROOT / "outputs"

load_dotenv(ROOT / ".env")


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_settings() -> dict:
    return load_yaml(CONFIG_DIR / "settings.yaml")


def load_sources() -> dict:
    return load_yaml(CONFIG_DIR / "sources.yaml")


def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


def get_openai_model() -> str:
    return os.getenv("OPENAI_MODEL", "gpt-5.5")


def has_openai_key() -> bool:
    return bool(os.getenv("OPENAI_API_KEY"))
