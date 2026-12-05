import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions",
    "https://docs.python.org/3/library/functions.html#zip",
    "https://docs.python.org/3/library/functions.html#enumerate",
    "https://docs.python.org/3/reference/expressions.html#generator-expressions",
    "https://docs.python.org/3/glossary.html#term-iterable",
]
TERM_ALIASES = {
    "az": {
        "Siyahı yaradan ifadə": ("List comprehension",),
        "Lüğət yaradan ifadə": ("Lüğət comprehension",),
    },
    "tr": {
        "Liste üreticisi": ("List comprehension",),
        "Sözlük üreticisi": ("Sözlük comprehension",),
    },
    "en": {
        "List comprehension": ("list comprehension",),
        "Dictionary comprehension": ("dictionary comprehension",),
    },
    "ru": {},
}
TERMS_HEADINGS = {
    "az": "İlk dəfə keçən anlayışlar",
    "tr": "İlk kez geçen kavramlar",
    "en": "Terms first introduced here",
    "ru": "Новые термины",
}
EXAMPLE_LABELS = {
    "az": "Nümunə",
    "tr": "Örnek",
    "en": "Example",
    "ru": "Пример",
}

CONTENT = {
    "en": {
        "title": "List and dictionary comprehensions",
        "scene": "A sensor log contains missing readings and several parallel columns. The report needs cleaned values and a name-to-reading mapping without a long block of bookkeeping code.",
        "model": "Read a comprehension in the same order as a loop: take each item from the iterable, optionally keep it with `if`, then evaluate the expression. A list comprehension eagerly builds the whole list. `zip` pairs items by position and `enumerate` supplies an index; neither makes mismatched input lengths magically equal.",
        "step1": "The ordinary loop is explicit and easy to debug. It starts with an empty result, skips missing readings, and appends a rounded value. That is a good choice when each row needs several branches or side effects.",
        "code1": "raw = [21.04, None, 18.5, 21.04]\ncleaned = []\nfor value in raw:\n    if value is not None:\n        cleaned.append(round(value, 1))\nprint(cleaned)",
        "out1": "[21.0, 18.5, 21.0]",
        "step2": "When the transformation is short, state the output expression first and filter after the loop clause. A dictionary comprehension combines parallel names and values with `zip`; `enumerate` numbers the resulting readings without a manually updated counter.",
        "code2": "raw = [21.04, None, 18.5, 21.04]\ncleaned = [round(value, 1) for value in raw if value is not None]\nnames = ['north', 'south', 'west']\nby_name = {name: value for name, value in zip(names, cleaned)}\nnumbered = list(enumerate(cleaned, start=1))\nprint(cleaned)\nprint(by_name)\nprint(numbered)",
        "out2": "[21.0, 18.5, 21.0]\n{'north': 21.0, 'south': 18.5, 'west': 21.0}\n[(1, 21.0), (2, 18.5), (3, 21.0)]",
        "edge": "A comprehension builds a list in memory, so a huge or unbounded input may need a generator expression instead. `zip` stops at the shortest input by default; when equal lengths are required, use `zip(names, values, strict=True)` (Python 3.10+) so a mismatch raises `ValueError`. Avoid deeply nested comprehensions when a loop is clearer.",
        "activity": "Predict the second output if `names` has only two items. Then change `zip(names, cleaned)` to `zip(names, cleaned, strict=True)`: what should happen? Rewrite the filter as a separate loop if it needs to log each rejected row.",
        "rules": ["Use a comprehension for a short transform/filter.", "Put the produced expression before the `for` clause.", "Use a dictionary comprehension for explicit key-value pairs.", "`enumerate` replaces a manually maintained counter.", "`zip` pairs by position and normally stops at the shortest input."],
        "diagram": "input iterable → optional `if` filter → output expression → new list/dict",
        "terms": [
            ("List comprehension", "Builds a list by evaluating an expression for each kept input item.", "It replaces a short loop that appends transformed values.", "[round(x, 1) for x in values if x is not None]"),
            ("Dictionary comprehension", "Builds a dictionary from key-value expressions over an iterable.", "It expresses a mapping transformation without a separate empty dictionary and assignment loop.", "{name: value for name, value in zip(names, values)}"),
            ("zip()", "Pairs items from iterables by position, stopping at the shortest input by default.", "Parallel labels and readings are paired; strict=True can reject unequal lengths.", "zip(names, values, strict=True)"),
            ("Generator expression", "Creates an iterator that computes each value only when requested.", "It avoids allocating a full output list for a large stream.", "(round(x, 1) for x in values if x is not None)"),
            ("Iterable", "An object that can provide an iterator for its values.", "The comprehension requests values from this input source.", "for value in readings"),
            ("enumerate()", "Produces each iterable item together with an incrementing index.", "It avoids a separate counter when a report numbers rows.", "enumerate(values, start=1)"),
        ],
        "ids": ["python-list-comprehension", "python-dictionary-comprehension", "python-zip", "python-generator-expression", "python-iterable"],
    },
    "az": {
        "title": "Siyahı və lüğət yaradan ifadələr",
        "scene": "Sensor jurnalında boş ölçmələr və bir neçə paralel sütun var. Hesabat üçün təmizlənmiş dəyərlər və ad–ölçmə xəritəsi lazımdır; bunu çoxlu yardımçı dəyişənlərlə yazmaq istəmirik.",
        "model": "Belə ifadəni dövr kimi oxu: iterasiyadan elementi götür, `if` ilə lazım gələrsə saxla, sonra nəticəni hesabla. Siyahı yaradan ifadə nəticənin hamısını yaddaşda yaradır. `zip` elementləri mövqeyə görə cütləşdirir, `enumerate` isə indeks verir; fərqli uzunluqlu girişləri öz-özünə bərabərləşdirmir.",
        "step1": "Adi dövr açıq və sazlaması asandır. Boş nəticə yaradır, olmayan ölçmələri ötürür və yuvarlaq dəyəri əlavə edir. Hər sətirdə bir neçə şərt və ya yan təsir varsa, bu üsul daha aydın ola bilər.",
        "code1": "raw = [21.04, None, 18.5, 21.04]\ncleaned = []\nfor value in raw:\n    if value is not None:\n        cleaned.append(round(value, 1))\nprint(cleaned)",
        "out1": "[21.0, 18.5, 21.0]",
        "step2": "Çevirmə qısadırsa, əvvəl nəticə ifadəsini yaz, filtri isə dövr hissəsindən sonra qoy. Lüğət yaradan ifadə `zip` ilə paralel ad və dəyərləri birləşdirir; `enumerate` sayğacı əl ilə dəyişmədən ölçmələri nömrələyir.",
        "code2": "raw = [21.04, None, 18.5, 21.04]\ncleaned = [round(value, 1) for value in raw if value is not None]\nnames = ['north', 'south', 'west']\nby_name = {name: value for name, value in zip(names, cleaned)}\nnumbered = list(enumerate(cleaned, start=1))\nprint(cleaned)\nprint(by_name)\nprint(numbered)",
        "out2": "[21.0, 18.5, 21.0]\n{'north': 21.0, 'south': 18.5, 'west': 21.0}\n[(1, 21.0), (2, 18.5), (3, 21.0)]",
        "edge": "Comprehension siyahını bütövlükdə yaddaşda yaradır; çox böyük və ya sonu bilinməyən giriş üçün generator ifadəsi seç. `zip` standart olaraq ən qısa girişdə dayanır; uzunluqlar bərabər olmalıdırsa Python 3.10+ versiyasında `zip(names, values, strict=True)` uyğunsuzluqda `ValueError` verir. Dərin iç-içə comprehension əvəzinə dövr yazmaq daha aydın ola bilər.",
        "activity": "`names` yalnız iki elementli olsa, ikinci çıxış necə dəyişər? Sonra `zip(names, cleaned, strict=True)` yaz: nə baş verməlidir? Rədd edilən hər sətri jurnala yazmaq lazımdırsa, filtri ayrıca dövrə çevir.",
        "rules": ["Qısa çevirmə və filtr üçün yaradan ifadədən istifadə et.", "Nəticə ifadəsini `for` hissəsindən əvvəl yaz.", "Açar-dəyər cütləri üçün lüğət yaradan ifadəni seç.", "`enumerate` əl ilə sayğac artırmağı əvəz edir.", "`zip` mövqeyə görə cütləşdirir və adətən ən qısa girişdə dayanır."],
        "diagram": "giriş iterasiyası → seçim üçün `if` → nəticə ifadəsi → yeni siyahı/lüğət",
        "terms": [
            ("Siyahı yaradan ifadə", "Saxlanılan hər giriş elementi üçün ifadəni hesablayıb siyahı yaradır.", "Dəyişdirilmiş dəyərləri `append` edən qısa dövrü əvəz edir.", "[round(x, 1) for x in values if x is not None]"),
            ("Lüğət yaradan ifadə", "İterasiya üzərində açar-dəyər ifadələrindən lüğət yaradır.", "Boş lüğət və ayrıca təyinat dövrü əvəzinə çevirməni bir ifadədə göstərir.", "{name: value for name, value in zip(names, values)}"),
            ("zip()", "İterasiyalardakı elementləri mövqeyə görə cütləşdirir və standartda ən qısa girişdə dayanır.", "Paralel ad və ölçmələri cütləşdirir; strict=True fərqli uzunluqları rədd edə bilər.", "zip(names, values, strict=True)"),
            ("Generator ifadəsi", "Hər dəyəri tələb olunduqda hesablayan iterator yaradır.", "Böyük axın üçün tam nəticə siyahısının yaddaşda ayrılmasının qarşısını alır.", "(round(x, 1) for x in values if x is not None)"),
            ("İterasiya oluna bilən obyekt", "Dəyərləri üzərində iterator təqdim edə bilən obyektdir.", "Comprehension giriş mənbəyindən dəyərləri bu yolla götürür.", "for value in readings"),
            ("enumerate()", "Hər elementi artan indekslə birlikdə verir.", "Hesabat sətirlərini nömrələmək üçün ayrıca sayğac saxlamağa ehtiyac qoymur.", "enumerate(values, start=1)"),
        ],
        "ids": ["python-list-comprehension", "python-dictionary-comprehension", "python-zip", "python-generator-expression", "python-iterable"],
    },
    "tr": {
        "title": "Liste ve sözlük üreticileri",
        "scene": "Sensör günlüğünde eksik ölçümler ve paralel sütunlar bulunuyor. Rapor için temizlenmiş değerler ve ad–ölçüm eşlemesi gerekiyor; bunu çok sayıda yardımcı değişkenle yapmak istemiyoruz.",
        "model": "Üretici ifadeyi bir döngü gibi oku: yineleyiciden öğeyi al, gerekiyorsa `if` ile tut, ardından ifadeyi hesapla. Liste üreticisi tüm sonucu bellekte oluşturur. `zip` öğeleri konumlarına göre eşler, `enumerate` ise indeks verir; uzunlukları farklı girdileri kendiliğinden eşitlemez.",
        "step1": "Normal döngü açık ve hata ayıklaması kolaydır. Boş sonuç oluşturur, eksik ölçümleri atlar ve yuvarlanmış değeri ekler. Her satırda birkaç koşul veya yan etki varsa bu biçim daha anlaşılır olabilir.",
        "code1": "raw = [21.04, None, 18.5, 21.04]\ncleaned = []\nfor value in raw:\n    if value is not None:\n        cleaned.append(round(value, 1))\nprint(cleaned)",
        "out1": "[21.0, 18.5, 21.0]",
        "step2": "Dönüşüm kısaysa üretilen ifadeyi başta, filtreyi döngü bölümünden sonra belirt. Sözlük üreticisi `zip` ile paralel adları ve değerleri birleştirir; `enumerate` sayacı elle artırmadan ölçümlere sıra numarası verir.",
        "code2": "raw = [21.04, None, 18.5, 21.04]\ncleaned = [round(value, 1) for value in raw if value is not None]\nnames = ['north', 'south', 'west']\nby_name = {name: value for name, value in zip(names, cleaned)}\nnumbered = list(enumerate(cleaned, start=1))\nprint(cleaned)\nprint(by_name)\nprint(numbered)",
        "out2": "[21.0, 18.5, 21.0]\n{'north': 21.0, 'south': 18.5, 'west': 21.0}\n[(1, 21.0), (2, 18.5), (3, 21.0)]",
        "edge": "Liste üreticisi sonucun tamamını bellekte oluşturur; çok büyük veya sınırsız girdide üreteç ifadesi kullan. `zip` varsayılan olarak en kısa girdide durur; uzunluklar eşit olmalıysa Python 3.10+ sürümünde `zip(names, values, strict=True)` uyumsuzlukta `ValueError` üretir. İç içe üreticiler okunmuyorsa normal döngü daha iyidir.",
        "activity": "`names` yalnızca iki öğe içerirse ikinci çıktı nasıl değişir? Ardından `zip(names, cleaned, strict=True)` kullan: ne olmalı? Reddedilen her satırı günlüğe yazman gerekiyorsa filtreyi ayrı bir döngüye taşı.",
        "rules": ["Kısa dönüşüm ve filtrelerde üretici kullan.", "Üretilen ifadeyi `for` bölümünden önce yaz.", "Anahtar-değer eşlemesi için sözlük üreticisi seç.", "`enumerate` elle sayaç artırmayı önler.", "`zip` konumlara göre eşler ve normalde en kısa girdide durur."],
        "diagram": "girdi yineleyicisi → isteğe bağlı `if` filtresi → sonuç ifadesi → yeni liste/sözlük",
        "terms": [
            ("Liste üreticisi", "Tutulan her girdi öğesi için ifade hesaplayarak liste oluşturur.", "Dönüştürülen değerleri `append` eden kısa bir döngünün yerini alır.", "[round(x, 1) for x in values if x is not None]"),
            ("Sözlük üreticisi", "Bir yineleyici üzerindeki anahtar-değer ifadelerinden sözlük oluşturur.", "Boş sözlük ve ayrı atama döngüsü yerine dönüşümü tek ifadede gösterir.", "{name: value for name, value in zip(names, values)}"),
            ("zip()", "Yineleyicilerdeki öğeleri konumlarına göre eşler; varsayılan olarak en kısa girdide durur.", "Paralel adları ve ölçümleri eşler; strict=True farklı uzunlukları reddedebilir.", "zip(names, values, strict=True)"),
            ("Üreteç ifadesi", "Her değeri istendiğinde hesaplayan bir yineleyici oluşturur.", "Büyük akışlarda tam sonuç listesini bellekte ayırmayı önler.", "(round(x, 1) for x in values if x is not None)"),
            ("Yinelenebilir nesne", "Değerleri için bir yineleyici sağlayabilen nesnedir.", "Üretici ifade, girdideki değerleri bu kaynaktan alır.", "for value in readings"),
            ("enumerate()", "Her öğeyi artan bir indeksle birlikte üretir.", "Rapor satırlarını numaralamak için ayrı sayaç gereksinimini kaldırır.", "enumerate(values, start=1)"),
        ],
        "ids": ["python-list-comprehension", "python-dictionary-comprehension", "python-zip", "python-generator-expression", "python-iterable"],
    },
    "ru": {
        "title": "Списковые и словарные включения",
        "scene": "В журнале датчиков есть пропущенные измерения и несколько параллельных столбцов. Отчёту нужны очищенные значения и сопоставление имени с показанием без большого количества вспомогательного кода.",
        "model": "Читай включение как цикл: возьми элемент из итератора, при необходимости оставь его через `if`, затем вычисли выражение. Списковое включение сразу создаёт весь список в памяти. `zip` сопоставляет элементы по позиции, а `enumerate` добавляет индекс; они не выравнивают входы разной длины.",
        "step1": "Обычный цикл явный и удобен для отладки. Он создаёт пустой результат, пропускает отсутствующие показания и добавляет округлённое значение. Такой вариант лучше, когда для каждой строки нужны дополнительные условия или побочные действия.",
        "code1": "raw = [21.04, None, 18.5, 21.04]\ncleaned = []\nfor value in raw:\n    if value is not None:\n        cleaned.append(round(value, 1))\nprint(cleaned)",
        "out1": "[21.0, 18.5, 21.0]",
        "step2": "Если преобразование короткое, поставь выражение результата в начале, а фильтр — после части `for`. Словарное включение соединяет имена и показания через `zip`; `enumerate` нумерует значения без ручного счётчика.",
        "code2": "raw = [21.04, None, 18.5, 21.04]\ncleaned = [round(value, 1) for value in raw if value is not None]\nnames = ['north', 'south', 'west']\nby_name = {name: value for name, value in zip(names, cleaned)}\nnumbered = list(enumerate(cleaned, start=1))\nprint(cleaned)\nprint(by_name)\nprint(numbered)",
        "out2": "[21.0, 18.5, 21.0]\n{'north': 21.0, 'south': 18.5, 'west': 21.0}\n[(1, 21.0), (2, 18.5), (3, 21.0)]",
        "edge": "Списковое включение хранит весь результат в памяти; для огромного или бесконечного ввода используй генераторное выражение. По умолчанию `zip` останавливается на самом коротком входе; если длины должны совпадать, `zip(names, values, strict=True)` в Python 3.10+ вызывает `ValueError` при несовпадении. Для сложной логики обычный цикл понятнее.",
        "activity": "Как изменится второй вывод, если в `names` останутся только два элемента? Затем включи `strict=True`: что должно произойти? Если нужно записывать каждую отклонённую строку в журнал, перепиши фильтр обычным циклом.",
        "rules": ["Используй включение для короткого преобразования и фильтра.", "Ставь выражение результата перед частью `for`.", "Для пар ключ-значение выбирай словарное включение.", "`enumerate` избавляет от ручного счётчика.", "`zip` сопоставляет позиции и обычно останавливается на коротком входе."],
        "diagram": "входной итератор → необязательный фильтр `if` → выражение результата → новый список/словарь",
        "terms": [
            ("Списковое включение", "Создаёт список, вычисляя выражение для каждого оставленного элемента.", "Заменяет короткий цикл, который добавляет преобразованные значения через `append`.", "[round(x, 1) for x in values if x is not None]"),
            ("Словарное включение", "Создаёт словарь из выражений ключ-значение для элементов итератора.", "Показывает преобразование отображения без отдельного пустого словаря и цикла присваивания.", "{name: value for name, value in zip(names, values)}"),
            ("zip()", "Сопоставляет элементы итераторов по позиции и по умолчанию останавливается на самом коротком.", "Соединяет параллельные имена и показания; strict=True выявляет разную длину.", "zip(names, values, strict=True)"),
            ("Выражение-генератор", "Создаёт итератор, который вычисляет каждое значение только по запросу.", "Не позволяет выделять в памяти полный список результата для большого потока.", "(round(x, 1) for x in values if x is not None)"),
            ("Итерируемый объект", "Объект, способный предоставить итератор для своих значений.", "Включение запрашивает у него элементы входных данных.", "for value in readings"),
            ("enumerate()", "Выдаёт элементы итератора вместе с возрастающим индексом.", "Позволяет нумеровать строки отчёта без отдельного счётчика.", "enumerate(values, start=1)"),
        ],
        "ids": ["python-list-comprehension", "python-dictionary-comprehension", "python-zip", "python-generator-expression", "python-iterable"],
    },
}


def main():
    for locale in LOCALES:
        content = CONTENT[locale]
        first_terms = content["terms"][: len(content["ids"])]
        content["terms_heading"] = TERMS_HEADINGS[locale]
        content["terms_text"] = "\n".join(
            f"`{term}` — {short} {detail} {EXAMPLE_LABELS[locale]}: `{example}`."
            for term, short, detail, example in first_terms
        )
        topic_path = ROOT / "courses" / "python" / locale / "topics" / "15_15_comprehensions.json"
        lesson = json.loads(topic_path.read_text(encoding="utf-8"))
        lesson["title"] = content["title"]
        lesson["sources"] = SOURCES
        lesson["spans"] = [
            {"type": "detail", "title": {"en": "Scenario", "az": "Səhnə", "tr": "Sahne", "ru": "Сценарий"}[locale], "text": content["scene"]},
            {"type": "detail", "title": {"en": "Mental model", "az": "Düşüncə modeli", "tr": "Zihinsel model", "ru": "Модель"}[locale], "text": content["model"]},
            {"type": "diagram", "id": "vitrine_python_comprehensions", "caption": content["diagram"], "alt": content["diagram"]},
            {"type": "text", "text": {"en": "Step 1 · Start with the direct approach\n", "az": "Mərhələ 1 · Əvvəl dövrlə başla\n", "tr": "Aşama 1 · Önce döngüyle başla\n", "ru": "Этап 1 · Сначала обычный цикл\n"}[locale], "bold": True},
            {"type": "text", "text": content["step1"] + "\n\n"},
            {"type": "code", "language": "python", "code": content["code1"], "showCopyButton": True},
            {"type": "code", "language": "text", "code": content["out1"], "showCopyButton": False},
            {"type": "text", "text": {"en": "Step 2 · Refine the solution\n", "az": "Mərhələ 2 · Yığcam həllə keç\n", "tr": "Aşama 2 · Daha kısa çözüm\n", "ru": "Этап 2 · Сократи решение\n"}[locale], "bold": True},
            {"type": "text", "text": content["step2"] + "\n\n"},
            {"type": "code", "language": "python", "code": content["code2"], "showCopyButton": True},
            {"type": "code", "language": "text", "code": content["out2"], "showCopyButton": False},
            {"type": "warning", "title": {"en": "Edge case and common mistake", "az": "Kənar hal və yayğın səhv", "tr": "Sınır durumu ve yaygın hata", "ru": "Крайний случай и частая ошибка"}[locale], "text": content["edge"]},
            {"type": "tip", "title": {"en": "Your turn", "az": "Sən yoxla", "tr": "Şimdi sen dene", "ru": "Попробуй сам"}[locale], "text": content["activity"]},
            {"type": "text", "text": {"en": "Rules to keep\n", "az": "Yadda saxla\n", "tr": "Uygulanabilir kurallar\n", "ru": "Практические правила\n"}[locale], "bold": True},
            {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n\n"},
            {"type": "text", "text": content["terms_heading"] + "\n", "bold": True},
            {"type": "text", "text": content["terms_text"] + "\n"},
        ]
        lesson["firstUseTerms"] = content["ids"]
        lesson["requires_visual"] = True
        lesson["visual_description"] = content["diagram"]
        lesson["estimatedMinutes"] = 12
        topic_path.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        index_path = ROOT / "courses" / "python" / locale / "index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))

        def update(nodes):
            for node in nodes:
                if node.get("file") == f"courses/python/{locale}/topics/15_15_comprehensions.json":
                    node["title"] = content["title"]
                    node["sources"] = SOURCES
                update(node.get("topics", []))
                update(node.get("categories", []))

        update(index.get("categories", []))
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        dictionary_path = ROOT / "courses" / "python" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
        section = next((item for item in dictionary["sections"] if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in content["terms"]:
            aliases = TERM_ALIASES[locale].get(term, ())
            entry = next(
                (
                    item
                    for item in entries
                    if item.get("term", "").casefold()
                    in {term.casefold(), *(alias.casefold() for alias in aliases)}
                ),
                None,
            )
            if entry is None:
                entry = {"term": term, "kind": "technical term"}
                section.setdefault("entries", []).append(entry)
                entries.append(entry)
            entry.update({"term": term, "short": short, "detail": detail, "example": example})
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Rewrote Python comprehension lessons in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
