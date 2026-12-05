import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://docs.python.org/3/tutorial/classes.html#iterators",
    "https://docs.python.org/3/tutorial/classes.html#generators",
    "https://docs.python.org/3/library/functions.html#next",
]

CONTENT = {
    "en": {
        "title": "Iterators and generators",
        "scene": "A sensor log may be much larger than memory. A report should skip blank rows and process each valid reading once instead of building several full-size intermediate lists.",
        "model": "An iterable can provide an iterator; the iterator remembers its current position. Each `next()` advances it. A generator is an iterator whose function pauses at `yield` and resumes with its local state intact. A `for` loop handles the end-of-stream signal for you.",
        "stage1": "The direct approach creates a second list containing every parsed reading. It is convenient for small inputs and lets you revisit the result, but the complete output occupies memory.",
        "code1": "from io import StringIO\n\nlog = StringIO('21.04\\n\\n18.5\\n21.04\\n')\nreadings = [round(float(line), 1) for line in log if line.strip()]\nprint(readings)",
        "out1": "[21.0, 18.5, 21.0]",
        "stage2": "Now yield one parsed value at a time. The generator pauses after each `yield`; `next` consumes one value, and `list` consumes only what remains. A file object can replace `StringIO` for a real log.",
        "code2": "from io import StringIO\n\ndef readings_from(log):\n    for line in log:\n        if line.strip():\n            yield round(float(line), 1)\n\nstream = readings_from(StringIO('21.04\\n\\n18.5\\n21.04\\n'))\nprint(next(stream, None))\nprint(list(stream))\nprint(list(stream))",
        "out2": "21.0\n[18.5, 21.0]\n[]",
        "edge": "An iterator is one-pass: after `list(stream)` consumes the rest, another pass is empty. Calling `next(stream)` on an exhausted iterator raises `StopIteration`; `next(stream, default)` supplies a fallback. If you need repeated reports, create a fresh iterator or keep the data in a list.",
        "activity": "Predict the second output if the first `next(stream, None)` is removed. Then replace it with `next(stream)` after the stream is exhausted: which exception appears, and why?",
        "rules": ["Use a list when you need indexing or repeated passes.", "Use a generator when values can be processed one at a time.", "`yield` pauses and preserves the generator's local state.", "A `for` loop stops cleanly when the iterator is exhausted.", "Recreate a consumed iterator when you need another pass."],
        "diagram": "log lines → iterator position → parse/filter → yield one reading → resume on next request",
        "terms_heading": "Terms first introduced here",
        "terms": [
            ("Iterable", "An object that can provide an iterator.", "A `for` loop asks the log stream for an iterator before reading its lines.", "for line in log"),
            ("Iterator", "An object that returns the next item and remembers its position.", "`next()` advances the stream instead of restarting it.", "next(stream, None)"),
            ("Generator", "An iterator created by a generator function or expression; it produces values on demand.", "The log parser can yield each converted value without building the result list.", "def readings_from(log):"),
            ("yield", "Produces a value from a generator and suspends the function until it is resumed.", "The parser hands one reading to its caller and keeps its loop state.", "yield round(float(line), 1)"),
            ("StopIteration", "The signal raised when an iterator has no next item.", "It explains why `next` without a default fails after exhaustion; `for` handles it automatically.", "next(stream)"),
        ],
        "ids": ["python-iterable", "python-iterator", "python-generator", "python-yield", "python-stop-iteration"],
    },
    "az": {
        "title": "İteratorlar və generatorlar",
        "scene": "Sensor jurnalı yaddaşdan böyük ola bilər. Hesabat boş sətirləri ötürüb hər ölçməni bir dəfə emal etməlidir; aralıq nəticələrin tam siyahılarını yaratmaq lazım deyil.",
        "model": "İterasiya oluna bilən obyekt iterator təqdim edə bilər; iterator cari mövqeyi yadda saxlayır. Hər `next()` növbəti elementi götürür. Generator `yield` nöqtəsində dayanan və sonra yerli vəziyyətini saxlayaraq davam edən funksiyadan yaranan iteratordur. `for` dövrü bitmə siqnalını özü idarə edir.",
        "stage1": "Birbaşa həll çevrilmiş bütün ölçmələri ikinci siyahıda saxlayır. Kiçik giriş üçün rahatdır və nəticəni təkrar oxumağa imkan verir, amma tam nəticə yaddaş tutur.",
        "code1": "from io import StringIO\n\nlog = StringIO('21.04\\n\\n18.5\\n21.04\\n')\nreadings = [round(float(line), 1) for line in log if line.strip()]\nprint(readings)",
        "out1": "[21.0, 18.5, 21.0]",
        "stage2": "İndi hər çevrilmiş dəyəri bir-bir `yield` et. Generator hər `yield`-dən sonra dayanır; `next` bir dəyər, `list` isə qalanları götürür. Real jurnalda `StringIO` əvəzinə fayl obyekti işlətmək olar.",
        "code2": "from io import StringIO\n\ndef readings_from(log):\n    for line in log:\n        if line.strip():\n            yield round(float(line), 1)\n\nstream = readings_from(StringIO('21.04\\n\\n18.5\\n21.04\\n'))\nprint(next(stream, None))\nprint(list(stream))\nprint(list(stream))",
        "out2": "21.0\n[18.5, 21.0]\n[]",
        "edge": "Iterator bir dəfəlikdir: `list(stream)` qalanları götürdükdən sonra növbəti keçid boş olur. Tükənmiş iteratorda `next(stream)` `StopIteration` xətası yaradır; `next(stream, default)` ehtiyat dəyər qaytarır. Hesabatı təkrarlamaq lazımdırsa yeni iterator yarat və ya siyahıda saxla.",
        "activity": "İlk `next(stream, None)` çağırışını silsən, ikinci çıxış necə dəyişər? Sonra iterator tükənəndən sonra `next(stream)` çağır: hansı xəta yaranacaq və niyə?",
        "rules": ["İndeks və təkrar keçid lazımdırsa siyahı seç.", "Elementləri bir-bir emal etmək üçün generator seç.", "`yield` funksiyanı dayandırır və yerli vəziyyəti saxlayır.", "`for` tükənmiş iteratoru səliqəli dayandırır.", "İterator tükənəndən sonra yeni keçid üçün yenisini yarat."],
        "diagram": "jurnal sətirləri → iterator mövqeyi → oxu/filtr → bir ölçməni yield et → növbəti sorğuda davam et",
        "terms_heading": "İlk dəfə keçən anlayışlar",
        "terms": [
            ("İterasiya oluna bilən obyekt", "Iterator təqdim edə bilən obyektdir.", "`for` dövrü jurnal sətirlərini oxumazdan əvvəl ondan iterator alır.", "for line in log"),
            ("Iterator", "Növbəti elementi verən və cari mövqeyi saxlayan obyektdir.", "`next()` jurnalı əvvələ qaytarmadan irəlilədir.", "next(stream, None)"),
            ("Generator", "Generator funksiyası və ya ifadəsi ilə yaradılan, dəyərləri ehtiyac olduqca verən iteratordur.", "Jurnal oxuyucusu nəticə siyahısı yaratmadan hər çevrilmiş dəyəri ötürə bilər.", "def readings_from(log):"),
            ("yield", "Generatordan dəyər verir və funksiya davam edənə qədər icranı dayandırır.", "Oxuyucu bir ölçməni qaytarır, dövr vəziyyətini saxlayır.", "yield round(float(line), 1)"),
            ("StopIteration", "Iteratorun növbəti elementi olmadığını bildirən siqnaldır.", "`next` ehtiyat dəyərsiz çağırıldıqda tükənməni izah edir; `for` bunu özü idarə edir.", "next(stream)"),
        ],
        "ids": ["python-iterable", "python-iterator", "python-generator", "python-yield", "python-stop-iteration"],
    },
    "tr": {
        "title": "Yineleyiciler ve üreteçler",
        "scene": "Sensör günlüğü belleğe sığmayacak kadar büyük olabilir. Rapor boş satırları atlayıp her ölçümü bir kez işlemeli; araya tam boyutlu listeler oluşturmamalıdır.",
        "model": "Yinelenebilir bir nesne yineleyici sağlayabilir; yineleyici bulunduğu konumu hatırlar. Her `next()` çağrısı sıradaki öğeye ilerler. Üreteç, `yield` noktasında durup yerel durumunu koruyarak devam eden bir fonksiyonun oluşturduğu yineleyicidir. `for` döngüsü bitiş sinyalini kendisi yönetir.",
        "stage1": "Doğrudan çözüm dönüştürülen tüm ölçümleri ikinci bir listede saklar. Küçük girdilerde kullanışlıdır ve sonucu tekrar gezmeye izin verir; ancak tüm çıktı bellekte yer kaplar.",
        "code1": "from io import StringIO\n\nlog = StringIO('21.04\\n\\n18.5\\n21.04\\n')\nreadings = [round(float(line), 1) for line in log if line.strip()]\nprint(readings)",
        "out1": "[21.0, 18.5, 21.0]",
        "stage2": "Şimdi dönüştürülen değerleri teker teker `yield` et. Üreteç her `yield` sonrasında durur; `next` bir değer, `list` ise kalanları tüketir. Gerçek günlükte `StringIO` yerine dosya nesnesi kullanılabilir.",
        "code2": "from io import StringIO\n\ndef readings_from(log):\n    for line in log:\n        if line.strip():\n            yield round(float(line), 1)\n\nstream = readings_from(StringIO('21.04\\n\\n18.5\\n21.04\\n'))\nprint(next(stream, None))\nprint(list(stream))\nprint(list(stream))",
        "out2": "21.0\n[18.5, 21.0]\n[]",
        "edge": "Yineleyici tek geçişlidir: `list(stream)` kalan öğeleri tükettikten sonra ikinci geçiş boş olur. Tükenmiş yineleyicide `next(stream)` `StopIteration` üretir; `next(stream, default)` yedek değer döndürür. Raporu yeniden çalıştırmak gerekiyorsa yeni yineleyici oluştur veya veriyi listede tut.",
        "activity": "İlk `next(stream, None)` çağrısını kaldırırsan ikinci çıktı nasıl değişir? Ardından tükenmiş akışta `next(stream)` çağır: hangi hata oluşur, neden?",
        "rules": ["İndeks veya tekrar geçiş gerekiyorsa liste kullan.", "Öğeleri tek tek işlemek için üreteç kullan.", "`yield` fonksiyonu duraklatır ve yerel durumunu korur.", "`for` tükenmiş yineleyiciyi düzgünce sonlandırır.", "Yineleyici tükendikten sonra yeni geçiş için yenisini oluştur."],
        "diagram": "günlük satırları → yineleyici konumu → oku/filtrele → bir ölçüm yield et → sonraki istekte devam et",
        "terms_heading": "İlk kez geçen kavramlar",
        "terms": [
            ("Yinelenebilir nesne", "Bir yineleyici sağlayabilen nesnedir.", "`for` döngüsü günlük satırlarını okumadan önce bu nesneden yineleyici alır.", "for line in log"),
            ("Yineleyici", "Sıradaki öğeyi veren ve mevcut konumunu saklayan nesnedir.", "`next()` akışı başa sarmadan ilerletir.", "next(stream, None)"),
            ("Üreteç", "Üreteç fonksiyonu veya ifadesiyle oluşturulan, değerleri ihtiyaç oldukça üreten yineleyicidir.", "Günlük ayrıştırıcı, sonuç listesini oluşturmadan dönüştürülen değerleri aktarabilir.", "def readings_from(log):"),
            ("yield", "Üreteçten değer verir ve devam edilene kadar fonksiyonu askıya alır.", "Ayrıştırıcı bir ölçümü verirken döngü durumunu korur.", "yield round(float(line), 1)"),
            ("StopIteration", "Yineleyicide sıradaki öğe kalmadığını bildiren sinyaldir.", "`next` yedek değer olmadan çağrıldığında tükenmeyi açıklar; `for` bunu kendisi yönetir.", "next(stream)"),
        ],
        "ids": ["python-iterable", "python-iterator", "python-generator", "python-yield", "python-stop-iteration"],
    },
    "ru": {
        "title": "Итераторы и генераторы",
        "scene": "Журнал датчиков может быть больше доступной памяти. Отчёту нужно пропускать пустые строки и обрабатывать каждое показание один раз, не создавая несколько полных промежуточных списков.",
        "model": "Итерируемый объект может предоставить итератор, который запоминает текущую позицию. Каждый вызов `next()` продвигает его к следующему элементу. Генератор — итератор, созданный функцией, которая приостанавливается на `yield` и продолжает работу с сохранённым локальным состоянием. Цикл `for` сам обрабатывает завершение потока.",
        "stage1": "Прямой вариант сохраняет все преобразованные показания во втором списке. Для небольшого ввода это удобно и позволяет пройти результат повторно, но весь вывод занимает память.",
        "code1": "from io import StringIO\n\nlog = StringIO('21.04\\n\\n18.5\\n21.04\\n')\nreadings = [round(float(line), 1) for line in log if line.strip()]\nprint(readings)",
        "out1": "[21.0, 18.5, 21.0]",
        "stage2": "Теперь выдавай преобразованные значения по одному через `yield`. Генератор приостанавливается после каждого значения; `next` получает одно, а `list` — только оставшиеся. Для реального журнала вместо `StringIO` можно передать файловый объект.",
        "code2": "from io import StringIO\n\ndef readings_from(log):\n    for line in log:\n        if line.strip():\n            yield round(float(line), 1)\n\nstream = readings_from(StringIO('21.04\\n\\n18.5\\n21.04\\n'))\nprint(next(stream, None))\nprint(list(stream))\nprint(list(stream))",
        "out2": "21.0\n[18.5, 21.0]\n[]",
        "edge": "Итератор проходится один раз: после того как `list(stream)` заберёт остаток, повторный проход будет пустым. Вызов `next(stream)` у исчерпанного итератора вызывает `StopIteration`; `next(stream, default)` возвращает запасное значение. Для повторного отчёта создай новый итератор или сохрани данные в списке.",
        "activity": "Как изменится второй вывод, если убрать первый вызов `next(stream, None)`? Затем вызови `next(stream)` после исчерпания потока: какое исключение появится и почему?",
        "rules": ["Используй список, если нужны индексы или повторные проходы.", "Используй генератор, если значения можно обрабатывать по одному.", "`yield` приостанавливает функцию и сохраняет её локальное состояние.", "Цикл `for` корректно завершает перебор исчерпанного итератора.", "Создавай новый итератор, если нужен повторный проход."],
        "diagram": "строки журнала → позиция итератора → разбор/фильтр → одно показание через yield → продолжение по следующему запросу",
        "terms_heading": "Новые термины",
        "terms": [
            ("Итерируемый объект", "Объект, способный предоставить итератор.", "Цикл `for` получает у потока журнала итератор перед чтением строк.", "for line in log"),
            ("Итератор", "Объект, который возвращает следующий элемент и хранит текущую позицию.", "`next()` продвигает поток, не начиная его заново.", "next(stream, None)"),
            ("Генератор", "Итератор, созданный функцией или выражением-генератором; выдаёт значения по запросу.", "Разборщик журнала может передавать преобразованные значения без полного списка результата.", "def readings_from(log):"),
            ("yield", "Выдаёт значение из генератора и приостанавливает функцию до её продолжения.", "Разборщик возвращает показание и сохраняет состояние цикла.", "yield round(float(line), 1)"),
            ("StopIteration", "Сигнал о том, что у итератора больше нет следующего элемента.", "Объясняет ошибку `next` без запасного значения; цикл `for` обрабатывает её сам.", "next(stream)"),
        ],
        "ids": ["python-iterable", "python-iterator", "python-generator", "python-yield", "python-stop-iteration"],
    },
}

TITLE_LABELS = {
    "en": ("Scenario", "Mental model", "Stage 1 · Materialize the result", "Stage 2 · Stream values", "Edge case and common mistake", "Your turn", "Practical rules"),
    "az": ("Səhnə", "Düşüncə modeli", "Mərhələ 1 · Nəticəni siyahıda saxla", "Mərhələ 2 · Dəyərləri axınla emal et", "Kənar hal və yayğın səhv", "Sən yoxla", "Praktik qaydalar"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1 · Sonucu listede tut", "Aşama 2 · Değerleri akışla işle", "Sınır durumu ve yaygın hata", "Şimdi sen dene", "Uygulanabilir kurallar"),
    "ru": ("Сценарий", "Модель", "Этап 1 · Сохрани результат в списке", "Этап 2 · Обрабатывай поток", "Крайний случай и частая ошибка", "Попробуй сам", "Практические правила"),
}


def main():
    for locale in LOCALES:
        content = CONTENT[locale]
        scene, model, stage1, stage2, warning, activity, rules_heading = TITLE_LABELS[locale]
        example_label = {"az": "Nümunə", "tr": "Örnek", "en": "Example", "ru": "Пример"}[locale]
        topic_path = ROOT / "courses" / "python" / locale / "topics" / "24_24_iterators.json"
        lesson = json.loads(topic_path.read_text(encoding="utf-8"))
        lesson.update({
            "title": content["title"],
            "sources": SOURCES,
            "firstUseTerms": content["ids"],
            "requires_visual": True,
            "visual_description": content["diagram"],
            "estimatedMinutes": 14,
            "spans": [
                {"type": "detail", "title": scene, "text": content["scene"]},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": "vitrine_python_iterators", "caption": content["diagram"], "alt": content["diagram"]},
                {"type": "text", "text": stage1 + "\n", "bold": True},
                {"type": "text", "text": content["stage1"] + "\n\n"},
                {"type": "code", "language": "python", "code": content["code1"], "showCopyButton": True},
                {"type": "code", "language": "text", "code": content["out1"], "showCopyButton": False},
                {"type": "text", "text": stage2 + "\n", "bold": True},
                {"type": "text", "text": content["stage2"] + "\n\n"},
                {"type": "code", "language": "python", "code": content["code2"], "showCopyButton": True},
                {"type": "code", "language": "text", "code": content["out2"], "showCopyButton": False},
                {"type": "warning", "title": warning, "text": content["edge"]},
                {"type": "tip", "title": activity, "text": content["activity"]},
                {"type": "text", "text": rules_heading + "\n", "bold": True},
                {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n\n"},
                {"type": "text", "text": content["terms_heading"] + "\n", "bold": True},
                {"type": "text", "text": "\n".join(f"`{term}` — {short} {detail} {example_label}: `{example}`." for term, short, detail, example in content["terms"]) + "\n"},
            ],
        })
        topic_path.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        index_path = ROOT / "courses" / "python" / locale / "index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))
        def update(nodes):
            for node in nodes:
                if node.get("file") == f"courses/python/{locale}/topics/24_24_iterators.json":
                    node["title"] = content["title"]
                update(node.get("topics", []))
                update(node.get("categories", []))
        update(index.get("categories", []))
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        dictionary_path = ROOT / "courses" / "python" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
        section = next((item for item in dictionary["sections"] if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in content["terms"]:
            entry = next((item for item in entries if item.get("term", "").casefold() == term.casefold()), None)
            if entry is None:
                entry = {"term": term, "kind": "technical term"}
                section.setdefault("entries", []).append(entry)
                entries.append(entry)
            entry.update({"short": short, "detail": detail, "example": example})
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Rewrote Python iterator lesson in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
