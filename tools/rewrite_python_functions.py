import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://docs.python.org/3/tutorial/controlflow.html#defining-functions",
    "https://docs.python.org/3/reference/compound_stmts.html#function-definitions",
]

CONTENT = {
    "en": {
        "title": "Functions, parameters, and return values",
        "scene": "A sensor report totals readings from several devices. Copying the summation loop into each report makes fixes easy to miss; a function gives the operation one reusable definition.",
        "model": "A parameter is a local name in the function definition; an argument is the value supplied by a caller. `return` sends a result back to that caller, while `print` only displays it. The caller can store, combine, or test a returned value.",
        "stage1": "First extract the repeated work into a function. `total` receives a list and returns the accumulated value; it does not print, so another part of the program can reuse the result.",
        "code1": "def total(values):\n    result = 0\n    for value in values:\n        result += value\n    return result\n\nprint(total([18, 20, 22]))",
        "out1": "60",
        "stage2": "A report may receive no readings. Check that edge case before dividing; return `None` to signal that no average exists, and let the caller decide how to display it.",
        "code2": "def average(values):\n    if not values:\n        return None\n    return sum(values) / len(values)\n\nprint(average([18, 20, 22]))\nprint(average([]))",
        "out2": "20.0\nNone",
        "edge": "An empty list makes `len(values)` zero, so dividing without the guard raises `ZeroDivisionError`. Also, reaching the end of a function without `return` produces `None`; printing inside a helper is not a substitute for returning its result.",
        "activity": "Predict the second line before running the code. Change the empty-input result from `None` to `0.0`: what assumption does that make about a missing measurement?",
        "rules": ["Give a function one clear job.", "Use parameters for input and `return` for output.", "Treat each call as having its own local parameter names.", "Guard empty input before dividing.", "Keep display (`print`) separate from calculation when the result is reusable."],
        "diagram": "caller argument → local parameter → calculation → returned value → caller decides what to do",
        "terms_heading": "Terms first introduced here",
        "terms": [
            ("Parameter", "A local name in a function definition that receives a caller's value.", "`values` is the input name available inside `total`.", "def total(values):"),
            ("Argument", "A value supplied when calling a function.", "`[18, 20, 22]` is passed as the argument for `values`.", "total([18, 20, 22])"),
            ("Return value", "The result a function sends back with `return`.", "The caller can store or combine the total instead of only displaying it.", "return result"),
        ],
        "ids": ["python-function-parameter", "python-function-argument", "python-return-value"],
    },
    "az": {
        "title": "Funksiyalar, parametrlər və qaytarılan nəticə",
        "scene": "Sensor hesabatı bir neçə cihazın göstəricilərini cəmləyir. Toplama dövrünü hər hesabatda təkrar yazmaq düzəlişin unudulmasına səbəb ola bilər; funksiya əməliyyatı təkrar istifadə edilən bir yerə toplayır.",
        "model": "Parametr funksiya tərifindəki yerli addır; arqument isə çağırış zamanı verilən dəyərdir. `return` nəticəni çağırana qaytarır, `print` isə yalnız ekranda göstərir. Qaytarılan dəyəri saxlamaq, birləşdirmək və ya yoxlamaq olar.",
        "stage1": "Əvvəl təkrarlanan işi funksiyaya çıxar. `total` siyahını qəbul edib toplanmış dəyəri qaytarır; çap etmir, buna görə proqramın başqa hissəsi nəticədən istifadə edə bilər.",
        "code1": "def total(values):\n    result = 0\n    for value in values:\n        result += value\n    return result\n\nprint(total([18, 20, 22]))",
        "out1": "60",
        "stage2": "Hesabata heç bir ölçmə gəlməyə bilər. Bölmədən əvvəl bu halı yoxla; orta göstərici yoxdursa `None` qaytar və onu necə göstərəcəyinə çağıran tərəfdə qərar ver.",
        "code2": "def average(values):\n    if not values:\n        return None\n    return sum(values) / len(values)\n\nprint(average([18, 20, 22]))\nprint(average([]))",
        "out2": "20.0\nNone",
        "edge": "Boş siyahıda `len(values)` sıfırdır və yoxlama olmadan bölmə `ZeroDivisionError` yaradır. Funksiya `return` olmadan bitərsə `None` qaytarır; köməkçi funksiyada çap etmək nəticəni qaytarmaqla eyni deyil.",
        "activity": "İşə salmazdan əvvəl ikinci sətri təxmin et. Boş giriş üçün nəticəni `None` əvəzinə `0.0` et: olmayan ölçmənin sıfır olduğunu fərz etmiş olursanmı?",
        "rules": ["Funksiyaya aydın bir iş ver.", "Giriş üçün parametr, nəticə üçün `return` işlət.", "Hər çağırışın öz yerli parametr adları olur.", "Bölmədən əvvəl boş girişi yoxla.", "Nəticə təkrar istifadə ediləcəksə `print`-i hesablamadan ayır."],
        "diagram": "çağıranın arqumenti → yerli parametr → hesablama → qaytarılan dəyər → çağıran qərar verir",
        "terms_heading": "İlk dəfə keçən anlayışlar",
        "terms": [
            ("Parametr", "Funksiya tərifində çağıranın dəyərini qəbul edən yerli addır.", "`values` `total` daxilində istifadə edilən giriş adıdır.", "def total(values):"),
            ("Arqument", "Funksiya çağırışında ötürülən dəyərdir.", "`[18, 20, 22]` `values` parametri üçün arqumentdir.", "total([18, 20, 22])"),
            ("Qaytarılan nəticə", "`return` vasitəsilə funksiyadan çağırana göndərilən dəyərdir.", "Çağıran cəmi yalnız çap etmək əvəzinə saxlaya və ya birləşdirə bilər.", "return result"),
        ],
        "ids": ["python-function-parameter", "python-function-argument", "python-return-value"],
    },
    "tr": {
        "title": "Fonksiyonlar, parametreler ve dönüş değerleri",
        "scene": "Sensör raporu birkaç cihazın ölçümlerini topluyor. Toplama döngüsünü her raporda yinelemek düzeltmelerin atlanmasına yol açabilir; fonksiyon işlemi yeniden kullanılabilir tek bir yerde tanımlar.",
        "model": "Parametre, fonksiyon tanımındaki yerel addır; argüman ise çağrı sırasında verilen değerdir. `return` sonucu çağırana iletir, `print` yalnızca ekranda gösterir. Çağıran dönen değeri saklayabilir, birleştirebilir veya koşulda kullanabilir.",
        "stage1": "Önce yinelenen işi bir fonksiyona çıkar. `total` bir liste alır ve birikmiş değeri döndürür; yazdırmaz, böylece programın başka bir bölümü sonucu kullanabilir.",
        "code1": "def total(values):\n    result = 0\n    for value in values:\n        result += value\n    return result\n\nprint(total([18, 20, 22]))",
        "out1": "60",
        "stage2": "Rapora hiç ölçüm gelmeyebilir. Bölmeden önce bu durumu denetle; ortalama yoksa `None` döndür ve nasıl gösterileceğine çağıran tarafta karar ver.",
        "code2": "def average(values):\n    if not values:\n        return None\n    return sum(values) / len(values)\n\nprint(average([18, 20, 22]))\nprint(average([]))",
        "out2": "20.0\nNone",
        "edge": "Boş listede `len(values)` sıfırdır; koruma olmadan bölme `ZeroDivisionError` üretir. Fonksiyon `return` olmadan biterse `None` döner. Yardımcı fonksiyon içinde yazdırmak, sonucu çağırana döndürmenin yerini tutmaz.",
        "activity": "Çalıştırmadan önce ikinci satırı tahmin et. Boş girdi sonucunu `None` yerine `0.0` yap: eksik ölçümün sıfır olduğu varsayımını mı eklemiş olursun?",
        "rules": ["Fonksiyona tek ve açık bir görev ver.", "Girdi için parametre, çıktı için `return` kullan.", "Her çağrının kendi yerel parametre adları vardır.", "Bölmeden önce boş girdiyi denetle.", "Sonuç tekrar kullanılacaksa `print` ile hesabı birbirinden ayır."],
        "diagram": "çağıran argümanı → yerel parametre → hesaplama → dönen değer → çağıran ne yapacağına karar verir",
        "terms_heading": "İlk kez geçen kavramlar",
        "terms": [
            ("Parametre", "Fonksiyon tanımında çağıranın değerini alan yerel addır.", "`values`, `total` içindeki girdi adıdır.", "def total(values):"),
            ("Argüman", "Fonksiyon çağrılırken verilen değerdir.", "`[18, 20, 22]`, `values` parametresine aktarılan argümandır.", "total([18, 20, 22])"),
            ("Dönüş değeri", "`return` ile fonksiyondan çağırana gönderilen sonuçtur.", "Çağıran toplamı yalnızca yazdırmak yerine saklayabilir veya birleştirebilir.", "return result"),
        ],
        "ids": ["python-function-parameter", "python-function-argument", "python-return-value"],
    },
    "ru": {
        "title": "Функции, параметры и возвращаемые значения",
        "scene": "Отчёт датчиков суммирует показания нескольких устройств. Копирование цикла суммирования в каждый отчёт затрудняет исправления; функция задаёт одну повторно используемую операцию.",
        "model": "Параметр — локальное имя в определении функции, аргумент — значение, переданное при вызове. `return` отправляет результат вызывающему коду, а `print` только отображает его. Возвращённое значение можно сохранить, объединить с другим или проверить.",
        "stage1": "Сначала вынеси повторяющуюся работу в функцию. `total` получает список и возвращает сумму; она не печатает её, поэтому другая часть программы может использовать результат.",
        "code1": "def total(values):\n    result = 0\n    for value in values:\n        result += value\n    return result\n\nprint(total([18, 20, 22]))",
        "out1": "60",
        "stage2": "В отчёте может не оказаться ни одного показания. Проверь этот случай до деления; если среднего нет, верни `None`, а способ отображения оставь вызывающему коду.",
        "code2": "def average(values):\n    if not values:\n        return None\n    return sum(values) / len(values)\n\nprint(average([18, 20, 22]))\nprint(average([]))",
        "out2": "20.0\nNone",
        "edge": "Для пустого списка `len(values)` равно нулю, поэтому деление без проверки вызывает `ZeroDivisionError`. Если функция завершается без `return`, она возвращает `None`; печать внутри вспомогательной функции не заменяет возврат результата.",
        "activity": "Предскажи вторую строку до запуска. Замени результат для пустого ввода с `None` на `0.0`: какое предположение о пропущенном измерении ты тем самым делаешь?",
        "rules": ["Давай функции одну понятную задачу.", "Используй параметры для ввода, `return` — для результата.", "У каждого вызова свои локальные имена параметров.", "Проверяй пустой ввод до деления.", "Если результат нужен дальше, отделяй `print` от вычисления."],
        "diagram": "аргумент вызова → локальный параметр → вычисление → возвращаемое значение → решение вызывающего кода",
        "terms_heading": "Новые термины",
        "terms": [
            ("Параметр", "Локальное имя в определении функции, которое получает значение от вызывающего кода.", "`values` — имя входных данных внутри `total`.", "def total(values):"),
            ("Аргумент", "Значение, переданное при вызове функции.", "`[18, 20, 22]` передаётся как аргумент параметра `values`.", "total([18, 20, 22])"),
            ("Возвращаемое значение", "Результат, который функция отправляет вызывающему коду через `return`.", "Вызывающий код может сохранить сумму, а не только вывести её.", "return result"),
        ],
        "ids": ["python-function-parameter", "python-function-argument", "python-return-value"],
    },
}

TITLE_LABELS = {
    "en": ("Scenario", "Mental model", "Stage 1 · Extract the repeated operation", "Stage 2 · Handle empty input", "Edge case and common mistake", "Your turn", "Practical rules"),
    "az": ("Səhnə", "Düşüncə modeli", "Mərhələ 1 · Təkrarlanan işi funksiyaya çıxar", "Mərhələ 2 · Boş girişi idarə et", "Kənar hal və yayğın səhv", "Sən yoxla", "Praktik qaydalar"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1 · Tekrarlanan işi fonksiyona çıkar", "Aşama 2 · Boş girdiyi ele al", "Sınır durumu ve yaygın hata", "Şimdi sen dene", "Uygulanabilir kurallar"),
    "ru": ("Сценарий", "Модель", "Этап 1 · Вынеси повторяющуюся операцию", "Этап 2 · Обработай пустой ввод", "Крайний случай и частая ошибка", "Попробуй сам", "Практические правила"),
}


def main():
    for locale in LOCALES:
        content = CONTENT[locale]
        scene, model, stage1, stage2, warning, activity, rules_heading = TITLE_LABELS[locale]
        example_label = {"az": "Nümunə", "tr": "Örnek", "en": "Example", "ru": "Пример"}[locale]
        topic_path = ROOT / "courses" / "python" / locale / "topics" / "14_14_functions.json"
        lesson = json.loads(topic_path.read_text(encoding="utf-8"))
        lesson.update({
            "title": content["title"],
            "sources": SOURCES,
            "firstUseTerms": content["ids"],
            "requires_visual": True,
            "visual_description": content["diagram"],
            "estimatedMinutes": 12,
            "spans": [
                {"type": "detail", "title": scene, "text": content["scene"]},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": "vitrine_python_functions", "caption": content["diagram"], "alt": content["diagram"]},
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
                if node.get("file") == f"courses/python/{locale}/topics/14_14_functions.json":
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
    print("Rewrote Python functions lesson in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
