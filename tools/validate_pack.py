#!/usr/bin/env python3
"""Validate course-pack structure and cross-file references."""

from __future__ import annotations

import argparse
import collections
import shutil
import subprocess
import json
import re
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


LANGUAGES = ("az", "tr", "en", "ru")
SNAKE_CASE = re.compile(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+){1,}\b")
SNAKE_CASE_CODE_LINE = re.compile(
    r"""^\s*(?:
        [A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*(?:\s*\(.*\))?;?
        | (?:from|import)\s+[A-Za-z0-9_.]+\s+(?:import\s+)?[A-Za-z0-9_.,* ]+
        | (?:if|elif|for|while|def|class|return|let|const|int|void|auto)\b.*
        | [A-Za-z_*][A-Za-z0-9_*]*\s+[A-Za-z_]\w*\s*=.*
    )\s*$""",
    re.VERBOSE,
)
CYRILLIC = re.compile(r"[\u0400-\u04ff]")
ENGLISH_NON_ENGLISH_TERMS = re.compile(
    r"\b(?:dersin amacı|konu anlatımı|öğreneceksiniz|bu dərsdə|"
    r"mövzusunu|öyrənəcəksiniz)\b",
    re.IGNORECASE,
)


class Validator:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.topic_files: dict[str, dict[str, Any]] = {}
        self.test_files: dict[str, dict[str, Any]] = {}
        self.topic_signatures: dict[str, int] = {}
        self.final_test_paths: set[str] = set()
        self.published_course_ids: set[str] = set()
        self.unreferenced_topic_paths: set[str] = set()
        self.unreferenced_test_paths: set[str] = set()

    def error(self, message: str) -> None:
        self.errors.append(message)

    def read_json(self, path: Path) -> Any:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            self.error(f"{path.relative_to(self.root)}: invalid JSON/UTF-8: {exc}")
            return None

    def load_resources(self) -> None:
        catalog = self.read_json(self.root / "catalog.json")
        courses = catalog.get("programmingLanguages") if isinstance(catalog, dict) else None
        topic_paths: set[str] = set()
        test_paths: set[str] = set()
        if isinstance(courses, list):
            self.published_course_ids = {
                str(course["id"])
                for course in courses
                if isinstance(course, dict) and isinstance(course.get("id"), str)
            }
            for course in courses:
                if not isinstance(course, dict):
                    continue
                course_id = course.get("id")
                indexes = course.get("courseIndexes")
                if not isinstance(course_id, str) or not isinstance(indexes, dict):
                    continue
                for index_path in indexes.values():
                    if not isinstance(index_path, str):
                        continue
                    index = self.read_json(self.root / index_path)
                    if not isinstance(index, dict):
                        continue
                    locale = Path(index_path).parts[-2]
                    categories = index.get("categories", [])
                    pending = list(categories) if isinstance(categories, list) else []
                    while pending:
                        category = pending.pop()
                        if not isinstance(category, dict):
                            continue
                        topics = category.get("topics", [])
                        if isinstance(topics, list):
                            for topic in topics:
                                if not isinstance(topic, dict):
                                    continue
                                topic_file = topic.get("file")
                                if isinstance(topic_file, str):
                                    topic_paths.add(topic_file)
                                test_id = topic.get("testId")
                                if isinstance(test_id, str) and test_id:
                                    test_paths.add(
                                        (Path("courses") / course_id / locale / "tests" / f"{test_id}.json").as_posix()
                                    )
                        children = category.get("categories", [])
                        if isinstance(children, list):
                            pending.extend(children)
                    final_ids = self._final_test_ids(index)
                    for test_id in final_ids:
                        test_paths.add(
                            (Path("courses") / course_id / locale / "tests" / f"{test_id}.json").as_posix()
                        )

        try:
            root = ET.parse(self.root / "index.xml").getroot()
        except (OSError, ET.ParseError):
            root = None
        if root is not None:
            for entry in root.iter("topic"):
                topic_file = entry.get("file")
                if isinstance(topic_file, str) and topic_file:
                    topic_paths.add(topic_file)
                test_id = entry.get("test")
                if not test_id or not topic_file:
                    continue
                parts = Path(topic_file).parts
                if len(parts) >= 4:
                    test_paths.add(
                        (Path("courses") / parts[1] / parts[2] / "tests" / f"{test_id}.json").as_posix()
                    )

        for relative_path in sorted(topic_paths):
            path = self.root / relative_path
            if not path.is_file():
                continue
            data = self.read_json(path)
            if isinstance(data, dict):
                self.topic_files[relative_path] = data
        for relative_path in sorted(test_paths):
            path = self.root / relative_path
            if not path.is_file():
                continue
            data = self.read_json(path)
            if isinstance(data, dict):
                self.test_files[relative_path] = data
        for directory, unreferenced in (
            ("topics", self.unreferenced_topic_paths),
            ("tests", self.unreferenced_test_paths),
        ):
            for path in self.root.glob(f"courses/*/*/{directory}/*.json"):
                relative = path.relative_to(self.root).as_posix()
                if Path(relative).parts[1] in self.published_course_ids and relative not in (
                    topic_paths if directory == "topics" else test_paths
                ):
                    unreferenced.add(relative)
        if self.unreferenced_topic_paths or self.unreferenced_test_paths:
            self.warnings.append(
                "unreferenced published-course files excluded from active-index validation: "
                f"{len(self.unreferenced_topic_paths)} topics, "
                f"{len(self.unreferenced_test_paths)} tests"
            )

        for path in sorted(self.root.rglob("*.json")):
            if any(part in {"topics", "tests"} for part in path.parts):
                continue
            self.read_json(path)

    def validate_xml_and_references(self) -> None:
        xml_path = self.root / "index.xml"
        try:
            tree = ET.parse(xml_path)
        except (OSError, ET.ParseError) as exc:
            self.error(f"index.xml: invalid XML: {exc}")
            return

        topics = list(tree.getroot().iter("topic"))
        xml_topics_by_id = {
            entry.get("id"): entry
            for entry in topics
            if entry.get("id")
        }
        topic_ids: collections.Counter[str] = collections.Counter()
        test_ids: collections.Counter[str] = collections.Counter()
        referenced_topics: set[str] = set()
        referenced_tests: set[str] = set()
        index_topic_ids: dict[str, str] = {}
        for entry in topics:
            topic_id = entry.get("id", "")
            test_id = entry.get("test") or None
            file_name = entry.get("file", "")
            topic_ids[topic_id] += 1
            if test_id is not None:
                test_ids[test_id] += 1
            if not topic_id or not file_name:
                self.error(f"index.xml: topic has missing id/file: {ET.tostring(entry, encoding='unicode')}")
                continue

            topic_path = self.root / file_name
            if not topic_path.is_file():
                self.error(f"index.xml: missing topic file {file_name}")
                continue
            referenced_topics.add(file_name)
            topic = self.topic_files.get(file_name)
            index_topic_ids[topic_id] = file_name
            if topic is None:
                continue
            if topic.get("id") != topic_id:
                self.error(f"{file_name}: topic id {topic.get('id')!r} != index id {topic_id!r}")
            if topic.get("testId") != test_id:
                self.error(f"{file_name}: testId {topic.get('testId')!r} != index test {test_id!r}")
            if test_id is None:
                continue
            test_path = self.root / "courses" / Path(file_name).parts[1] / Path(file_name).parts[2] / "tests" / f"{test_id}.json" if len(Path(file_name).parts) >= 4 else self.root / f"{test_id}.json"
            if not test_path.is_file():
                self.error(f"index.xml: missing test file {test_path.relative_to(self.root)}")
                continue
            test_file_name = test_path.relative_to(self.root).as_posix()
            referenced_tests.add(test_file_name)
            test = self.test_files.get(test_file_name)
            if test is None:
                continue
            if test.get("id") != test_id:
                self.error(f"{test_file_name}: id {test.get('id')!r} != index test {test_id!r}")

        for topic_id, count in topic_ids.items():
            if count > 1:
                self.error(f"index.xml: topic id {topic_id!r} occurs {count} times")
        for test_id, count in test_ids.items():
            if count > 1:
                self.error(f"index.xml: test id {test_id!r} occurs {count} times")

        all_topics = set(self.topic_files)
        for path in sorted(all_topics - referenced_topics):
            self.error(f"orphan topic file: {path}")
        for path in sorted(referenced_topics - all_topics):
            self.error(f"referenced topic not loaded: {path}")

        topic_ids_json: collections.Counter[str] = collections.Counter()
        for path, topic in self.topic_files.items():
            self.validate_topic(path, topic)
            parts = Path(path).parts
            locale = parts[2]
            topic_id = topic.get("id")
            if isinstance(topic_id, str):
                topic_ids_json[topic_id] += 1
            if isinstance(topic_id, str) and not topic_id.endswith(f"_{locale}"):
                self.error(f"{path}: topic id must end in _{locale}")
            test_id = topic.get("testId")
            if isinstance(test_id, str):
                test_path = f"courses/{parts[1]}/{locale}/tests/{test_id}.json"
                if test_path not in self.test_files:
                    self.error(f"{path}: testId has no test file: {test_path}")
        self.validate_catalog_course_indexes(xml_topics_by_id)
        test_ids_json: collections.Counter[str] = collections.Counter()
        for path, test in self.test_files.items():
            parts = Path(path).parts
            locale = parts[2]
            test_id = test.get("id")
            if isinstance(test_id, str):
                test_ids_json[test_id] += 1
            if isinstance(test_id, str) and not test_id.endswith(f"_{locale}"):
                self.error(f"{path}: test id must end in _{locale}")
            course = parts[1]
            is_final_test = path in self.final_test_paths
            expected_topic_id = None if is_final_test else self._topic_id_for_test(path)
            valid_topic_ids = {
                str(topic.get("id"))
                for topic_path, topic in self.topic_files.items()
                if Path(topic_path).parts[1:3] == (course, locale)
                and isinstance(topic.get("id"), str)
            }
            self.validate_test(
                path,
                test,
                expected_topic_id,
                is_final_test=is_final_test,
                valid_topic_ids=valid_topic_ids,
            )
        for topic_id, count in topic_ids_json.items():
            if count > 1:
                self.error(f"topic JSON id {topic_id!r} occurs {count} times")
        for test_id, count in test_ids_json.items():
            if count > 1:
                self.error(f"test JSON id {test_id!r} occurs {count} times")
        self.validate_versions()
        self.validate_locale_parity()

    def validate_catalog_course_indexes(
        self, xml_topics_by_id: dict[str, ET.Element]
    ) -> None:
        catalog = self.read_json(self.root / "catalog.json")
        courses = catalog.get("programmingLanguages") if isinstance(catalog, dict) else None
        if not isinstance(courses, list):
            self.error("catalog.json: programmingLanguages must be a list")
            return

        self.published_course_ids = {
            str(course.get("id"))
            for course in courses
            if isinstance(course, dict) and isinstance(course.get("id"), str)
        }
        for course in courses:
            if not isinstance(course, dict):
                self.error("catalog.json: course entry must be an object")
                continue
            course_id = course.get("id", "<unknown>")
            if not isinstance(course_id, str):
                self.error("catalog.json: course id must be a string")
                continue
            indexes = course.get("courseIndexes")
            if not isinstance(indexes, dict):
                self.error(f"catalog.json: course {course_id!r} has no courseIndexes mapping")
                continue
            for locale, index_path in indexes.items():
                if not isinstance(index_path, str):
                    self.error(f"catalog.json: course {course_id!r} has an invalid {locale!r} index path")
                    continue
                index = self.read_json(self.root / index_path)
                if not isinstance(index, dict):
                    continue
                locale = Path(index_path).parts[-2]
                for final_test_id in self._final_test_ids(index):
                    final_path = (
                        Path("courses")
                        / course_id
                        / locale
                        / "tests"
                        / f"{final_test_id}.json"
                    ).as_posix()
                    self.final_test_paths.add(final_path)
                    if not (self.root / final_path).is_file():
                        self.error(f"{index_path}: missing final test file {final_path}")
                categories = index.get("categories")
                if not isinstance(categories, list):
                    self.error(f"{index_path}: categories must be a list")
                    continue
                pending = list(categories)
                while pending:
                    category = pending.pop()
                    if not isinstance(category, dict):
                        self.error(f"{index_path}: category entries must be objects")
                        continue
                    entries = category.get("topics", [])
                    if isinstance(entries, list):
                        for topic in entries:
                            if not isinstance(topic, dict):
                                self.error(f"{index_path}: topic entries must be objects")
                                continue
                            topic_id = topic.get("id")
                            xml_entry = (
                                xml_topics_by_id.get(topic_id)
                                if isinstance(topic_id, str)
                                else None
                            )
                            if xml_entry is None:
                                self.error(
                                    f"{index_path}: topic {topic_id!r} is missing from index.xml"
                                )
                                continue
                            if (
                                xml_entry.get("file") != topic.get("file")
                                or (xml_entry.get("test") or None) != topic.get("testId")
                            ):
                                self.error(
                                    f"{index_path}: topic {topic_id!r} file/test differs from index.xml"
                                )
                    else:
                        self.error(f"{index_path}: category topics must be a list")
                    children = category.get("categories", [])
                    if isinstance(children, list):
                        pending.extend(children)
                    else:
                        self.error(f"{index_path}: nested categories must be a list")
        self.validate_final_exam_locale_parity()

    @staticmethod
    def _final_test_ids(index: dict[str, Any]) -> set[str]:
        final_ids: set[str] = set()
        program_test_id = index.get("programTestId")
        if isinstance(program_test_id, str) and program_test_id:
            final_ids.add(program_test_id)

        categories = index.get("categories", [])
        pending = list(categories) if isinstance(categories, list) else []
        while pending:
            category = pending.pop()
            if not isinstance(category, dict):
                continue
            topics = category.get("topics", [])
            if isinstance(topics, list):
                for topic in topics:
                    if not isinstance(topic, dict):
                        continue
                    test_id = topic.get("testId")
                    if isinstance(test_id, str) and (
                        "program_test" in test_id or "course_exam" in test_id
                    ):
                        final_ids.add(test_id)
            children = category.get("categories", [])
            if isinstance(children, list):
                pending.extend(children)
        return final_ids

    def validate_final_exam_locale_parity(self) -> None:
        groups: dict[str, list[tuple[str, dict[str, Any]]]] = collections.defaultdict(list)
        for path in self.final_test_paths:
            test = self.test_files.get(path)
            parts = Path(path).parts
            if test is None or len(parts) != 5:
                continue
            test_id = str(test.get("id", ""))
            normalized_id = re.sub(r"_(az|tr|en|ru)$", "", test_id)
            groups[f"{parts[1]}/{normalized_id}"].append((parts[2], test))

        for label, entries in groups.items():
            by_language = {language: test for language, test in entries}
            if set(by_language) != set(LANGUAGES):
                self.error(
                    f"final exam locale set is incomplete: {label}: "
                    f"found {sorted(by_language)}"
                )
                continue
            signatures = []
            for language in LANGUAGES:
                questions = by_language[language].get("questions", [])
                if not isinstance(questions, list):
                    signatures.append((language, (), ()))
                    continue
                question_ids = tuple(
                    question.get("id")
                    for question in questions
                    if isinstance(question, dict)
                )
                answer_positions = tuple(
                    question.get("options", []).index(question.get("answer"))
                    if isinstance(question, dict)
                    and isinstance(question.get("options"), list)
                    and question.get("answer") in question["options"]
                    else -1
                    for question in questions
                    if isinstance(question, dict)
                )
                signatures.append((language, question_ids, answer_positions))
            if len({question_ids for _, question_ids, _ in signatures}) > 1:
                self.error(f"final exam question IDs differ across locales: {label}")
            if len({positions for _, _, positions in signatures}) > 1:
                self.error(f"final exam answer positions differ across locales: {label}")

    def _topic_id_for_test(self, test_path: str) -> str:
        test = self.test_files[test_path]
        questions = test.get("questions")
        if isinstance(questions, list) and questions and isinstance(questions[0], dict):
            return str(questions[0].get("topicId", ""))
        return ""

    def validate_versions(self) -> None:
        meta = self.read_json(self.root / "meta.json")
        changelog = self.read_json(self.root / "changelog.json")
        try:
            index = ET.parse(self.root / "index.xml").getroot()
        except (OSError, ET.ParseError):
            return
        versions = {
            "meta.json": meta.get("version") if isinstance(meta, dict) else None,
            "index.xml": index.get("version"),
            "changelog.currentVersion": changelog.get("currentVersion") if isinstance(changelog, dict) else None,
        }
        entries = changelog.get("entries") if isinstance(changelog, dict) else None
        versions["changelog.newestEntry"] = (
            entries[0].get("version")
            if isinstance(entries, list) and entries and isinstance(entries[0], dict)
            else None
        )
        if len(set(versions.values())) != 1:
            self.error(f"release versions do not match: {versions}")

    def validate_test(
        self,
        path: str,
        test: dict[str, Any],
        topic_id: str | None,
        *,
        is_final_test: bool = False,
        valid_topic_ids: set[str] | None = None,
    ) -> None:
        missing = [key for key in ("id", "title", "questions") if key not in test]
        if missing:
            self.error(f"{path}: missing required test fields {missing}")
        questions = test.get("questions")
        if not isinstance(questions, list):
            self.error(f"{path}: questions must be an array")
            return
        if is_final_test and len(questions) != 100:
            self.error(f"{path}: final exam must contain exactly 100 questions, found {len(questions)}")
        question_ids: set[str] = set()
        prompts: set[str] = set()
        for index, question in enumerate(questions):
            label = f"{path}: questions[{index}]"
            if not isinstance(question, dict):
                self.error(f"{label}: question must be an object")
                continue
            required = ("id", "topicId", "type", "prompt", "options", "answer", "explanation")
            missing = [key for key in required if key not in question]
            if missing:
                self.error(f"{label}: missing required question fields {missing}")
            options = question.get("options")
            if not isinstance(options, list) or len(options) < 3:
                self.error(f"{label}: options must contain at least three choices")
                continue
            if len(options) != len(set(map(str, options))):
                self.error(f"{label}: options are not unique")
            if is_final_test:
                normalized_options = [
                    re.sub(r"\s+", " ", str(option)).strip().casefold()
                    for option in options
                ]
                if len(normalized_options) != len(set(normalized_options)):
                    self.error(f"{label}: final-exam options contain case-insensitive duplicates")
            if question.get("answer") not in options:
                self.error(f"{label}: answer is not one of the options")
            if question.get("explanation") == question.get("answer"):
                self.error(f"{label}: explanation duplicates the answer")
            if topic_id is not None and question.get("topicId") != topic_id:
                self.error(f"{label}: topicId {question.get('topicId')!r} != {topic_id!r}")
            if is_final_test:
                question_id = question.get("id")
                if isinstance(question_id, str):
                    if question_id in question_ids:
                        self.error(f"{label}: duplicate final-exam question id {question_id!r}")
                    question_ids.add(question_id)
                normalized_prompt = re.sub(
                    r"\s+", " ", str(question.get("prompt", ""))
                ).strip().casefold()
                if normalized_prompt in prompts:
                    self.error(f"{label}: duplicate final-exam prompt")
                prompts.add(normalized_prompt)
                if valid_topic_ids is not None and question.get("topicId") not in valid_topic_ids:
                    self.error(
                        f"{label}: final-exam topicId {question.get('topicId')!r} "
                        "does not reference a course topic"
                    )
                explanation = str(question.get("explanation", "")).strip()
                if re.fullmatch(
                    r"(?i)(?:recall the (?:main )?idea(?: from this lesson)?\.?|"
                    r"place(?:holder)?(?: explanation)?\.?|todo\.?|tbd\.?)",
                    explanation,
                ):
                    self.error(f"{label}: final-exam explanation is a placeholder")

    def validate_topic(self, path: str, topic: dict[str, Any]) -> None:
        required = ("id", "title", "difficulty", "sources", "estimatedMinutes", "spans")
        missing = [key for key in required if key not in topic]
        if missing:
            self.error(f"{path}: missing required topic fields {missing}")
        spans = topic.get("spans")
        if not isinstance(spans, list):
            self.error(f"{path}: spans must be an array")
            return
        for index, span in enumerate(spans):
            if not isinstance(span, dict) or not span.get("type"):
                self.error(f"{path}: spans[{index}] has no type")
                continue
            if span.get("type") == "image":
                image_path = span.get("path")
                if not image_path:
                    self.error(f"{path}: spans[{index}] image has no path")
                elif not (self.root / image_path).is_file():
                    self.error(f"{path}: spans[{index}] image path does not exist: {image_path}")
                if not str(span.get("alt", "")).strip():
                    self.error(f"{path}: spans[{index}] image alt is empty")
        if topic.get("requires_visual") and not any(
            isinstance(span, dict) and span.get("type") in {"image", "diagram"}
            for span in spans
        ):
            self.error(f"{path}: requires_visual set without image/diagram span")

        locale = Path(path).parts[2]
        visible: list[str] = [str(topic.get("title", ""))]
        code_count = 0
        code_identifiers: set[str] = set()
        for span in spans:
            if not isinstance(span, dict):
                continue
            span_type = str(span.get("type", ""))
            if span_type == "code":
                code_count += 1
                code_identifiers.update(
                    SNAKE_CASE.findall(str(span.get("code", "")))
                )
            else:
                for key in ("text", "title", "description", "alt", "label", "caption"):
                    if isinstance(span.get(key), str):
                        value = span[key]
                        if key == "text":
                            code_identifiers.update(
                                identifier
                                for snippet in re.findall(r"`([^`]+)`", value)
                                for identifier in SNAKE_CASE.findall(snippet)
                            )
                            value = "\n".join(
                                ""
                                if SNAKE_CASE.search(line)
                                and SNAKE_CASE_CODE_LINE.fullmatch(line)
                                else line
                                for line in value.splitlines()
                            )
                        visible.append(value)
        text = "\n".join(visible)
        if locale in {"az", "tr", "en"} and CYRILLIC.search(text):
            self.error(f"{path}: Cyrillic character in {locale.upper()} visible text")
        if locale == "tr" and "ə" in text.lower():
            self.error(f"{path}: Azerbaijani 'ə' found in Turkish visible text")
        if locale == "en" and ENGLISH_NON_ENGLISH_TERMS.search(text):
            self.error(f"{path}: likely Turkish/Azerbaijani text in English visible text")
        visible_without_standard_names = text
        visible_without_standard_names = re.sub(
            r"https?://\S+", "", visible_without_standard_names
        )
        for standard_name in (
            "std::out_of_range",
            "std::numeric_limits",
            "std::unique_ptr",
            "unique_ptr",
            "std::make_unique",
            "std::shared_ptr",
            "shared_ptr",
            "std::make_shared",
            "make_shared",
            "std::runtime_error",
            "runtime_error",
            "reinterpret_cast",
            "std::bad_alloc",
            "std::count_if",
            "count_if",
            "std::for_each",
            "for_each",
            "std::invalid_argument",
            "invalid_argument",
            "static_assert",
            "uint32_t",
            "string_view",
            "add_executable",
            "add_library",
            "find_package",
            "compile_commands",
            "target_include_directories",
            "target_link_libraries",
            "no_std",
        ):
            visible_without_standard_names = visible_without_standard_names.replace(
                standard_name, ""
            )
        visible_without_standard_names = re.sub(
            r"`[^`]*`", "", visible_without_standard_names
        )
        for identifier in code_identifiers:
            visible_without_standard_names = re.sub(
                rf"\b{re.escape(identifier)}\b",
                "",
                visible_without_standard_names,
            )
        if SNAKE_CASE.search(visible_without_standard_names):
            self.error(f"{path}: snake_case identifier may be visible to learners")

        self.topic_signatures[path] = code_count

    def validate_locale_parity(self) -> None:
        groups: dict[tuple[str, str], list[tuple[str, str, dict[str, Any]]]] = collections.defaultdict(list)
        for path, topic in self.topic_files.items():
            parts = Path(path).parts
            if len(parts) != 5:
                continue
            groups[(parts[1], parts[4])].append((parts[2], path, topic))
        for (course, filename), entries in groups.items():
            by_language = {language: (path, topic) for language, path, topic in entries}
            if set(by_language) != set(LANGUAGES):
                self.error(
                    f"locale topic set is incomplete: {course}/{filename}: "
                    f"found {sorted(by_language)}"
                )
            if len(by_language) < 2:
                continue
            signatures: list[tuple[str, int]] = []
            question_counts = []
            question_ids = []
            answer_positions = []
            for language in LANGUAGES:
                item = by_language.get(language)
                if item is None:
                    continue
                path, topic = item
                code_count = self.topic_signatures.get(path, 0)
                signatures.append((language, code_count))
                test_path = f"courses/{course}/{language}/tests/{topic.get('testId', '')}.json"
                test = self.test_files.get(test_path)
                questions = test.get("questions", []) if test else []
                question_counts.append((language, len(questions) if test else -1))
                question_ids.append(
                    (language, tuple(q.get("id") for q in questions if isinstance(q, dict)))
                )
                answer_positions.append(
                    (
                        language,
                        tuple(
                            q.get("options", []).index(q.get("answer"))
                            if isinstance(q, dict)
                            and isinstance(q.get("options"), list)
                            and q.get("answer") in q["options"]
                            else -1
                            for q in questions
                        ),
                    )
                )
            code_counts = {
                count
                for _, count in signatures
            }
            if len(code_counts) > 1:
                self.error(f"locale code-span count differs: {course}/{filename}")
            if len({count for _, count in question_counts}) > 1:
                self.error(f"locale question-count differs: {course}/{filename}: {question_counts}")
            if len({ids for _, ids in question_ids}) > 1:
                self.error(f"locale question IDs/order differs: {course}/{filename}")
            if len({positions for _, positions in answer_positions}) > 1:
                self.error(f"locale correct-answer positions differ: {course}/{filename}")

    def validate_native_examples(self) -> None:
        toolchains = {
            "c": ("gcc", "c17", ".c"),
            "cpp": ("g++", "c++20", ".cpp"),
        }
        compilers: dict[str, str] = {}
        for course, (executable, _, _) in toolchains.items():
            path = shutil.which(executable)
            if path is None:
                self.error(f"native example validation requires {executable}")
            else:
                compilers[course] = path

        with tempfile.TemporaryDirectory(prefix="course-pack-native-") as temp_dir:
            temp_path = Path(temp_dir)
            for topic_path, topic in self.topic_files.items():
                course = Path(topic_path).parts[1]
                toolchain = toolchains.get(course)
                compiler = compilers.get(course)
                if toolchain is None or compiler is None:
                    continue
                _, standard, suffix = toolchain
                for index, span in enumerate(topic.get("spans", [])):
                    if (
                        not isinstance(span, dict)
                        or span.get("type") != "code"
                        or span.get("language") != course
                    ):
                        continue
                    source = temp_path / f"example-{index}{suffix}"
                    source.write_text(str(span.get("code", "")), encoding="utf-8")
                    try:
                        result = subprocess.run(
                            [
                                compiler,
                                f"-std={standard}",
                                "-Wall",
                                "-Wextra",
                                "-Wpedantic",
                                "-Werror",
                                "-fsyntax-only",
                                str(source),
                            ],
                            capture_output=True,
                            text=True,
                            check=False,
                            timeout=30,
                        )
                    except (OSError, subprocess.TimeoutExpired) as exc:
                        self.error(
                            f"{topic_path}: code span {index} compile failed to run: {exc}"
                        )
                        continue
                    if result.returncode:
                        self.error(
                            f"{topic_path}: code span {index} does not compile: "
                            f"{result.stdout}{result.stderr}"
                        )

    def run(self) -> int:
        self.load_resources()
        self.validate_xml_and_references()
        self.validate_native_examples()
        try:
            diff_check = subprocess.run(
                ["git", "diff", "--check"],
                cwd=self.root,
                capture_output=True,
                text=True,
                check=False,
            )
        except OSError as exc:
            self.error(f"git diff --check could not run: {exc}")
        else:
            if diff_check.returncode:
                self.error(f"git diff --check failed: {diff_check.stdout}{diff_check.stderr}")
        print(f"JSON topic files: {len(self.topic_files)}")
        print(f"JSON test files: {len(self.test_files)}")
        print(
            "Unreferenced topic/test files: "
            f"{len(self.unreferenced_topic_paths)}/{len(self.unreferenced_test_paths)}"
        )
        print(f"Errors: {len(self.errors)}")
        for message in self.errors[:100]:
            print(f"ERROR: {message}")
        if len(self.errors) > 100:
            print(f"... {len(self.errors) - 100} additional errors omitted")
        for message in self.warnings:
            print(f"WARNING: {message}")
        return 1 if self.errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    return Validator(args.root.resolve()).run()


if __name__ == "__main__":
    sys.exit(main())
