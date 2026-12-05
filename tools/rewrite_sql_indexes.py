import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://www.sqlite.org/eqp.html",
    "https://www.postgresql.org/docs/current/using-explain.html",
    "https://use-the-index-luke.com/sql/anatomy",
]

CONTENT = {
    "en": {
        "title": "Indexes and EXPLAIN",
        "scene": "A monthly report filters a large enrollment table by `student_id` and slows down as the table grows. Adding an index may reduce the rows that must be examined, but it also costs storage and makes writes do extra work.",
        "model": "Think of a table scan as checking rows one by one. An index is a separate, ordered lookup structure—often a B-tree—that maps key values to row locations. The planner estimates whether using it is cheaper; table size, selectivity, statistics, and the engine all matter.",
        "step1": "Start with the actual question and a small table. Without a suitable index, the engine may inspect each row; for a tiny table that simple scan can still be the fastest choice.",
        "code1": "CREATE TABLE enrollments (student_id INTEGER, course_id TEXT);\nINSERT INTO enrollments VALUES (7, 'SQL'), (8, 'C'), (7, 'Rust');\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "step2": "Create an index on the filtered column, then ask the engine for the plan again. Look for an indexed search rather than assuming one exact plan string; a planner is allowed to prefer a scan when that costs less.",
        "code2": "CREATE INDEX idx_enrollments_student\nON enrollments(student_id);\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "edge": "An index is not a promise of speed: it can be ignored, consume disk, and slow INSERT/UPDATE/DELETE. A composite index on `(student_id, course_id)` is usually most useful when a query filters by the leading `student_id`; it may not help a query filtering only by `course_id`.",
        "activity": "Predict which query can use `(student_id, course_id)` by its leading column. Then compare `EXPLAIN QUERY PLAN` before and after the index on a realistic table; explain why the result may still say SCAN for three rows.",
        "rules": ["Measure before adding an index.", "Index columns used often in selective filters or joins.", "Check the plan on representative data.", "Account for storage and write costs.", "For composite indexes, reason from the leftmost column onward."],
        "diagram": "table rows ──scan──→ test each row\nindex key ──lookup──→ candidate row locations ──→ fetch matching rows",
        "terms_heading": "Terms first introduced here",
        "terms_text": "`Query plan` — the engine's chosen execution strategy; `EXPLAIN QUERY PLAN`. `Selectivity` — how small a fraction of rows a condition matches; a selective filter can make an index more useful.",
        "glossary": [
            ("Query plan", "The execution strategy selected by a database engine.", "It shows whether the engine scans a table, searches an index, or chooses another operation.", "EXPLAIN QUERY PLAN SELECT course_id FROM enrollments WHERE student_id = 7;"),
            ("Selectivity", "The fraction of rows that match a filter.", "A filter matching few rows is more likely to benefit from an index than one matching most rows.", "WHERE student_id = 7"),
        ],
        "quiz": [
            "An index can narrow the candidate rows for an equality filter, but the planner weighs selectivity, table size, statistics, and maintenance cost.",
            "Compare a real plan and measured workload before adding an index; each index consumes storage and adds work to writes.",
            "A composite index is ordered by its leading columns; `(student_id, course_id)` naturally supports a lookup starting with `student_id`.",
            "For a small table, checking every row may cost less than using an index. The planner chooses based on estimated cost.",
        ],
    },
    "az": {
        "title": "İndekslər və EXPLAIN",
        "scene": "Aylıq hesabat böyüyən qeydiyyat cədvəlini `student_id` üzrə süzür və getdikcə ləngiyir. İndeks yoxlanılan sətirləri azalda bilər, amma yaddaş tutur və yazma əməliyyatlarına əlavə iş gətirir.",
        "model": "Cədvəl skanı sətirləri bir-bir yoxlamağa bənzəyir. İndeks açar dəyərini sətir mövqeyinə bağlayan ayrıca sıralanmış quruluşdur; çox vaxt B-ağacdan istifadə olunur. Sorğu planlayıcısı onun sərfəli olub-olmadığını təxmin edir; cədvəlin ölçüsü, seçicilik, statistika və verilənlər bazası mühərriki nəticəyə təsir edir.",
        "step1": "Əvvəl real sorğunu və kiçik cədvəli qur. Uyğun indeks yoxdursa mühərrik hər sətri yoxlaya bilər; cəmi bir neçə sətir olduqda bu sadə skan yenə daha sürətli ola bilər.",
        "code1": "CREATE TABLE enrollments (student_id INTEGER, course_id TEXT);\nINSERT INTO enrollments VALUES (7, 'SQL'), (8, 'C'), (7, 'Rust');\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "step2": "Süzgəcdə işlənən sütuna indeks yarat və planı yenidən soruş. Konkret bir plan mətnini gözləmə; planlayıcı skanın daha ucuz olduğunu hesablayarsa indeksdən istifadə etməyə bilər.",
        "code2": "CREATE INDEX idx_enrollments_student\nON enrollments(student_id);\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "edge": "İndeks sürət zəmanəti deyil: istifadə olunmaya, disk tuta və INSERT/UPDATE/DELETE əməliyyatlarını ləngidə bilər. `(student_id, course_id)` birləşik indeksi adətən ilk sütun `student_id` ilə süzən sorğulara kömək edir; yalnız `course_id` ilə süzməyə uyğun olmaya bilər.",
        "activity": "`(student_id, course_id)` indeksinin aparıcı sütunundan istifadə edən sorğunu təxmin et. Sonra real ölçülü cədvəldə indeksdən əvvəl və sonra `EXPLAIN QUERY PLAN` nəticələrini müqayisə et; üç sətirdə niyə SCAN seçilə bilər?",
        "rules": ["İndeks əlavə etməzdən əvvəl ölç.", "Tez-tez seçici süzgəclərdə və JOIN-lərdə işlənən sütunları nəzərdən keçir.", "Planı real məlumat həcmi ilə yoxla.", "Yaddaş və yazma xərclərini də hesabla.", "Birləşik indeksdə soldakı ilk sütunlardan başla."],
        "diagram": "cədvəl sətirləri ──skan──→ hər sətri yoxla\nindeks açarı ──axtarış──→ uyğun sətir mövqeləri ──→ sətirləri oxu",
        "terms_heading": "İlk dəfə işlənən anlayışlar",
        "terms_text": "`Sorğu planı` — mühərrikin seçdiyi icra yolu; `EXPLAIN QUERY PLAN`. `Seçicilik` — şərtə uyğun sətirlərin payı; az sətir qaytaran şərt indeksdən daha çox faydalana bilər.",
        "glossary": [
            ("Sorğu planı", "Verilənlər bazası mühərrikinin seçdiyi icra strategiyası.", "Mühərrikin cədvəli skan etdiyini, indeks axtarışı apardığını və ya başqa əməliyyat seçdiyini göstərir.", "EXPLAIN QUERY PLAN SELECT course_id FROM enrollments WHERE student_id = 7;"),
            ("Seçicilik", "Süzgəcin uyğunlaşdırdığı sətirlərin payı.", "Az sayda sətir qaytaran şərt, çox sətir qaytaran şərtdən indeksə daha çox uyğun ola bilər.", "WHERE student_id = 7"),
        ],
        "quiz": [
            "İndeks bərabərlik şərtində namizəd sətirləri azalda bilər; planlayıcı seçiciliyi, cədvəl ölçüsünü, statistikanı və saxlama xərcini də nəzərə alır.",
            "İndeks yaratmazdan əvvəl real planı və iş yükünü ölç; hər indeks yaddaş tutur və yazma əməliyyatlarına əlavə xərc gətirir.",
            "Birləşik indeks ilk sütunlardan başlayaraq sıralanır; `(student_id, course_id)` ilk növbədə `student_id` üzrə axtarışa uyğundur.",
            "Kiçik cədvəldə bütün sətirləri yoxlamaq indeksdən istifadə etməkdən ucuz ola bilər. Mühərrik təxmini xərclərə görə seçim edir.",
        ],
    },
    "tr": {
        "title": "İndeksler ve EXPLAIN",
        "scene": "Aylık rapor, büyüyen kayıt tablosunu `student_id` ile filtreliyor ve giderek yavaşlıyor. İndeks incelenecek satırları azaltabilir; ancak depolama kullanır ve yazma işlemlerine ek iş getirir.",
        "model": "Tablo taraması satırları tek tek denetlemek gibidir. İndeks, anahtar değerini satır konumuna bağlayan ayrı ve sıralı bir yapıdır; çoğu zaman B-ağacı kullanılır. Sorgu planlayıcısı bunun daha ucuz olup olmadığını tahmin eder; tablo boyutu, seçicilik, istatistikler ve veritabanı motoru sonucu etkiler.",
        "step1": "Önce gerçek sorguyu ve küçük bir tabloyu kur. Uygun indeks yoksa motor her satırı inceleyebilir; yalnızca birkaç satır varsa bu basit tarama yine daha hızlı olabilir.",
        "code1": "CREATE TABLE enrollments (student_id INTEGER, course_id TEXT);\nINSERT INTO enrollments VALUES (7, 'SQL'), (8, 'C'), (7, 'Rust');\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "step2": "Filtrede kullanılan sütuna indeks ekle ve planı yeniden incele. Tek bir plan metnini garanti sayma; planlayıcı taramanın daha ucuz olduğuna karar verirse indeksi kullanmayabilir.",
        "code2": "CREATE INDEX idx_enrollments_student\nON enrollments(student_id);\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "edge": "İndeks hız garantisi değildir: kullanılmayabilir, disk alanı tüketir ve INSERT/UPDATE/DELETE işlemlerini yavaşlatabilir. `(student_id, course_id)` bileşik indeksi genellikle öndeki `student_id` ile filtreleyen sorgulara yarar; yalnızca `course_id` ile filtrelemeyi desteklemeyebilir.",
        "activity": "`(student_id, course_id)` indeksinin baştaki sütununu kullanan sorguyu tahmin et. Sonra gerçekçi büyüklükteki tabloda indeks öncesi ve sonrası `EXPLAIN QUERY PLAN` çıktısını karşılaştır; üç satırda neden SCAN seçilebilir?",
        "rules": ["İndeks eklemeden önce ölçüm yap.", "Sık kullanılan seçici filtre ve JOIN sütunlarını değerlendir.", "Planı temsili veriyle incele.", "Depolama ve yazma maliyetini hesaba kat.", "Bileşik indekslerde soldaki ilk sütunlardan başlayarak düşün."],
        "diagram": "tablo satırları ──tarama──→ her satırı denetle\nindeks anahtarı ──arama──→ eşleşen satır konumları ──→ satırları oku",
        "terms_heading": "İlk kez geçen kavramlar",
        "terms_text": "`Sorgu planı` — motorun seçtiği yürütme yolu; `EXPLAIN QUERY PLAN`. `Seçicilik` — koşula uyan satırların oranı; az satır döndüren filtre indeksten daha çok yararlanabilir.",
        "glossary": [
            ("Sorgu planı", "Veritabanı motorunun seçtiği yürütme stratejisi.", "Motorun tabloyu taradığını, indeks araması yaptığını veya başka bir işlem seçtiğini gösterir.", "EXPLAIN QUERY PLAN SELECT course_id FROM enrollments WHERE student_id = 7;"),
            ("Seçicilik", "Bir filtrenin eşleştirdiği satırların oranı.", "Az satır eşleştiren bir koşul, çok satır eşleştirene göre indeksten daha fazla yararlanabilir.", "WHERE student_id = 7"),
        ],
        "quiz": [
            "İndeks eşitlik filtresinde aday satırları azaltabilir; planlayıcı seçiciliği, tablo boyutunu, istatistikleri ve bakım maliyetini birlikte değerlendirir.",
            "İndeks eklemeden önce gerçek planı ve iş yükünü ölç; her indeks alan kullanır ve yazma işlemlerine ek maliyet getirir.",
            "Bileşik indeks baştaki sütunlara göre sıralanır; `(student_id, course_id)` öncelikle `student_id` ile başlayan aramaları destekler.",
            "Küçük tabloda her satırı taramak indeks kullanmaktan daha ucuz olabilir. Motor tahmini maliyete göre seçim yapar.",
        ],
    },
    "ru": {
        "title": "Индексы и EXPLAIN",
        "scene": "Ежемесячный отчёт фильтрует растущую таблицу записей по `student_id` и постепенно замедляется. Индекс может сократить число проверяемых строк, но занимает место и добавляет работу при записи.",
        "model": "Полное сканирование таблицы похоже на проверку строк по одной. Индекс — отдельная упорядоченная структура, связывающая ключ со строками; часто используется B-дерево. Планировщик оценивает, что дешевле; влияют размер таблицы, селективность, статистика и конкретная СУБД.",
        "step1": "Сначала создай таблицу и выполни нужный запрос. Без подходящего индекса движок может проверить каждую строку; для крошечной таблицы такой простой просмотр может быть быстрее.",
        "code1": "CREATE TABLE enrollments (student_id INTEGER, course_id TEXT);\nINSERT INTO enrollments VALUES (7, 'SQL'), (8, 'C'), (7, 'Rust');\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "step2": "Добавь индекс на столбец фильтра и снова запроси план. Не ожидай одну неизменную строку вывода: планировщик может выбрать сканирование, если оно дешевле.",
        "code2": "CREATE INDEX idx_enrollments_student\nON enrollments(student_id);\nEXPLAIN QUERY PLAN\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;\nSELECT course_id\nFROM enrollments\nWHERE student_id = 7;",
        "edge": "Индекс не гарантирует ускорение: оптимизатор может его не использовать; он занимает место и замедляет INSERT/UPDATE/DELETE. Составной индекс `(student_id, course_id)` обычно полезен для запросов с ведущим `student_id`, но может не помочь фильтру только по `course_id`.",
        "activity": "Предскажи, какой запрос использует первый столбец индекса `(student_id, course_id)`. Сравни планы до и после индекса на реалистичной таблице; почему для трёх строк движок может выбрать SCAN?",
        "rules": ["Измеряй результат до добавления индекса.", "Проверяй часто используемые селективные фильтры и JOIN.", "Смотри план на репрезентативных данных.", "Учитывай хранение и цену записи.", "В составном индексе рассуждай от левого столбца."],
        "diagram": "строки таблицы ──сканирование──→ проверить каждую строку\nключ индекса ──поиск──→ подходящие позиции строк ──→ прочитать строки",
        "terms_heading": "Новые термины",
        "terms_text": "`План запроса` — выбранный движком способ выполнения; `EXPLAIN QUERY PLAN`. `Селективность` — доля строк, подходящих под условие; фильтр, возвращающий мало строк, чаще выигрывает от индекса.",
        "glossary": [
            ("План запроса", "Стратегия выполнения, выбранная движком базы данных.", "Показывает, сканирует ли движок таблицу, ищет по индексу или выбирает другую операцию.", "EXPLAIN QUERY PLAN SELECT course_id FROM enrollments WHERE student_id = 7;"),
            ("Селективность", "Доля строк, подходящих под фильтр.", "Условие, выбирающее мало строк, чаще выигрывает от индекса, чем условие, подходящее почти всем строкам.", "WHERE student_id = 7"),
        ],
        "quiz": [
            "Индекс может сузить список строк для равенства, но планировщик учитывает селективность, размер таблицы, статистику и стоимость обслуживания.",
            "Перед добавлением индекса измерь план и реальную нагрузку: каждый индекс занимает место и увеличивает цену записи.",
            "Составной индекс упорядочен по ведущим столбцам; `(student_id, course_id)` поддерживает поиск, начинающийся с `student_id`.",
            "Для маленькой таблицы просмотр всех строк может быть дешевле индекса. Движок выбирает по оценке стоимости.",
        ],
    },
}

QUIZ_PROMPTS = {
    "en": (
        "Which statement gives the core rule for “Indexes and EXPLAIN”?",
        "When applying “Indexes and EXPLAIN” in a project, which action is recommended?",
        "Which implementation detail matters in the “Indexes and EXPLAIN” example?",
        "Which additional constraint or condition should be checked for “Indexes and EXPLAIN”?",
    ),
    "az": (
        "“İndekslər və EXPLAIN” mövzusunun əsas qaydası hansıdır?",
        "“İndekslər və EXPLAIN” mövzusunu layihədə tətbiq edərkən hansı addım məsləhətdir?",
        "“İndekslər və EXPLAIN” nümunəsində hansı icra detalı vacibdir?",
        "“İndekslər və EXPLAIN” üçün hansı əlavə şərt yoxlanmalıdır?",
    ),
    "tr": (
        "“İndeksler ve EXPLAIN” için temel kural hangisidir?",
        "“İndeksler ve EXPLAIN” bir projede uygulanırken hangi adım önerilir?",
        "“İndeksler ve EXPLAIN” örneğinde hangi uygulama ayrıntısı önemlidir?",
        "“İndeksler ve EXPLAIN” için hangi ek koşul denetlenmelidir?",
    ),
    "ru": (
        "Какое утверждение выражает основное правило темы «Индексы и EXPLAIN»?",
        "Какой шаг рекомендуется при применении темы «Индексы и EXPLAIN» в проекте?",
        "Какая деталь реализации важна в примере «Индексы и EXPLAIN»?",
        "Какое дополнительное условие нужно проверить для темы «Индексы и EXPLAIN»?",
    ),
}


def text(value, **extra):
    return {"type": "text", "text": value, **extra}


def main():
    for locale, content in CONTENT.items():
        path = ROOT / "courses" / "sql" / locale / "topics" / "018_sql_indexes.json"
        lesson = json.loads(path.read_text(encoding="utf-8"))
        lesson["title"] = content["title"]
        lesson["sources"] = SOURCES
        lesson["spans"] = [
            {"type": "detail", "title": {"en": "Scenario", "az": "Səhnə", "tr": "Sahne", "ru": "Сценарий"}[locale], "text": content["scene"]},
            {"type": "detail", "title": {"en": "Mental model", "az": "Düşüncə modeli", "tr": "Zihinsel model", "ru": "Модель"}[locale], "text": content["model"]},
            {"type": "diagram", "id": "vitrine_sql_indexes", "caption": content["diagram"], "alt": content["diagram"]},
            text({"en": "Step 1 · Start with the direct approach\n", "az": "Mərhələ 1 · Sadə sorğudan başla\n", "tr": "Aşama 1 · Önce basit sorgu\n", "ru": "Этап 1 · Начни с простого запроса\n"}[locale], bold=True),
            text(content["step1"] + "\n\n"),
            {"type": "code", "language": "sql", "code": content["code1"], "showCopyButton": True},
            text({"en": "Step 2 · Refine the solution\n", "az": "Mərhələ 2 · Həlli dəqiqləşdir\n", "tr": "Aşama 2 · Çözümü geliştir\n", "ru": "Этап 2 · Улучши решение\n"}[locale], bold=True),
            text(content["step2"] + "\n\n"),
            {"type": "code", "language": "sql", "code": content["code2"], "showCopyButton": True},
            {"type": "warning", "title": {"en": "Edge case and common mistake", "az": "Kənar hal və yayğın səhv", "tr": "Sınır durumu ve yaygın hata", "ru": "Крайний случай и частая ошибка"}[locale], "text": content["edge"]},
            {"type": "tip", "title": {"en": "Your turn", "az": "Sən yoxla", "tr": "Şimdi sen dene", "ru": "Попробуй сам"}[locale], "text": content["activity"]},
            text({"en": "Rules to keep\n", "az": "Yadda saxla\n", "tr": "Uygulanabilir kurallar\n", "ru": "Практические правила\n"}[locale], bold=True),
            text("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n\n"),
            text(content["terms_heading"] + "\n", bold=True),
            text(content["terms_text"] + "\n"),
        ]
        lesson["requires_visual"] = True
        lesson["visual_description"] = content["diagram"]
        lesson["firstUseTerms"] = ["sql-index", "sql-query-plan", "sql-selectivity"]
        path.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        index_path = ROOT / "courses" / "sql" / locale / "index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))

        def update(nodes):
            for node in nodes:
                if node.get("file") == f"courses/sql/{locale}/topics/018_sql_indexes.json":
                    node["title"] = content["title"]
                    node["sources"] = SOURCES
                update(node.get("topics", []))
                update(node.get("categories", []))

        update(index.get("categories", []))
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        dictionary_path = ROOT / "courses" / "sql" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [item for section in dictionary.get("sections", []) for item in section.get("entries", [])]
        known = {item.get("term", "").casefold() for item in entries}
        section = next((item for item in dictionary["sections"] if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in content["glossary"]:
            if term.casefold() not in known:
                section.setdefault("entries", []).append({"term": term, "kind": "technical term", "short": short, "detail": detail, "example": example})
                known.add(term.casefold())
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        quiz_path = ROOT / "courses" / "sql" / locale / "tests" / f"sql_test_sql_indexes_{locale}.json"
        quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
        for i, question in enumerate(quiz["questions"]):
            question["explanation"] = content["quiz"][i]
        quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Rewrote SQL index lessons and explanations in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
