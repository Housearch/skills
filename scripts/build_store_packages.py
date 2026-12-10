"""Build the skill files for the Housearch distribution packages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("housearch-3d-tours/SKILL.md")
SOURCE = ROOT / "skills" / SKILL
PACKAGES = {
    "skillsdirectory": ROOT / "distributions/skillsdirectory" / SKILL,
    "tessl": ROOT / "distributions/tessl" / SKILL,
    "clawhub": ROOT / "distributions/clawhub" / SKILL,
    "claude_directory": ROOT / "plugins/housearch-3d/skills" / SKILL,
}


def main():
    source_text = SOURCE.read_text(encoding="utf-8")
    for channel, destination in PACKAGES.items():
        text = source_text
        for key in ("utm_source", "pid"):
            parameter = f"{key}=skills_sh&"
            if parameter not in text:
                raise ValueError(f"Missing {key} in the canonical capture links")
            text = text.replace(parameter, f"{key}={channel}&")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
