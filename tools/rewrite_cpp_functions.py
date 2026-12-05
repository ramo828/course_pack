import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://en.cppreference.com/w/cpp/language/functions",
    "https://en.cppreference.com/w/cpp/language/overload_resolution",
    "https://eel.is/c++draft/dcl.fct.default",
    "https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rf-in",
]

CONTENT = {
    "en": {
        "title": "Functions, overloads, and reference parameters",
        "scene": "A sensor report calculates areas and records a new peak reading. Repeating formulas invites inconsistent fixes; a function gives each operation one contract and makes any caller-visible change explicit.",
        "model": "A function call passes arguments to parameters and receives a return value. Overload resolution chooses among same-named functions using the argument types and conversions; a default argument only supplies an omitted parameter. A reference parameter aliases the caller's object: `const T&` permits reading without copying, while `T&` can mutate it.",
        "stage1": "Start with two related area operations. `area(3)` is an exact match for the integer overload; `area(3.0)` selects the floating-point overload. Its default height is used only when the second argument is omitted.",
        "code1": "#include <iostream>\n\nint area(int side) { return side * side; }\ndouble area(double width, double height = 1.0) {\n    return width * height;\n}\n\nint main() {\n    std::cout << area(3) << ' ' << area(3.0) << ' '\n              << area(3.0, 2.0) << '\\n';\n}",
        "out1": "9 3 6",
        "stage2": "Now make the read-only input and the changed output visible in the function signature. The reading binds to `const int&`; `peak` binds to `int&`, so the function updates the caller's existing variable rather than a copy.",
        "code2": "#include <iostream>\n\nvoid record_peak(const int& reading, int& peak) {\n    if (reading > peak) {\n        peak = reading;\n    }\n}\n\nint main() {\n    int peak = 18;\n    const int reading = 21;\n    record_peak(reading, peak);\n    std::cout << peak << '\\n';\n}",
        "out2": "21",
        "edge": "`int&` must bind to a modifiable lvalue, so `record_peak(reading, 0)` is invalid for the second parameter. Do not return a reference to a local variable: that object is destroyed when the function exits. For small scalar inputs, pass-by-value is usually simpler than a reference.",
        "activity": "Predict the three `area` results before compiling. Then change `peak` to a by-value parameter: does the printed caller variable still change? Explain the difference using the function signature.",
        "rules": ["Use distinct overloads only for related operations with clear type-based selection.", "A default argument is not a separate overload.", "Prefer `const T&` for large read-only objects.", "Use `T&` only when changing the caller's object is intentional.", "Never return a reference to a local object."],
        "diagram": "argument types → overload resolution → selected function\ncaller object ── reference parameter ──→ visible mutation",
        "terms_heading": "Terms first introduced here",
        "terms": [
            ("Function overload", "Same-named functions with different parameter lists.", "The argument type selects the area operation.", "int area(int); double area(double, double = 1.0);"),
            ("Overload resolution", "The compiler ranks viable overloads and selects the best match for a call.", "`area(3)` prefers the exact integer match over a conversion.", "area(3)"),
            ("Default argument", "A value used when a caller omits a corresponding argument.", "The height defaults to 1.0 only for the two-parameter overload.", "area(3.0)"),
            ("Reference parameter", "A parameter bound to an existing caller object rather than a separate copy.", "`peak` changes in the caller because it is passed as `int&`.", "void update(int& value)"),
            ("Const reference parameter", "A reference that avoids copying while preventing mutation through that parameter.", "The sensor reading is read-only inside `record_peak`.", "const int& reading"),
        ],
        "ids": ["cpp-function-overload", "cpp-overload-resolution", "cpp-default-argument", "cpp-reference-parameter", "cpp-const-reference-parameter"],
    },
    "az": {
        "title": "Funksiyalar, yüklənmə və istinad parametrləri",
        "scene": "Sensor hesabatı sahəni hesablayır və yeni maksimum göstəricini qeydə alır. Düsturları təkrar yazmaq düzəlişlərin fərqli olmasına səbəb ola bilər; funksiya əməliyyatın müqaviləsini müəyyən edir və çağırana təsiri aydın göstərir.",
        "model": "Funksiya çağırışında arqumentlər parametrlərə ötürülür və nəticə qaytarılır. Eyni adlı funksiyalar arasından kompilyator arqument tipləri və çevirmələrə görə uyğun olanı seçir; susulan arqument üçün standart dəyər istifadə olunur. İstinad parametri çağıranın obyektinə bağlanır: `const T&` kopyalamadan oxumağa, `T&` isə dəyişməyə imkan verir.",
        "stage1": "Əvvəl əlaqəli iki sahə əməliyyatını yaz. `area(3)` tam ədəd funksiyasına dəqiq uyğun gəlir, `area(3.0)` isə həqiqi ədəd variantını seçir. İkinci arqument verilmədikdə hündürlük üçün standart dəyər işlənir.",
        "code1": "#include <iostream>\n\nint area(int side) { return side * side; }\ndouble area(double width, double height = 1.0) {\n    return width * height;\n}\n\nint main() {\n    std::cout << area(3) << ' ' << area(3.0) << ' '\n              << area(3.0, 2.0) << '\\n';\n}",
        "out1": "9 3 6",
        "stage2": "İndi yalnız oxunan girişlə dəyişdirilən nəticəni funksiya imzasında ayır. `reading` `const int&` ilə oxunur; `peak` isə `int&` vasitəsilə çağıranın dəyişəninə bağlanır və kopya əvəzinə həmin dəyəri yeniləyir.",
        "code2": "#include <iostream>\n\nvoid record_peak(const int& reading, int& peak) {\n    if (reading > peak) {\n        peak = reading;\n    }\n}\n\nint main() {\n    int peak = 18;\n    const int reading = 21;\n    record_peak(reading, peak);\n    std::cout << peak << '\\n';\n}",
        "out2": "21",
        "edge": "`int&` dəyişdirilə bilən lvalue-a bağlanmalıdır; buna görə `record_peak(reading, 0)` ikinci parametr üçün yanlışdır. Funksiyadan yerli dəyişənə istinad qaytarma: funksiya bitəndə həmin obyekt silinir. Kiçik skalyar girişlərdə dəyər üzrə ötürmə adətən daha sadədir.",
        "activity": "Kompilyasiyadan əvvəl `area` çağırışlarının üç nəticəsini təxmin et. Sonra `peak` parametrini dəyər üzrə ötür: ekranda çağıranın dəyişəni yenə dəyişəcəkmi? Cavabı imzaya əsasən izah et.",
        "rules": ["Yüklənmiş funksiyalar əlaqəli əməliyyatlar üçün aydın seçim yaratmalıdır.", "Standart arqument ayrıca overload deyil.", "Böyük, yalnız oxunan obyekt üçün `const T&` seç.", "`T&` yalnız çağıranın obyektini dəyişmək istəyəndə işlət.", "Yerli obyektə istinad qaytarma."],
        "diagram": "arqument tipləri → overload seçimi → uyğun funksiya\nçağıranın obyekti ── istinad parametri ──→ görünən dəyişiklik",
        "terms_heading": "İlk dəfə keçən anlayışlar",
        "terms": [
            ("Funksiya yüklənməsi", "Fərqli parametr siyahıları olan eyni adlı funksiyalardır.", "Arqument tipi sahə hesablamasının uyğun variantını seçir.", "int area(int); double area(double, double = 1.0);"),
            ("Yüklənmənin həlli", "Kompilyator uyğun funksiyaları müqayisə edib ən yaxşı çağırış variantını seçir.", "`area(3)` çevirmə tələb etməyən tam ədəd variantını seçir.", "area(3)"),
            ("Standart arqument", "Çağıran uyğun arqumenti ötürmədikdə istifadə edilən dəyərdir.", "İkinci parametr buraxıldıqda hündürlük 1.0 olur.", "area(3.0)"),
            ("İstinad parametri", "Ayrı kopya əvəzinə çağıranın mövcud obyektinə bağlanan parametrdir.", "`peak` `int&` ilə ötürüldüyünə görə çağıran kodda dəyişir.", "void update(int& value)"),
            ("Const istinad parametri", "Kopyalamadan oxumağa imkan verən, parametr vasitəsilə dəyişikliyi qadağan edən istinaddır.", "`record_peak` daxilində sensor göstəricisi yalnız oxunur.", "const int& reading"),
        ],
        "ids": ["cpp-function-overload", "cpp-overload-resolution", "cpp-default-argument", "cpp-reference-parameter", "cpp-const-reference-parameter"],
    },
    "tr": {
        "title": "Fonksiyonlar, aşırı yükleme ve başvuru parametreleri",
        "scene": "Sensör raporu alan hesaplayıp yeni en yüksek ölçümü kaydediyor. Formülleri tekrarlamak düzeltmelerin farklılaşmasına yol açabilir; fonksiyon her işlem için bir sözleşme kurar ve çağırandaki etkisini görünür kılar.",
        "model": "Fonksiyon çağrısında argümanlar parametrelere aktarılır ve sonuç döner. Derleyici, aynı adlı işlevler arasından argüman türleri ve dönüşümlere göre en uygun olanı seçer; atlanan argüman için varsayılan değer kullanılır. Başvuru parametresi çağıranın nesnesine bağlanır: `const T&` kopyalamadan okumayı, `T&` ise değiştirmeyi sağlar.",
        "stage1": "Önce birbiriyle ilişkili iki alan işlemi tanımla. `area(3)` tamsayı aşırı yüklemesiyle tam eşleşir; `area(3.0)` kayan noktalı sürümü seçer. İkinci argüman verilmediğinde yükseklik için varsayılan değer kullanılır.",
        "code1": "#include <iostream>\n\nint area(int side) { return side * side; }\ndouble area(double width, double height = 1.0) {\n    return width * height;\n}\n\nint main() {\n    std::cout << area(3) << ' ' << area(3.0) << ' '\n              << area(3.0, 2.0) << '\\n';\n}",
        "out1": "9 3 6",
        "stage2": "Şimdi salt okunur girdiyi ve değiştirilen çıktıyı imzada ayır. `reading`, `const int&` ile okunur; `peak`, `int&` ile çağıranın değişkenine bağlanır ve kopya yerine o nesneyi günceller.",
        "code2": "#include <iostream>\n\nvoid record_peak(const int& reading, int& peak) {\n    if (reading > peak) {\n        peak = reading;\n    }\n}\n\nint main() {\n    int peak = 18;\n    const int reading = 21;\n    record_peak(reading, peak);\n    std::cout << peak << '\\n';\n}",
        "out2": "21",
        "edge": "`int&` değiştirilebilir bir lvalue'a bağlanmalıdır; bu nedenle `record_peak(reading, 0)` ikinci parametre için geçersizdir. Fonksiyondan yerel bir nesneye başvuru döndürme: işlev bitince nesne yok olur. Küçük skaler girdilerde değere göre aktarmak genellikle daha basittir.",
        "activity": "Derlemeden önce üç `area` sonucunu tahmin et. Sonra `peak` parametresini değerle aktar: çağıranın yazdırdığı değişken yine değişir mi? Cevabını fonksiyon imzasıyla açıkla.",
        "rules": ["Aşırı yükleri, türlerin açık seçim sağladığı ilişkili işlemlerde kullan.", "Varsayılan argüman ayrı bir aşırı yük değildir.", "Büyük ve salt okunur nesneler için `const T&` kullan.", "`T&` yalnızca çağıranın nesnesini değiştirmek istediğinde seç.", "Yerel bir nesneye başvuru döndürme."],
        "diagram": "argüman türleri → aşırı yük çözümlemesi → seçilen fonksiyon\nçağıran nesnesi ── başvuru parametresi ──→ görünür değişiklik",
        "terms_heading": "İlk kez geçen kavramlar",
        "terms": [
            ("Fonksiyon aşırı yüklemesi", "Parametre listeleri farklı olan aynı adlı fonksiyonlardır.", "Argüman türü alan hesabının uygun biçimini seçer.", "int area(int); double area(double, double = 1.0);"),
            ("Aşırı yük çözümlemesi", "Derleyicinin uygun aşırı yükleri sıralayıp çağrı için en iyi eşleşmeyi seçmesidir.", "`area(3)`, dönüşüm gerektirmeyen tamsayı eşleşmesini seçer.", "area(3)"),
            ("Varsayılan argüman", "Çağıran karşılık gelen argümanı vermediğinde kullanılan değerdir.", "İkinci parametre atlandığında yükseklik 1.0 olur.", "area(3.0)"),
            ("Başvuru parametresi", "Ayrı bir kopya yerine çağıranın mevcut nesnesine bağlanan parametredir.", "`peak`, `int&` ile aktarıldığı için çağıran tarafta değişir.", "void update(int& value)"),
            ("Sabit başvuru parametresi", "Kopyalamadan okumayı sağlayan ve bu parametre üzerinden değişikliği önleyen başvurudur.", "Sensör ölçümü `record_peak` içinde yalnızca okunur.", "const int& reading"),
        ],
        "ids": ["cpp-function-overload", "cpp-overload-resolution", "cpp-default-argument", "cpp-reference-parameter", "cpp-const-reference-parameter"],
    },
    "ru": {
        "title": "Функции, перегрузка и параметры-ссылки",
        "scene": "Отчёт датчика вычисляет площадь и записывает новое максимальное показание. Повторение формул приводит к разным исправлениям; функция задаёт контракт операции и явно показывает влияние на вызывающий код.",
        "model": "При вызове аргументы передаются параметрам, а функция возвращает результат. Компилятор выбирает одноимённую функцию по типам аргументов и необходимым преобразованиям; значение по умолчанию подставляется для пропущенного аргумента. Параметр-ссылка связан с объектом вызывающего кода: `const T&` позволяет читать без копирования, а `T&` — изменять объект.",
        "stage1": "Определи две связанные операции вычисления площади. `area(3)` точно соответствует целочисленной перегрузке, а `area(3.0)` выбирает вариант с плавающей точкой. Если второй аргумент пропущен, используется высота по умолчанию.",
        "code1": "#include <iostream>\n\nint area(int side) { return side * side; }\ndouble area(double width, double height = 1.0) {\n    return width * height;\n}\n\nint main() {\n    std::cout << area(3) << ' ' << area(3.0) << ' '\n              << area(3.0, 2.0) << '\\n';\n}",
        "out1": "9 3 6",
        "stage2": "Теперь раздели во сигнатуре вход только для чтения и изменяемый результат. `reading` передаётся как `const int&`; `peak` — как `int&`, поэтому функция изменяет переменную вызывающего кода, а не копию.",
        "code2": "#include <iostream>\n\nvoid record_peak(const int& reading, int& peak) {\n    if (reading > peak) {\n        peak = reading;\n    }\n}\n\nint main() {\n    int peak = 18;\n    const int reading = 21;\n    record_peak(reading, peak);\n    std::cout << peak << '\\n';\n}",
        "out2": "21",
        "edge": "`int&` должна быть связана с изменяемым lvalue, поэтому `record_peak(reading, 0)` недопустим для второго параметра. Не возвращай ссылку на локальный объект: после выхода из функции он уничтожен. Для небольших скалярных аргументов передача по значению обычно проще.",
        "activity": "Предскажи три результата `area` до компиляции. Затем замени параметр `peak` на передачу по значению: изменится ли переменная вызывающего кода? Объясни ответ по сигнатуре.",
        "rules": ["Используй перегрузку для связанных операций с ясным выбором по типу.", "Аргумент по умолчанию не создаёт отдельную перегрузку.", "Для крупных объектов только для чтения предпочитай `const T&`.", "Используй `T&`, только если изменение объекта вызывающего кода намеренно.", "Не возвращай ссылку на локальный объект."],
        "diagram": "типы аргументов → разрешение перегрузки → выбранная функция\nобъект вызывающего кода ── параметр-ссылка ──→ видимое изменение",
        "terms_heading": "Новые термины",
        "terms": [
            ("Перегрузка функций", "Функции с одним именем и разными списками параметров.", "Тип аргумента выбирает подходящий вариант вычисления площади.", "int area(int); double area(double, double = 1.0);"),
            ("Разрешение перегрузки", "Компилятор сравнивает подходящие варианты и выбирает лучший для вызова.", "`area(3)` выбирает точное целочисленное совпадение.", "area(3)"),
            ("Аргумент по умолчанию", "Значение, используемое, если вызывающий код не передал соответствующий аргумент.", "Высота равна 1.0, если второй аргумент пропущен.", "area(3.0)"),
            ("Параметр-ссылка", "Параметр, связанный с существующим объектом вызывающего кода, а не с отдельной копией.", "`peak` меняется в вызывающем коде, потому что передан как `int&`.", "void update(int& value)"),
            ("Параметр const-ссылка", "Ссылка, позволяющая читать объект без копирования и запрещающая менять его через этот параметр.", "Показание датчика внутри `record_peak` доступно только для чтения.", "const int& reading"),
        ],
        "ids": ["cpp-function-overload", "cpp-overload-resolution", "cpp-default-argument", "cpp-reference-parameter", "cpp-const-reference-parameter"],
    },
}

TITLE_LABELS = {
    "en": ("Scenario", "Mental model", "Stage 1 · Let types select the operation", "Stage 2 · Make mutation explicit", "Edge case and common mistake", "Your turn", "Practical rules"),
    "az": ("Səhnə", "Düşüncə modeli", "Mərhələ 1 · Əməliyyatı tipə görə seç", "Mərhələ 2 · Dəyişikliyi açıq göstər", "Kənar hal və yayğın səhv", "Sən yoxla", "Praktik qaydalar"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1 · İşlemi türe göre seç", "Aşama 2 · Değişikliği açıkça belirt", "Sınır durumu ve yaygın hata", "Şimdi sen dene", "Uygulanabilir kurallar"),
    "ru": ("Сценарий", "Модель", "Этап 1 · Выбор операции по типу", "Этап 2 · Явно укажи изменение", "Крайний случай и частая ошибка", "Попробуй сам", "Практические правила"),
}


def main():
    for locale in LOCALES:
        content = CONTENT[locale]
        scene, model, stage1, stage2, warning, activity, rules_heading = TITLE_LABELS[locale]
        example_label = {"az": "Nümunə", "tr": "Örnek", "en": "Example", "ru": "Пример"}[locale]
        topic_path = ROOT / "courses" / "cpp" / locale / "topics" / "functions_basics.json"
        lesson = json.loads(topic_path.read_text(encoding="utf-8"))
        lesson.update({
            "title": content["title"],
            "sources": SOURCES,
            "firstUseTerms": content["ids"],
            "requires_visual": True,
            "visual_description": content["diagram"],
            "estimatedMinutes": 16,
            "spans": [
                {"type": "detail", "title": scene, "text": content["scene"]},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": "vitrine_cpp_functions", "caption": content["diagram"], "alt": content["diagram"]},
                {"type": "text", "text": stage1 + "\n", "bold": True},
                {"type": "text", "text": content["stage1"] + "\n\n"},
                {"type": "code", "language": "cpp", "code": content["code1"], "showCopyButton": True},
                {"type": "code", "language": "text", "code": content["out1"], "showCopyButton": False},
                {"type": "text", "text": stage2 + "\n", "bold": True},
                {"type": "text", "text": content["stage2"] + "\n\n"},
                {"type": "code", "language": "cpp", "code": content["code2"], "showCopyButton": True},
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

        index_path = ROOT / "courses" / "cpp" / locale / "index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))
        def update(nodes):
            for node in nodes:
                if node.get("file") == f"courses/cpp/{locale}/topics/functions_basics.json":
                    node["title"] = content["title"]
                update(node.get("topics", []))
                update(node.get("categories", []))
        update(index.get("categories", []))
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        dictionary_path = ROOT / "courses" / "cpp" / locale / "dictionary.json"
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
    print("Rewrote C++ functions lesson in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
