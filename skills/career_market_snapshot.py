from collections import Counter
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "job_descriptions.txt"
OUTPUT_FILE = BASE_DIR / "output" / "market_snapshot.md"


SKILLS = [
    "python",
    "sql",
    "machine learning",
    "data analysis",
    "ai agents",
    "llm",
    "langchain",
    "aws",
    "azure",
    "docker",
    "kubernetes"
]

def extract_skills(text: str):
    text = text.lower()
    found = []
    for skill in SKILLS:
        if skill in text:
            found.append(skill)
    return found

def run():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    if not DATA_FILE.exists():
        OUTPUT_FILE.write_text("ERROR: job_descriptions.txt not found\n")
        return

    text = DATA_FILE.read_text(encoding="utf-8").lower()

    skills_found = []
    for skill in SKILLS:
        if skill in text:
            skills_found.append(skill)

    counts = Counter(skills_found)

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        f.write("# Career Market Snapshot (V0)\n\n")

        if not counts:
            f.write("No recognizable skills found in this snapshot.\n")
            return

        f.write("## Most Common Skills\n")
        for skill, count in counts.most_common():
            f.write(f"- {skill}: {count}\n")

        f.write("\n## Insight\n")
        top_skill = counts.most_common(1)[0][0]
        f.write(
            f"The market currently shows strong demand for **{top_skill}**, "
            "with emerging AI-related skills appearing at lower frequency.\n"
        )

if __name__ == "__main__":
    run()
