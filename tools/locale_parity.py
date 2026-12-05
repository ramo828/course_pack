#!/usr/bin/env python3
"""Report topic, quiz, and answer-position parity for catalog courses."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any


LANGUAGES = ("az", "tr", "en", "ru")
FIELDS = (
    "course",
    "locale",
    "indexed_topics",
    "indexed_tests",
    "indexed_questions",
    "indexed_explanation_equals_answer",
    "on_disk_tests",
    "on_disk_questions",
    "on_disk_explanation_equals_answer",
    "unindexed_test_files",
    "unindexed_test_file_names",
    "topic_stems_match",
    "test_stems_match",
    "question_ids_and_answer_positions_match",
)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def topic_entries(categories: list[dict[str, Any]]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for category in categories:
        entries.extend(category.get("topics", []))
        entries.extend(topic_entries(category.get("categories", [])))
    return entries


def question_signature(test: dict[str, Any]) -> tuple[tuple[str, ...], tuple[int, ...]]:
    questions = test.get("questions", [])
    identifiers = tuple(str(question.get("id")) for question in questions)
    positions = tuple(
        question["options"].index(question["answer"])
        if isinstance(question.get("options"), list)
        and question.get("answer") in question["options"]
        else -1
        for question in questions
    )
    return identifiers, positions


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=Path("LOCALE_PARITY.csv"))
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output if args.output.is_absolute() else root / args.output
    catalog = read_json(root / "catalog.json")
    report: list[dict[str, Any]] = []
    errors: list[str] = []

    for course in catalog.get("programmingLanguages", []):
        course_id = course["id"]
        locales: dict[
            str, dict[str, tuple[str, tuple[tuple[str, ...], tuple[int, ...]]]]
        ] = {}
        topic_sets: dict[str, set[str]] = {}
        test_sets: dict[str, set[str]] = {}

        for locale in LANGUAGES:
            index_path = root / course["courseIndexes"][locale]
            index = read_json(index_path)
            entries = topic_entries(index.get("categories", []))
            indexed_topic_ids = {
                entry.get("id")
                for entry in entries
                if isinstance(entry.get("id"), str)
            }
            signatures: dict[
                str, tuple[str, tuple[tuple[str, ...], tuple[int, ...]]]
            ] = {}
            topic_stems: set[str] = set()
            test_names: set[str] = set()
            test_stems: set[str] = set()
            indexed_tests = indexed_questions = indexed_equal = 0

            for entry in entries:
                topic_id = entry.get("id", "")
                stem = topic_id.removesuffix(f"_{locale}")
                topic_stems.add(stem)
                topic_path = root / entry["file"]
                if not topic_path.is_file():
                    errors.append(f"{course_id}/{locale}: missing topic {entry['file']}")
                else:
                    topic = read_json(topic_path)
                    if topic.get("id") != topic_id:
                        errors.append(f"{course_id}/{locale}: topic id mismatch in {entry['file']}")

                test_id = entry.get("testId")
                if not test_id:
                    continue
                test_names.add(f"{test_id}.json")
                test_stems.add(test_id.removesuffix(f"_{locale}"))
                test_path = root / "courses" / course_id / locale / "tests" / f"{test_id}.json"
                if not test_path.is_file():
                    errors.append(f"{course_id}/{locale}: missing test {test_path.relative_to(root)}")
                    signatures[stem] = (
                        test_id.removesuffix(f"_{locale}"),
                        ((), ()),
                    )
                    continue
                test = read_json(test_path)
                questions = test.get("questions", [])
                if test.get("id") != test_id:
                    errors.append(f"{course_id}/{locale}: test id mismatch in {test_path}")
                indexed_tests += 1
                indexed_questions += len(questions)
                indexed_equal += sum(
                    question.get("explanation") == question.get("answer")
                    for question in questions
                    if isinstance(question, dict)
                )
                for question in questions:
                    is_final = "program_test" in test_id or "course_exam" in test_id
                    if is_final and question.get("topicId") not in indexed_topic_ids:
                        errors.append(
                            f"{course_id}/{locale}: final question topicId does not reference a course topic in {test_path}"
                        )
                    elif not is_final and question.get("topicId") != topic_id:
                        errors.append(
                            f"{course_id}/{locale}: question topicId mismatch in {test_path}"
                        )
                signatures[stem] = (
                    test_id.removesuffix(f"_{locale}"),
                    question_signature(test),
                )

            test_directory = root / "courses" / course_id / locale / "tests"
            disk_tests = sorted(test_directory.glob("*.json")) if test_directory.exists() else []
            disk_questions = disk_equal = 0
            for test_path in disk_tests:
                test = read_json(test_path)
                questions = test.get("questions", [])
                disk_questions += len(questions)
                disk_equal += sum(
                    question.get("explanation") == question.get("answer")
                    for question in questions
                    if isinstance(question, dict)
                )
                if "program_test" in test_path.stem or "course_exam" in test_path.stem:
                    for question in questions:
                        if (
                            isinstance(question, dict)
                            and question.get("topicId") not in indexed_topic_ids
                        ):
                            errors.append(
                                f"{course_id}/{locale}: final question topicId does not reference a course topic in {test_path}"
                            )
                if test_path.name not in test_names:
                    unindexed_stem = test_path.stem.removesuffix(f"_{locale}")
                    signatures[f"unindexed:{unindexed_stem}"] = (
                        unindexed_stem,
                        question_signature(test),
                    )

            locales[locale] = signatures
            topic_sets[locale] = topic_stems
            test_sets[locale] = test_stems
            unindexed_names = sorted({path.name for path in disk_tests} - test_names)
            report.append(
                {
                    "course": course_id,
                    "locale": locale,
                    "indexed_topics": len(entries),
                    "indexed_tests": indexed_tests,
                    "indexed_questions": indexed_questions,
                    "indexed_explanation_equals_answer": indexed_equal,
                    "on_disk_tests": len(disk_tests),
                    "on_disk_questions": disk_questions,
                    "on_disk_explanation_equals_answer": disk_equal,
                    "unindexed_test_files": len(
                        unindexed_names
                    ),
                    "unindexed_test_file_names": ";".join(unindexed_names),
                    "topic_stems_match": "",
                    "test_stems_match": "",
                    "question_ids_and_answer_positions_match": "",
                }
            )

        topic_parity = all(topic_sets[locale] == topic_sets["az"] for locale in LANGUAGES)
        test_parity = all(test_sets[locale] == test_sets["az"] for locale in LANGUAGES)
        assessment_parity = all(locales[locale] == locales["az"] for locale in LANGUAGES)
        for row in report:
            if row["course"] == course_id:
                row["topic_stems_match"] = "PASS" if topic_parity else "FAIL"
                row["test_stems_match"] = "PASS" if test_parity else "FAIL"
                row["question_ids_and_answer_positions_match"] = (
                    "PASS" if assessment_parity else "FAIL"
                )
        if not topic_parity:
            errors.append(f"{course_id}: topic stem sets differ across locales")
        if not test_parity:
            errors.append(f"{course_id}: test stem sets differ across locales")
        if not assessment_parity:
            errors.append(f"{course_id}: question IDs or answer positions differ across locales")

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(report)

    print(f"Wrote {len(report)} locale rows to {output}")
    for course_id in dict.fromkeys(row["course"] for row in report):
        rows = [row for row in report if row["course"] == course_id]
        print(
            f"{course_id}: {rows[0]['indexed_topics']} topics, "
            f"{rows[0]['indexed_tests']} tests, "
            f"{rows[0]['indexed_questions']} indexed questions per locale; "
            f"{sum(row['indexed_explanation_equals_answer'] for row in rows)} "
            "indexed explanation=answer items across locales"
        )
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
