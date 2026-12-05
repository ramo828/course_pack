import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    changed = 0
    removed = 0
    for path in (ROOT / "courses").glob("*/*/topics/*.json"):
        lesson = json.loads(path.read_text(encoding="utf-8"))
        spans = lesson.get("spans", [])
        kept = [
            span
            for span in spans
            if not (
                span.get("type") == "image"
                and span.get("path", "").startswith("images/course_story_")
            )
        ]
        removed += len(spans) - len(kept)
        if len(kept) != len(spans):
            lesson["spans"] = kept
            path.write_text(
                json.dumps(lesson, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            changed += 1
    print(f"Removed {removed} generic course-history image spans from {changed} topic files.")


if __name__ == "__main__":
    main()
