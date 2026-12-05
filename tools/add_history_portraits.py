#!/usr/bin/env python3
"""Add verified, openly licensed portraits to the matching course introductions."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
PORTRAITS: dict[str, dict[str, Any]] = {
    "embedded": {
        "topic": "arduino_mcu_basics.json",
        "path": "images/course_photo_massimo_banzi.jpg",
        "creator": "liftconferencephotos; photograph by Ivo Näpflin",
        "license": "CC BY 2.0",
        "source": "https://commons.wikimedia.org/wiki/File:Massimo_Banzi_(8457266089).jpg",
        "licenseUrl": "https://creativecommons.org/licenses/by/2.0/",
        "alt": {
            "az": "Arduino-nun həmtəsisçisi Massimo Banzi, 2013",
            "tr": "Arduino'nun kurucu ortağı Massimo Banzi, 2013",
            "en": "Arduino co-founder Massimo Banzi, 2013",
            "ru": "Сооснователь Arduino Массимо Банци, 2013 год",
        },
        "caption": {
            "az": "Massimo Banzi, Lift Conference, 2013",
            "tr": "Massimo Banzi, Lift Conference, 2013",
            "en": "Massimo Banzi at Lift Conference, 2013",
            "ru": "Массимо Банци на Lift Conference, 2013 год",
        },
    },
    "sql": {
        "topic": "001_sql_origin.json",
        "path": "images/course_photo_don_chamberlin.jpg",
        "creator": "Dicklyon",
        "license": "CC BY-SA 4.0",
        "source": "https://commons.wikimedia.org/wiki/File:Don_Chamberlin.jpg",
        "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
        "alt": {
            "az": "SQL dilinin həmmüəllifi Donald Chamberlin",
            "tr": "SQL'in ortak yaratıcısı Donald Chamberlin",
            "en": "SQL co-creator Donald Chamberlin",
            "ru": "Соавтор SQL Дональд Чемберлин",
        },
        "caption": {
            "az": "Donald Chamberlin, Computer History Museum, 2009",
            "tr": "Donald Chamberlin, Computer History Museum, 2009",
            "en": "Donald Chamberlin at the Computer History Museum, 2009",
            "ru": "Дональд Чемберлин в Музее компьютерной истории, 2009 год",
        },
    },
}


def add_portrait(course: str, portrait: dict[str, Any]) -> None:
    for locale in LOCALES:
        path = ROOT / "courses" / course / locale / "topics" / portrait["topic"]
        topic = json.loads(path.read_text(encoding="utf-8"))
        spans: list[dict[str, Any]] = topic["spans"]
        if not any(span.get("path") == portrait["path"] for span in spans):
            image_span = {
                "type": "image",
                "path": portrait["path"],
                "alt": portrait["alt"][locale],
                "caption": portrait["caption"][locale],
                "creator": portrait["creator"],
                "license": portrait["license"],
                "source": portrait["source"],
                "licenseUrl": portrait["licenseUrl"],
            }
            insert_at = next(
                (
                    index
                    for index, span in enumerate(spans)
                    if span.get("type") != "image"
                ),
                len(spans),
            )
            spans.insert(insert_at, image_span)
        sources = topic.setdefault("sources", [])
        if portrait["source"] not in sources:
            sources.append(portrait["source"])
        path.write_text(
            json.dumps(topic, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )


def main() -> None:
    for course, portrait in PORTRAITS.items():
        add_portrait(course, portrait)


if __name__ == "__main__":
    main()
