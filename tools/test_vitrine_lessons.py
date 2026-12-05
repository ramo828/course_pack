import json
import io
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
VITRINE = {
    "c": ("dynamic_memory", "pointers"),
    "cpp": ("raii_basics", "functions_basics"),
    "rust": ("005_rust_ownership",),
    "python": ("14_14_functions", "043_py_mutable_defaults"),
    "embedded": ("arduino_arduino_buses",),
    "sql": ("010_sql_select", "015_sql_joins", "018_sql_indexes"),
    "networking": ("cisco_module_2",),
}
DICTIONARY_TERMS = {
    "c": ("realloc()", "allocation size overflow", "dangling pointer", "array-to-pointer conversion"),
    "python": ("mutable default argument", "object alias", "identity test"),
    "embedded": ("I2C", "I2C pull-up resistor", "I2C ACK"),
    "sql": ("join cardinality", "NULL extension", "join predicate"),
    "networking": ("CIDR prefix", "next hop", "encapsulation"),
}
NEIGHBOR_LESSONS = {
    "c": ("types_basics", "const_restrict", "behavior_categories", "compiler_flags"),
    "rust": ("006_rust_borrow", "002_rust_basics"),
    "python": ("041_py_recursion", "11_11_lists", "13_13_dictionaries", "15_15_comprehensions", "21_21_list_methods", "12_12_tuples_sets", "24_24_iterators"),
    "embedded": (
        "electronics_circuit_symbols",
        "electronics_component_guide",
        "electronics_formulas_practice",
        "electronics_resistors",
        "electronics_diodes",
        "electronics_transistors",
        "cpp_integer_types",
        "cpp_volatile_interrupt",
        "arduino_millis_timing",
        "cpp_pointer_reference",
        "cpp_const_pointer",
        "cpp_string_char_buffer",
        "arduino_arduino_gpio",
        "arduino_analog_read_adc",
        "arduino_arduino_analog_pwm",
    ),
}
PYTHON_COLLECTION_TERMS = {
    "11_11_lists": {
        "az": ("Dilim (slice)", "Səthi kopya"),
        "tr": ("Dilim (slice)", "Yüzeysel kopya"),
        "en": ("Slice", "Shallow copy"),
        "ru": ("Срез", "Поверхностная копия"),
    },
    "13_13_dictionaries": {
        "az": ("KeyError",),
        "tr": ("KeyError",),
        "en": ("KeyError",),
        "ru": ("KeyError",),
    },
    "21_21_list_methods": {
        "az": ("Sıralama açarı (key)", "Stabil sıralama"),
        "tr": ("Sıralama anahtarı (key)", "Kararlı sıralama"),
        "en": ("Sort key", "Stable sort"),
        "ru": ("Ключ сортировки", "Стабильная сортировка"),
    },
    "12_12_tuples_sets": {
        "az": ("Hashable dəyər", "Set fərqi"),
        "tr": ("Hashable değer", "Küme farkı"),
        "en": ("Hashable value", "Set difference"),
        "ru": ("Хешируемое значение", "Разность множеств"),
    },
}
PYTHON_COMPREHENSION_TERMS = {
    "az": ("Siyahı yaradan ifadə", "Lüğət yaradan ifadə", "zip()", "Generator ifadəsi", "İterasiya oluna bilən obyekt", "enumerate()"),
    "tr": ("Liste üreticisi", "Sözlük üreticisi", "zip()", "Üreteç ifadesi", "Yinelenebilir nesne", "enumerate()"),
    "en": ("List comprehension", "Dictionary comprehension", "zip()", "Generator expression", "Iterable", "enumerate()"),
    "ru": ("Списковое включение", "Словарное включение", "zip()", "Выражение-генератор", "Итерируемый объект", "enumerate()"),
}
PYTHON_COMPREHENSION_FIRST_USE = [
    "python-list-comprehension",
    "python-dictionary-comprehension",
    "python-zip",
    "python-generator-expression",
    "python-iterable",
]
PYTHON_ITERATOR_TERMS = {
    "az": ("İterasiya oluna bilən obyekt", "Iterator", "Generator", "yield", "StopIteration"),
    "tr": ("Yinelenebilir nesne", "Yineleyici", "Üreteç", "yield", "StopIteration"),
    "en": ("Iterable", "Iterator", "Generator", "yield", "StopIteration"),
    "ru": ("Итерируемый объект", "Итератор", "Генератор", "yield", "StopIteration"),
}
CPP_FUNCTION_TERMS = {
    "az": ("Funksiya yüklənməsi", "Yüklənmənin həlli", "Standart arqument", "İstinad parametri", "Const istinad parametri"),
    "tr": ("Fonksiyon aşırı yüklemesi", "Aşırı yük çözümlemesi", "Varsayılan argüman", "Başvuru parametresi", "Sabit başvuru parametresi"),
    "en": ("Function overload", "Overload resolution", "Default argument", "Reference parameter", "Const reference parameter"),
    "ru": ("Перегрузка функций", "Разрешение перегрузки", "Аргумент по умолчанию", "Параметр-ссылка", "Параметр const-ссылка"),
}
SQL_SELECT_TERMS = {
    "az": ("Proyeksiya", "Nəticə toplusu", "Sütun ləqəbi", "ORDER BY"),
    "tr": ("Projeksiyon", "Sonuç kümesi", "Sütun takma adı", "ORDER BY"),
    "en": ("Projection", "Result set", "Column alias", "ORDER BY"),
    "ru": ("Проекция", "Набор результатов", "Псевдоним столбца", "ORDER BY"),
}
PYTHON_FUNCTION_TERMS = {
    "az": ("Parametr", "Arqument", "Qaytarılan nəticə"),
    "tr": ("Parametre", "Argüman", "Dönüş değeri"),
    "en": ("Parameter", "Argument", "Return value"),
    "ru": ("Параметр", "Аргумент", "Возвращаемое значение"),
}
SQL_INDEX_TERMS = {
    "az": ("Sorğu planı", "Seçicilik"),
    "tr": ("Sorgu planı", "Seçicilik"),
    "en": ("Query plan", "Selectivity"),
    "ru": ("План запроса", "Селективность"),
}
PYTHON_NEIGHBOR_TERMS = {
    "en": ("Base case", "Recursive step", "Call stack"),
    "az": ("Baza halı", "Rekursiv addım", "Çağırış steki"),
    "tr": ("Taban durumu", "Özyinelemeli adım", "Çağrı yığını"),
    "ru": ("Базовый случай", "Рекурсивный шаг", "Стек вызовов"),
}
EMBEDDED_FOUNDATION_TERMS = {
    "electronics_circuit_symbols": {
        "en": ("Schematic junction", "Reference designator", "Polarity"),
        "az": ("Sxem birləşmə nöqtəsi", "İstinad işarəsi", "Qütblülük"),
        "tr": ("Şema birleşim noktası", "Referans etiketi", "Kutupluluk"),
        "ru": ("Узел схемы", "Позиционное обозначение", "Полярность"),
    },
    "electronics_component_guide": {
        "en": ("Photoresistor", "Thermistor", "Relay", "Fuse"),
        "az": ("Fotorezistor", "Termistor", "Rele", "Qoruyucu"),
        "tr": ("Foto direnç", "Termistör", "Röle", "Sigorta"),
        "ru": ("Фоторезистор", "Термистор", "Реле", "Предохранитель"),
    },
    "electronics_formulas_practice": {
        "en": ("Ohm's law", "Voltage divider", "Power rating"),
        "az": ("Om qanunu", "Gərginlik bölücüsü", "Güc həddi"),
        "tr": ("Ohm yasası", "Gerilim bölücü", "Güç sınırı"),
        "ru": ("Закон Ома", "Делитель напряжения", "Допустимая мощность"),
    },
    "electronics_resistors": {
        "en": ("Four-band resistor code", "Resistor tolerance", "Current-limiting resistor"),
        "az": ("Dörd zolaqlı rezistor kodu", "Rezistor toleransı", "Cərəyan məhdudlaşdıran rezistor"),
        "tr": ("Dört bantlı direnç kodu", "Direnç toleransı", "Akım sınırlama direnci"),
        "ru": ("Четырёхполосный код резистора", "Допуск резистора", "Токоограничивающий резистор"),
    },
}
EMBEDDED_POWER_COMPONENT_TERMS = {
    "electronics_diodes": {
        "az": ("İrəli gərginlik düşümü", "Əks gərginlik", "Cərəyan məhdudlaşdıran rezistor"),
        "tr": ("İleri gerilim düşümü", "Ters gerilim", "Akım sınırlama direnci"),
        "en": ("Forward voltage drop", "Reverse voltage", "Current-limiting resistor"),
        "ru": ("Прямое падение напряжения", "Обратное напряжение", "Токоограничивающий резистор"),
    },
    "electronics_transistors": {
        "az": ("Məntiq səviyyəli MOSFET", "Flyback diod", "Ortaq torpaq"),
        "tr": ("Mantık seviyeli MOSFET", "Flyback diyodu", "Ortak toprak"),
        "en": ("Logic-level MOSFET", "Flyback diode", "Common ground"),
        "ru": ("MOSFET логического уровня", "Flyback-диод", "Общая земля"),
    },
}
EMBEDDED_CPP_FOUNDATION_TERMS = {
    "cpp_integer_types": {
        "az": ("Sabit enli tam ədəd tipi", "Unsigned wraparound", "size_t"),
        "tr": ("Sabit genişlikli tamsayı türü", "Unsigned wraparound", "size_t"),
        "en": ("Fixed-width integer type", "Unsigned wraparound", "size_t"),
        "ru": ("Целочисленный тип фиксированной ширины", "Unsigned wraparound", "size_t"),
    },
    "cpp_volatile_interrupt": {
        "az": ("ISR (interrupt service routine)", "volatile", "Atomik bölmə"),
        "tr": ("ISR (kesme servis yordamı)", "volatile", "Atomik bölüm"),
        "en": ("ISR (interrupt service routine)", "volatile", "Atomic block"),
        "ru": ("ISR (обработчик прерывания)", "volatile", "Атомарный блок"),
    },
}
EMBEDDED_TIMING_TERMS = {
    "az": ("millis()", "Bloklayan gecikmə", "Sayğac rollover-u"),
    "tr": ("millis()", "Bloklayan gecikme", "Sayaç rollover’u"),
    "en": ("millis()", "Blocking delay", "Counter rollover"),
    "ru": ("millis()", "Блокирующая задержка", "Переполнение счётчика"),
}
EMBEDDED_CPP_POINTER_TERMS = {
    "cpp_pointer_reference": {
        "az": ("Göstərici (pointer)", "İstinad (reference)", "Dereferensiya"),
        "tr": ("İşaretçi (pointer)", "Başvuru (reference)", "Dereference"),
        "en": ("Pointer", "Reference", "Dereference"),
        "ru": ("Указатель", "Ссылка", "Разыменование"),
    },
    "cpp_const_pointer": {
        "az": ("Göstərici-const", "Const göstərici", "constexpr"),
        "tr": ("İşaretçi-const", "Const işaretçi", "constexpr"),
        "en": ("Const pointer", "Pointer to const", "constexpr"),
        "ru": ("Константный указатель", "Указатель на константу", "constexpr"),
    },
}
EMBEDDED_CPP_TEXT_TERMS = {
    "az": ("C sətri", "Null terminator", "snprintf"),
    "tr": ("C dizgesi", "Null terminator", "snprintf"),
    "en": ("C string", "Null terminator", "snprintf"),
    "ru": ("C-строка", "Нулевой терминатор", "snprintf"),
}
EMBEDDED_GPIO_TERMS = {
    "az": ("GPIO", "Daxili pull-up rezistoru", "Üzən giriş"),
    "tr": ("GPIO", "Dahili pull-up direnci", "Boşta kalan giriş"),
    "en": ("GPIO", "Internal pull-up resistor", "Floating input"),
    "ru": ("GPIO", "Внутренний pull-up резистор", "Плавающий вход"),
}
EMBEDDED_ADC_PWM_TERMS = {
    "arduino_analog_read_adc": {
        "az": ("ADC (analoq-rəqəmsal çevirici)", "ADC həllolması", "İstinad gərginliyi"),
        "tr": ("ADC (analog-dijital dönüştürücü)", "ADC çözünürlüğü", "Referans gerilimi"),
        "en": ("ADC (analog-to-digital converter)", "ADC resolution", "Reference voltage"),
        "ru": ("ADC (аналого-цифровой преобразователь)", "Разрешение ADC", "Опорное напряжение"),
    },
    "arduino_arduino_analog_pwm": {
        "az": ("PWM (impuls eninin modulyasiyası)", "Duty cycle", "DAC"),
        "tr": ("PWM (darbe genişliği modülasyonu)", "Duty cycle", "DAC"),
        "en": ("PWM (pulse-width modulation)", "Duty cycle", "DAC"),
        "ru": ("PWM (широтно-импульсная модуляция)", "Duty cycle", "DAC"),
    },
}
FOUNDATION_TERMS = {
    "c": {
        "en": ("C int type", "C double type", "C char type", "printf format specifier"),
        "az": ("C int tipi", "C double tipi", "C char tipi", "printf format göstəricisi"),
        "tr": ("C int türü", "C double türü", "C char türü", "printf biçim belirteci"),
        "ru": ("Тип C int", "Тип C double", "Тип C char", "Спецификатор printf"),
    },
    "rust": {
        "en": ("Binding", "Mutability", "Range expression"),
        "az": ("Bağlama", "Dəyişkənlik", "Diapazon ifadəsi"),
        "tr": ("Bağlama", "Değiştirilebilirlik", "Aralık ifadesi"),
        "ru": ("Привязка", "Изменяемость", "Выражение диапазона"),
    },
    "c_extra": {
        "en": ("C const qualifier", "C restrict qualifier", "Undefined behavior", "Implementation-defined behavior", "Unspecified behavior", "Compiler flag", "Optimization level", "Debug symbols"),
        "az": ("C const kvalifikatoru", "C restrict kvalifikatoru", "Müəyyən edilməmiş davranış", "İcra mühitinin müəyyən etdiyi davranış", "Müəyyən edilməmiş seçim", "Kompilyator bayrağı", "Optimallaşdırma səviyyəsi", "Sazlama simvolları"),
        "tr": ("C const niteleyicisi", "C restrict niteleyicisi", "Tanımsız davranış", "Uygulama tanımlı davranış", "Belirtilmemiş davranış", "Derleyici seçeneği", "Optimizasyon düzeyi", "Hata ayıklama sembolleri"),
        "ru": ("Квалификатор C const", "Квалификатор C restrict", "Неопределённое поведение", "Поведение, определяемое реализацией", "Неуточнённое поведение", "Флаг компилятора", "Уровень оптимизации", "Отладочные символы"),
    },
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def walk_topics(nodes):
    for node in nodes:
        if node.get("file"):
            yield node
        yield from walk_topics(node.get("categories", []))
        yield from walk_topics(node.get("topics", []))


class VitrineLessonTests(unittest.TestCase):
    def test_generic_course_timeline_is_not_reused_as_every_topics_visual(self):
        for path in (ROOT / "courses").glob("*/*/topics/*.json"):
            lesson = read_json(path)
            generic_images = [
                span
                for span in lesson.get("spans", [])
                if span.get("type") == "image"
                and span.get("path", "").startswith("images/course_story_")
            ]
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertEqual(generic_images, [])

    def test_each_showcase_lesson_meets_the_teaching_structure_in_all_locales(self):
        for course, filenames in VITRINE.items():
            for locale in LOCALES:
                index = read_json(ROOT / "courses" / course / locale / "index.json")
                indexed_files = {topic["file"] for topic in walk_topics(index.get("categories", []))}
                for filename in filenames:
                    relative = f"courses/{course}/{locale}/topics/{filename}.json"
                    with self.subTest(course=course, locale=locale, filename=filename):
                        self.assertIn(relative, indexed_files)
                        lesson = read_json(ROOT / relative)
                        spans = lesson["spans"]
                        if course == "embedded":
                            index = read_json(ROOT / "courses" / course / locale / "index.json")
                            indexed = next((topic for topic in walk_topics(index.get("categories", [])) if topic.get("file") == relative), None)
                            self.assertIsNotNone(indexed)
                            self.assertEqual(indexed["title"], lesson["title"])
                        self.assertTrue(lesson["sources"])
                        self.assertTrue(lesson["firstUseTerms"])
                        self.assertGreaterEqual(sum(span.get("type") == "code" for span in spans), 2)
                        details = [span for span in spans if span.get("type") == "detail"]
                        self.assertTrue(any("scenario" in span.get("title", "").lower() or "sahne" in span.get("title", "").lower() or "səhnə" in span.get("title", "").lower() or "сценар" in span.get("title", "").lower() for span in details))
                        self.assertTrue(any("model" in span.get("title", "").lower() or "модель" in span.get("title", "").lower() for span in details))
                        self.assertTrue(any(span.get("type") == "diagram" and span.get("caption") and span.get("alt") for span in spans))
                        self.assertTrue(any(span.get("type") == "warning" for span in spans))
                        self.assertTrue(any(span.get("type") == "tip" for span in spans))
                        text = "\n".join(span.get("text", "") for span in spans if span.get("type") == "text")
                        self.assertIn("1.", text)
                        self.assertIn("5.", text)
                        self.assertNotIn("\\n", text)
                        self.assertNotIn("No new commands or terms", text)

    def test_new_showcase_terms_are_present_in_each_localized_dictionary(self):
        for course, terms in DICTIONARY_TERMS.items():
            for locale in LOCALES:
                dictionary = read_json(ROOT / "courses" / course / locale / "dictionary.json")
                entries = [
                    entry
                    for section in dictionary.get("sections", [])
                    for entry in section.get("entries", [])
                ]
                for term in terms:
                    with self.subTest(course=course, locale=locale, term=term):
                        matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))

    def test_adjacent_rust_and_python_lessons_keep_the_teaching_structure(self):
        for course, filenames in NEIGHBOR_LESSONS.items():
            for locale in LOCALES:
                for filename in filenames:
                    relative = f"courses/{course}/{locale}/topics/{filename}.json"
                    with self.subTest(course=course, locale=locale, filename=filename):
                        lesson = read_json(ROOT / relative)
                        spans = lesson["spans"]
                        self.assertTrue(lesson["sources"])
                        if course == "embedded":
                            self.assertTrue(any(span.get("type") == "text" and span.get("text", "").startswith(("Stage 1", "Mərhələ 1", "Aşama 1", "Этап 1")) for span in spans))
                            self.assertTrue(any(span.get("type") == "text" and span.get("text", "").startswith(("Stage 2", "Mərhələ 2", "Aşama 2", "Этап 2")) for span in spans))
                        else:
                            self.assertGreaterEqual(sum(span.get("type") == "code" for span in spans), 2)
                        details = [span for span in spans if span.get("type") == "detail"]
                        self.assertTrue(any("model" in span.get("title", "").lower() or "модель" in span.get("title", "").lower() for span in details))
                        self.assertTrue(any(any(term in span.get("title", "").lower() for term in ("scene", "scenario", "səhnə", "sahne", "ситуац", "сценар")) for span in details) or any(span.get("type") == "text" and span.get("text", "").startswith(("Scene:", "Lesson scene", "Dərs səhnəsi", "Səhnə:", "Sahne:", "Ders sahnesi", "Ситуация:", "Ситуация\n", "Сценарий")) for span in spans))
                        self.assertTrue(any(span.get("type") == "warning" for span in spans))
                        self.assertTrue(any(span.get("type") == "tip" for span in spans))
                        self.assertTrue(any(span.get("type") == "diagram" and span.get("caption") and span.get("alt") for span in spans))
                        visible_text = "\n".join(span.get("text", "") for span in spans if span.get("type") == "text")
                        self.assertNotIn("No new commands or terms", visible_text)
                        self.assertNotIn("\\n", visible_text)

    def test_python_recursion_terms_are_localized_in_the_glossary(self):
        for locale, terms in PYTHON_NEIGHBOR_TERMS.items():
            dictionary = read_json(ROOT / "courses" / "python" / locale / "dictionary.json")
            entries = [
                entry
                for section in dictionary.get("sections", [])
                for entry in section.get("entries", [])
            ]
            for term in terms:
                with self.subTest(locale=locale, term=term):
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))

    def test_python_collection_lessons_and_final_exam_remain_aligned(self):
        for stem, terms_by_locale in PYTHON_COLLECTION_TERMS.items():
            for locale in LOCALES:
                relative = f"courses/python/{locale}/topics/{stem}.json"
                lesson = read_json(ROOT / relative)
                spans = lesson["spans"]
                with self.subTest(stem=stem, locale=locale):
                    code_spans = [span for span in spans if span.get("type") == "code" and span.get("language") == "python"]
                    self.assertEqual(len(code_spans), 2)
                    expected_outputs = [span["code"] for span in spans if span.get("type") == "code" and span.get("language") == "text"]
                    self.assertEqual(len(expected_outputs), 2)
                    for code, expected in zip(code_spans, expected_outputs, strict=True):
                        actual = io.StringIO()
                        with redirect_stdout(actual):
                            exec(compile(code["code"], relative, "exec"), {})
                        self.assertEqual(actual.getvalue().strip(), expected)
                    self.assertTrue(any(span.get("type") == "diagram" and span.get("caption") for span in spans))
                    self.assertTrue(any(span.get("type") == "warning" for span in spans))
                    self.assertTrue(any(span.get("type") == "tip" for span in spans))
                    self.assertTrue(lesson["sources"])
                    self.assertTrue(lesson["firstUseTerms"])
                    self.assertFalse(any(span.get("type") == "image" for span in spans))
                    index = read_json(ROOT / "courses" / "python" / locale / "index.json")
                    indexed = next((topic for topic in walk_topics(index.get("categories", [])) if topic.get("file") == relative), None)
                    self.assertIsNotNone(indexed)
                    self.assertEqual(indexed["title"], lesson["title"])
                    dictionary = read_json(ROOT / "courses" / "python" / locale / "dictionary.json")
                    entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                    for term in terms_by_locale[locale]:
                        matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))
                    test = read_json(ROOT / "courses" / "python" / locale / "tests" / f"python_program_test_{locale}.json")
                    self.assertEqual(len(test["questions"]), 100)
                    self.assertTrue(all(q["answer"] in q["options"] for q in test["questions"]))

    def test_python_comprehensions_have_localized_stages_terms_and_executable_examples(self):
        for locale in LOCALES:
            relative = f"courses/python/{locale}/topics/15_15_comprehensions.json"
            lesson = read_json(ROOT / relative)
            spans = lesson["spans"]
            python_code = [span["code"] for span in spans if span.get("type") == "code" and span.get("language") == "python"]
            expected = [span["code"] for span in spans if span.get("type") == "code" and span.get("language") == "text"]
            with self.subTest(locale=locale):
                self.assertEqual(len(python_code), 2)
                self.assertEqual(len(expected), 2)
                for code, output in zip(python_code, expected, strict=True):
                    actual = io.StringIO()
                    with redirect_stdout(actual):
                        exec(compile(code, relative, "exec"), {})
                    self.assertEqual(actual.getvalue().strip(), output)
                self.assertEqual(lesson["firstUseTerms"], PYTHON_COMPREHENSION_FIRST_USE)
                self.assertTrue(lesson["sources"])
                self.assertTrue(any(span.get("type") == "diagram" and span.get("caption") and span.get("alt") for span in spans))
                self.assertTrue(any(span.get("type") == "warning" and "zip" in span.get("text", "") for span in spans))
                self.assertTrue(any(span.get("type") == "tip" for span in spans))
                self.assertFalse(any(span.get("type") == "image" for span in spans))
                index = read_json(ROOT / "courses" / "python" / locale / "index.json")
                indexed = next(
                    (
                        topic
                        for topic in walk_topics(index.get("categories", []))
                        if topic.get("file") == relative
                    ),
                    None,
                )
                self.assertIsNotNone(indexed)
                self.assertEqual(indexed["title"], lesson["title"])
                dictionary = read_json(ROOT / "courses" / "python" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in PYTHON_COMPREHENSION_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))
                test = read_json(ROOT / "courses" / "python" / locale / "tests" / f"python_program_test_{locale}.json")
                self.assertEqual(len(test["questions"]), 100)

    def test_python_iterator_examples_exhaustion_and_glossary(self):
        for locale in LOCALES:
            relative = f"courses/python/{locale}/topics/24_24_iterators.json"
            lesson = read_json(ROOT / relative)
            spans = lesson["spans"]
            python_code = [span["code"] for span in spans if span.get("type") == "code" and span.get("language") == "python"]
            expected = [span["code"] for span in spans if span.get("type") == "code" and span.get("language") == "text"]
            with self.subTest(locale=locale):
                self.assertEqual(len(python_code), 2)
                self.assertEqual(len(expected), 2)
                for code, output in zip(python_code, expected, strict=True):
                    actual = io.StringIO()
                    with redirect_stdout(actual):
                        exec(compile(code, relative, "exec"), {})
                    self.assertEqual(actual.getvalue().strip(), output)
                self.assertEqual(lesson["firstUseTerms"], [
                    "python-iterable", "python-iterator", "python-generator", "python-yield", "python-stop-iteration"
                ])
                self.assertTrue(any(span.get("type") == "warning" and "StopIteration" in span.get("text", "") for span in spans))
                dictionary = read_json(ROOT / "courses" / "python" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in PYTHON_ITERATOR_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))

    @unittest.skipUnless(shutil.which("g++"), "g++ is not installed")
    def test_cpp_functions_compile_and_match_documented_output(self):
        for locale in LOCALES:
            relative = f"courses/cpp/{locale}/topics/functions_basics.json"
            lesson = read_json(ROOT / relative)
            code_spans = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "cpp"]
            outputs = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "text"]
            with self.subTest(locale=locale):
                self.assertEqual(len(code_spans), 2)
                self.assertEqual(len(outputs), 2)
                index = read_json(ROOT / "courses" / "cpp" / locale / "index.json")
                indexed = next(
                    (
                        topic
                        for topic in walk_topics(index.get("categories", []))
                        if topic.get("file") == relative
                    ),
                    None,
                )
                self.assertIsNotNone(indexed)
                self.assertEqual(indexed["title"], lesson["title"])
                for code, expected in zip(code_spans, outputs, strict=True):
                    with tempfile.TemporaryDirectory() as directory:
                        source = Path(directory) / "lesson.cpp"
                        executable = Path(directory) / "lesson"
                        source.write_text(code, encoding="utf-8")
                        subprocess.run(
                            ["g++", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic", str(source), "-o", str(executable)],
                            check=True,
                            capture_output=True,
                            text=True,
                        )
                        actual = subprocess.run([str(executable)], check=True, capture_output=True, text=True)
                        self.assertEqual(actual.stdout.strip(), expected)
                dictionary = read_json(ROOT / "courses" / "cpp" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in CPP_FUNCTION_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))

    def test_python_function_examples_and_empty_input_contract(self):
        for locale in LOCALES:
            relative = f"courses/python/{locale}/topics/14_14_functions.json"
            lesson = read_json(ROOT / relative)
            code_spans = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "python"]
            outputs = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "text"]
            with self.subTest(locale=locale):
                self.assertEqual(len(code_spans), 2)
                self.assertEqual(len(outputs), 2)
                for code, expected in zip(code_spans, outputs, strict=True):
                    actual = io.StringIO()
                    with redirect_stdout(actual):
                        exec(compile(code, relative, "exec"), {})
                    self.assertEqual(actual.getvalue().strip(), expected)
                self.assertEqual(lesson["firstUseTerms"], [
                    "python-function-parameter", "python-function-argument", "python-return-value"
                ])
                dictionary = read_json(ROOT / "courses" / "python" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in PYTHON_FUNCTION_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))
                test = read_json(ROOT / "courses" / "python" / locale / "tests" / f"python_program_test_{locale}.json")
                self.assertEqual(len(test["questions"]), 100)

    def test_sql_index_lesson_examples_execute_and_quiz_explains_the_reasoning(self):
        for locale in LOCALES:
            relative = f"courses/sql/{locale}/topics/018_sql_indexes.json"
            lesson = read_json(ROOT / relative)
            snippets = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "sql"]
            with self.subTest(locale=locale):
                self.assertEqual(len(snippets), 2)
                connection = sqlite3.connect(":memory:")
                try:
                    connection.executescript(snippets[0])
                    rows = connection.execute(
                        "SELECT course_id FROM enrollments WHERE student_id = 7 ORDER BY course_id"
                    ).fetchall()
                    self.assertEqual(rows, [("Rust",), ("SQL",)])
                    connection.executescript(snippets[1])
                    rows = connection.execute(
                        "SELECT course_id FROM enrollments WHERE student_id = 7 ORDER BY course_id"
                    ).fetchall()
                    self.assertEqual(rows, [("Rust",), ("SQL",)])
                finally:
                    connection.close()
                quiz = read_json(ROOT / "courses" / "sql" / locale / "tests" / f"sql_test_sql_indexes_{locale}.json")
                self.assertEqual(len(quiz["questions"]), 4)
                self.assertTrue(all(q["answer"] != q["explanation"] for q in quiz["questions"]))
                dictionary = read_json(ROOT / "courses" / "sql" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in SQL_INDEX_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))

    def test_sql_select_stages_execute_and_explain_null_and_ordering(self):
        for locale in LOCALES:
            relative = f"courses/sql/{locale}/topics/010_sql_select.json"
            lesson = read_json(ROOT / relative)
            queries = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "sql"]
            outputs = [span["code"] for span in lesson["spans"] if span.get("type") == "code" and span.get("language") == "text"]
            with self.subTest(locale=locale):
                self.assertEqual(len(queries), 2)
                self.assertEqual(len(outputs), 2)
                connection = sqlite3.connect(":memory:")
                try:
                    connection.executescript(
                        "CREATE TABLE products(name TEXT, price_cents INTEGER, stock INTEGER);"
                        "INSERT INTO products VALUES ('Tea', 450, 3), ('Coffee', 700, 0), ('Cocoa', 450, 5);"
                    )
                    for query, expected in zip(queries, outputs, strict=True):
                        rows = connection.execute(query).fetchall()
                        rendered = "\n".join(f"{name} | {price}" for name, price in rows)
                        self.assertEqual(rendered, expected)
                    self.assertIn("IS NULL", next(span["text"] for span in lesson["spans"] if span.get("type") == "warning"))
                finally:
                    connection.close()
                dictionary = read_json(ROOT / "courses" / "sql" / locale / "dictionary.json")
                entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
                for term in SQL_SELECT_TERMS[locale]:
                    matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))

    def test_foundation_lesson_terms_are_in_localized_dictionaries(self):
        for course, locales in FOUNDATION_TERMS.items():
            dictionary_course = "c" if course == "c_extra" else course
            for locale, terms in locales.items():
                dictionary = read_json(ROOT / "courses" / dictionary_course / locale / "dictionary.json")
                entries = [
                    entry
                    for section in dictionary.get("sections", [])
                    for entry in section.get("entries", [])
                ]
                for term in terms:
                    with self.subTest(course=course, locale=locale, term=term):
                        matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))

    def test_embedded_foundation_terms_are_in_localized_dictionaries(self):
        for lesson, locales in EMBEDDED_FOUNDATION_TERMS.items():
            for locale, terms in locales.items():
                dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                entries = [
                    entry
                    for section in dictionary.get("sections", [])
                    for entry in section.get("entries", [])
                ]
                for term in terms:
                    with self.subTest(lesson=lesson, locale=locale, term=term):
                        matches = [entry for entry in entries if entry.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))

    def test_power_component_lessons_have_two_working_stages_and_localized_terms(self):
        for stem, locales in EMBEDDED_POWER_COMPONENT_TERMS.items():
            for locale, terms in locales.items():
                lesson = read_json(ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json")
                spans = lesson["spans"]
                with self.subTest(stem=stem, locale=locale):
                    self.assertTrue(lesson["sources"])
                    self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                    self.assertTrue(any(s.get("type") == "detail" and ("model" in s.get("title", "").lower() or "модель" in s.get("title", "").lower()) for s in spans))
                    self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") and s.get("alt") for s in spans))
                    self.assertTrue(any(s.get("type") == "warning" for s in spans))
                    self.assertTrue(any(s.get("type") == "tip" for s in spans))
                    self.assertTrue(lesson["firstUseTerms"])
                    dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                    entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                    for term in terms:
                        with self.subTest(stem=stem, locale=locale, term=term):
                            matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                            self.assertEqual(len(matches), 1)
                            self.assertTrue(matches[0].get("short"))
                            self.assertTrue(matches[0].get("detail"))
                            self.assertTrue(matches[0].get("example"))
                    quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json")
                    self.assertEqual(len(quiz["questions"]), 6)
                    for question in quiz["questions"][-2:]:
                        self.assertEqual(question["topicId"], f"embedded_{stem}_{locale}")
                        self.assertNotEqual(question["answer"], question["explanation"])

    def test_embedded_cpp_foundations_have_platform_caveats_and_localized_terms(self):
        for stem, locales in EMBEDDED_CPP_FOUNDATION_TERMS.items():
            for locale, terms in locales.items():
                lesson = read_json(ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json")
                spans = lesson["spans"]
                with self.subTest(stem=stem, locale=locale):
                    self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                    self.assertTrue(any(s.get("type") == "detail" and ("model" in s.get("title", "").lower() or "модель" in s.get("title", "").lower()) for s in spans))
                    self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") and s.get("alt") for s in spans))
                    self.assertTrue(lesson["sources"])
                    self.assertTrue(lesson["firstUseTerms"])
                    dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                    entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                    for term in terms:
                        with self.subTest(stem=stem, locale=locale, term=term):
                            matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                            self.assertEqual(len(matches), 1)
                            self.assertTrue(matches[0].get("short"))
                            self.assertTrue(matches[0].get("detail"))
                            self.assertTrue(matches[0].get("example"))
                    quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json")
                    self.assertEqual(len(quiz["questions"]), 6)
                    for question in quiz["questions"][-2:]:
                        self.assertEqual(question["topicId"], f"embedded_{stem}_{locale}")
                        self.assertNotEqual(question["answer"], question["explanation"])

    def test_arduino_timing_lesson_covers_blocking_and_rollover(self):
        for locale, terms in EMBEDDED_TIMING_TERMS.items():
            lesson = read_json(ROOT / "courses" / "embedded" / locale / "topics" / "arduino_millis_timing.json")
            spans = lesson["spans"]
            with self.subTest(locale=locale):
                self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                self.assertTrue(any(s.get("type") == "diagram" and "millis" in s.get("caption", "").lower() for s in spans))
                self.assertTrue(any(s.get("type") == "warning" for s in spans))
                self.assertTrue(any(s.get("type") == "tip" for s in spans))
                self.assertTrue(lesson["sources"])
                dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                for term in terms:
                    matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))
                quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_arduino_millis_timing_{locale}.json")
                self.assertEqual(len(quiz["questions"]), 6)
                for question in quiz["questions"][-2:]:
                    self.assertEqual(question["topicId"], f"embedded_arduino_millis_timing_{locale}")
                    self.assertNotEqual(question["answer"], question["explanation"])

    def test_cpp_pointer_lessons_cover_aliasing_constness_and_lifetime(self):
        for stem, locales in EMBEDDED_CPP_POINTER_TERMS.items():
            for locale, terms in locales.items():
                lesson = read_json(ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json")
                spans = lesson["spans"]
                with self.subTest(stem=stem, locale=locale):
                    self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                    self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") and s.get("alt") for s in spans))
                    self.assertTrue(any(s.get("type") == "warning" for s in spans))
                    self.assertTrue(any(s.get("type") == "tip" for s in spans))
                    self.assertTrue(lesson["sources"])
                    dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                    entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                    for term in terms:
                        matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))
                    quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json")
                    self.assertEqual(len(quiz["questions"]), 6)
                    for question in quiz["questions"][-2:]:
                        self.assertEqual(question["topicId"], f"embedded_{stem}_{locale}")
                        self.assertNotEqual(question["answer"], question["explanation"])

    def test_cpp_text_buffer_lesson_covers_capacity_and_truncation(self):
        for locale, terms in EMBEDDED_CPP_TEXT_TERMS.items():
            lesson = read_json(ROOT / "courses" / "embedded" / locale / "topics" / "cpp_string_char_buffer.json")
            spans = lesson["spans"]
            with self.subTest(locale=locale):
                self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") for s in spans))
                self.assertTrue(any(s.get("type") == "warning" for s in spans))
                self.assertTrue(lesson["sources"])
                dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                for term in terms:
                    matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))
                quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_cpp_string_char_buffer_{locale}.json")
                self.assertEqual(len(quiz["questions"]), 6)
                for question in quiz["questions"][-2:]:
                    self.assertEqual(question["topicId"], f"embedded_cpp_string_char_buffer_{locale}")
                    self.assertNotEqual(question["answer"], question["explanation"])

    def test_gpio_lesson_covers_pullup_logic_and_board_limits(self):
        for locale, terms in EMBEDDED_GPIO_TERMS.items():
            relative = f"courses/embedded/{locale}/topics/arduino_arduino_gpio.json"
            lesson = read_json(ROOT / relative)
            spans = lesson["spans"]
            with self.subTest(locale=locale):
                self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") for s in spans))
                self.assertTrue(any(s.get("type") == "warning" for s in spans))
                self.assertTrue(any(s.get("type") == "tip" for s in spans))
                index = read_json(ROOT / "courses" / "embedded" / locale / "index.json")
                indexed = next((topic for topic in walk_topics(index.get("categories", [])) if topic.get("file") == relative), None)
                self.assertIsNotNone(indexed)
                self.assertEqual(indexed["title"], lesson["title"])
                dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                for term in terms:
                    matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(matches[0].get("short"))
                    self.assertTrue(matches[0].get("detail"))
                    self.assertTrue(matches[0].get("example"))
                quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_arduino_arduino_gpio_{locale}.json")
                self.assertEqual(len(quiz["questions"]), 6)
                self.assertTrue(all(q["topicId"] == f"embedded_arduino_arduino_gpio_{locale}" for q in quiz["questions"]))
                self.assertTrue(all(q["answer"] != q["explanation"] for q in quiz["questions"]))

    def test_adc_pwm_lessons_cover_conversion_and_duty_cycle(self):
        for stem, locales in EMBEDDED_ADC_PWM_TERMS.items():
            for locale, terms in locales.items():
                relative = f"courses/embedded/{locale}/topics/{stem}.json"
                lesson = read_json(ROOT / relative)
                spans = lesson["spans"]
                with self.subTest(stem=stem, locale=locale):
                    self.assertEqual(len([s for s in spans if s.get("type") == "code"]), 2)
                    self.assertTrue(any(s.get("type") == "diagram" and s.get("caption") for s in spans))
                    self.assertTrue(any(s.get("type") == "warning" for s in spans))
                    self.assertTrue(any(s.get("type") == "tip" for s in spans))
                    self.assertTrue(lesson["firstUseTerms"])
                    index = read_json(ROOT / "courses" / "embedded" / locale / "index.json")
                    indexed = next((topic for topic in walk_topics(index.get("categories", [])) if topic.get("file") == relative), None)
                    self.assertIsNotNone(indexed)
                    self.assertEqual(indexed["title"], lesson["title"])
                    dictionary = read_json(ROOT / "courses" / "embedded" / locale / "dictionary.json")
                    entries = [e for section in dictionary.get("sections", []) for e in section.get("entries", [])]
                    for term in terms:
                        matches = [e for e in entries if e.get("term", "").casefold() == term.casefold()]
                        self.assertEqual(len(matches), 1)
                        self.assertTrue(matches[0].get("short"))
                        self.assertTrue(matches[0].get("detail"))
                        self.assertTrue(matches[0].get("example"))
                    quiz = read_json(ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json")
                    self.assertEqual(len(quiz["questions"]), 6)
                    self.assertTrue(all(q["topicId"] == f"embedded_{stem}_{locale}" for q in quiz["questions"]))
                    self.assertTrue(all(q["answer"] != q["explanation"] for q in quiz["questions"]))

    def test_rewritten_quizzes_measure_reasoning_not_answer_repetition(self):
        for course, filename in (
            ("embedded", "arduino_arduino_buses"),
            ("sql", "015_sql_joins"),
            ("networking", "cisco_module_2"),
        ):
            for locale in LOCALES:
                lesson = read_json(ROOT / "courses" / course / locale / "topics" / f"{filename}.json")
                test = read_json(ROOT / "courses" / course / locale / "tests" / f"{lesson['testId']}.json")
                with self.subTest(course=course, locale=locale):
                    expected_count = 6 if course == "networking" else 4
                    self.assertEqual(len(test["questions"]), expected_count)
                    for question in test["questions"]:
                        self.assertIn(question["answer"], question["options"])
                        self.assertEqual(len(question["options"]), len(set(question["options"])))
                        self.assertNotEqual(question["answer"].strip(), question["explanation"].strip())
                        self.assertTrue(question["explanation"].strip())
                        self.assertEqual(question["topicId"], lesson["id"])


if __name__ == "__main__":
    unittest.main()
