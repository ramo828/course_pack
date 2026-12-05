import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")


def sync_index_title(locale, stem, title):
    path = ROOT / "courses" / "embedded" / locale / "index.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    relative = f"courses/embedded/{locale}/topics/{stem}.json"

    def update(nodes):
        for node in nodes:
            if node.get("file") == relative:
                node["title"] = title
            update(node.get("categories", []))
            update(node.get("topics", []))

    update(data.get("categories", []))
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

CONTENT = {
    "az": {
        "title": "C++ mətn yaddaşı: String və məhdud char[] buferi",
        "scene": "Cihaz ölçməni Serial ilə göndərmək üçün mətnə çevirir. UNO kimi RAM-i məhdud lövhədə təkrar dinamik `String` birləşdirmələri heap-i parçalaya bilər; sabit bufer isə sürətlidir, amma tutum və sonlandırıcı üçün yer ayırmaq proqramçının məsuliyyətidir.",
        "model": "`char[]` mətn simvollarını öz yaddaşında saxlayır, `char*` isə yalnız ünvan saxlayır və özü yaddaş ayırmır. C sətri sonunda `\\0` terminatoru daşıyır; buna görə N simvol üçün ən azı N+1 bayt lazımdır. `snprintf` bufer tutumunu qəbul edir və kəsilməni yoxlamağa imkan verir.",
        "step1": "Kiçik buferə uzun mətn yazmaq daşmaya səbəb ola bilər. `char*` elan etmək də tutum yaratmır; o, yalnız mövcud yaddaşın ünvanını saxlayır. Bu riskli sətirə yazma, əvvəl lazım olan uzunluğu hesabla.",
        "step2": "Mətn formatlamaq üçün tutumu açıq verilən `snprintf` istifadə et. Qaytarılan uzunluq bufer ölçüsünə çatırsa və ya onu aşırsa nəticə kəsilib; daha böyük bufer seç və ya mesajı hissələrə böl.",
        "edge": "`snprintf` sonlandırıcı üçün də yer saxlayır, lakin bütün məlumatın yazıldığını avtomatik təmin etmir. `String` istifadəsi də öz-özlüyündə səhv deyil: qısa və azsaylı ayırmalar ESP32-də uyğun ola bilər, amma dar heap-də təkrar birləşmələrin xərcini ölç.",
        "activity": "`char label[8]` içində yeddi görünən simvol saxlanıla bilər, yoxsa səkkiz? `\\0` terminatorunun tutumdan bir bayt istifadə etdiyini nəzərə al.",
        "rules": ["Bufer tutumuna terminator üçün bir bayt daxil et.", "`char*`-ı yaddaş ayırma əməliyyatı kimi qəbul etmə.", "Yazı zamanı tutumu qəbul edən `snprintf` istifadə et.", "Qaytarılan uzunluqdan kəsilməni yoxla və hədəf lövhənin RAM/heap-ini nəzərə al."],
        "diagram": "char[8]: 7 mətn simvolu + '\\0'; snprintf(buffer, capacity, ...); qaytarılan uzunluq >= capacity olarsa mətn kəsilib.",
        "code1": "#include <string.h>\\n\\nvoid setup() {\\n  char label[8] = \"sensor\";\\n  const char* suffix = \"_channel\";\\n  // strcat(label, suffix); // BUFER DAŞMASI: icra etmə\\n  Serial.println(suffix);\\n  Serial.println(label);\\n}\\n\\nvoid loop() {}",
        "code2": "#include <stdio.h>\\n\\nvoid setup() {\\n  char label[24];\\n  const unsigned channel = 3;\\n  const int written = snprintf(label, sizeof(label),\\n                               \"sensor_%u\", channel);\\n  if (written < 0 || (size_t)written >= sizeof(label)) {\\n    Serial.println(\"message truncated\");\\n    return;\\n  }\\n  Serial.println(label); // sensor_3\\n}\\n\\nvoid loop() {}",
        "terms": [
            ("C sətri", "Simvol massivində saxlanılan və ilk `\\0` baytında bitən mətn.", "Bufer ölçüsündə görünən simvollarla yanaşı sonlandırıcı da nəzərə alınır.", "char label[8] = \"sensor\";"),
            ("Null terminator", "C sətrinin sonunu bildirən sıfır dəyərli bayt.", "Səkkiz baytlıq buferdə terminatora yer qaldığı üçün ən çox yeddi mətn simvolu saxlanır.", "'\\0'"),
            ("snprintf", "Verilmiş tutum daxilində formatlı mətn yazan funksiya.", "Qayıdan dəyər kəsilməni müəyyən etməyə kömək edir.", "snprintf(buf, sizeof(buf), \"%u\", value)"),
        ],
    },
    "tr": {
        "title": "C++ metin belleği: String ve sınırlı char[] tamponu",
        "scene": "Cihaz, ölçümü Serial ile göndermek için metne dönüştürüyor. UNO gibi RAM’i sınırlı kartlarda sürekli dinamik `String` birleştirmek heap’i parçalayabilir; sabit tampon daha öngörülebilirdir ama kapasite ve sonlandırıcı için yer ayırmak programcının sorumluluğudur.",
        "model": "`char[]` karakterleri kendi belleğinde tutar; `char*` ise yalnızca adres tutar ve kendisi bellek ayırmaz. C dizgesi sonunda `\\0` sonlandırıcısı taşır; N karakter için en az N+1 bayt gerekir. `snprintf` tampon kapasitesini alır ve kesilmeyi denetlemeyi sağlar.",
        "step1": "Küçük tampona uzun metin eklemek taşmaya yol açabilir. `char*` bildirmek kapasite oluşturmaz; yalnızca var olan belleğin adresini tutar. Riskli yazmayı yapma, önce gereken uzunluğu hesapla.",
        "step2": "Biçimli metin için kapasiteyi açıkça alan `snprintf` kullan. Dönen uzunluk tampon boyutuna eşit veya büyükse çıktı kesilmiştir; daha büyük tampon seç ya da mesajı parçalara böl.",
        "edge": "`snprintf` sonlandırıcıya da yer bırakır ama tüm metnin yazıldığını garanti etmez. `String` kullanımı da başlı başına yanlış değildir: az sayıda kısa ayırma ESP32’de uygun olabilir; dar heap’te tekrarlı birleştirmelerin maliyetini ölç.",
        "activity": "`char label[8]` içinde yedi görünür karakter saklanabilir mi, yoksa sekiz mi? `\\0` sonlandırıcısının kapasiteden bir bayt kullandığını hesaba kat.",
        "rules": ["Tampon kapasitesine sonlandırıcı için bir bayt ekle.", "`char*` türünü bellek ayırma işlemi sanma.", "Yazma sırasında kapasite alan `snprintf` kullan.", "Dönen uzunluktan kesilmeyi denetle ve kartın RAM/heap sınırını gözet."],
        "diagram": "char[8]: 7 metin karakteri + '\\0'; snprintf(buffer, capacity, ...); dönen uzunluk >= capacity ise metin kesilmiştir.",
        "code1": "#include <string.h>\\n\\nvoid setup() {\\n  char label[8] = \"sensor\";\\n  const char* suffix = \"_channel\";\\n  // strcat(label, suffix); // TAMPON TAŞMASI: çalıştırma\\n  Serial.println(suffix);\\n  Serial.println(label);\\n}\\n\\nvoid loop() {}",
        "code2": "#include <stdio.h>\\n\\nvoid setup() {\\n  char label[24];\\n  const unsigned channel = 3;\\n  const int written = snprintf(label, sizeof(label),\\n                               \"sensor_%u\", channel);\\n  if (written < 0 || (size_t)written >= sizeof(label)) {\\n    Serial.println(\"message truncated\");\\n    return;\\n  }\\n  Serial.println(label); // sensor_3\\n}\\n\\nvoid loop() {}",
        "terms": [
            ("C dizgesi", "Karakter dizisinde tutulan ve ilk `\\0` baytında sona eren metin.", "Tampon kapasitesi görünür karakterlerin yanı sıra sonlandırıcıyı da kapsar.", "char label[8] = \"sensor\";"),
            ("Null terminator", "C dizgesinin sonunu belirten sıfır değerli bayt.", "Sekiz baytlık tamponda sonlandırıcıya yer kalması için en çok yedi metin karakteri bulunur.", "'\\0'"),
            ("snprintf", "Belirtilen kapasite içinde biçimli metin yazan işlev.", "Dönüş değeri kesilme olup olmadığını saptamaya yardım eder.", "snprintf(buf, sizeof(buf), \"%u\", value)"),
        ],
    },
    "en": {
        "title": "C++ text storage: String and bounded char[] buffers",
        "scene": "A device formats a sensor reading before sending it over Serial. Repeated dynamic `String` concatenation can fragment the heap on RAM-constrained boards such as the UNO; a fixed buffer is predictable, but its capacity and terminator are the programmer's responsibility.",
        "model": "`char[]` stores characters in its own array, while `char*` stores only an address and allocates no storage by itself. A C string ends with a `\\0` terminator, so N characters need at least N+1 bytes. `snprintf` accepts a capacity and lets the caller detect truncation.",
        "step1": "Appending long text to a small buffer can overflow it. Declaring a `char*` does not create capacity; it only stores an address to storage that must already exist. Do not perform the unsafe write—calculate the required size first.",
        "step2": "Use `snprintf` for formatted text because the buffer capacity is explicit. If the returned length is at least the capacity, the output was truncated; choose a larger buffer or split the message.",
        "edge": "`snprintf` reserves space for a terminator but does not guarantee that the entire message fit. `String` is not inherently wrong: a few short allocations may be fine on an ESP32, but measure repeated concatenation costs on a constrained heap.",
        "activity": "Can `char label[8]` hold seven visible characters, or eight? Account for the `\\0` terminator consuming one byte of capacity.",
        "rules": ["Include one byte for the terminator in buffer capacity.", "Do not treat `char*` as a memory-allocation operation.", "Use capacity-aware `snprintf` when formatting into a buffer.", "Check the return value for truncation and respect the target's RAM/heap limits."],
        "diagram": "char[8]: 7 text characters + '\\0'; snprintf(buffer, capacity, ...); if return >= capacity, output was truncated.",
        "code1": "#include <string.h>\\n\\nvoid setup() {\\n  char label[8] = \"sensor\";\\n  const char* suffix = \"_channel\";\\n  // strcat(label, suffix); // BUFFER OVERFLOW: do not run\\n  Serial.println(suffix);\\n  Serial.println(label);\\n}\\n\\nvoid loop() {}",
        "code2": "#include <stdio.h>\\n\\nvoid setup() {\\n  char label[24];\\n  const unsigned channel = 3;\\n  const int written = snprintf(label, sizeof(label),\\n                               \"sensor_%u\", channel);\\n  if (written < 0 || (size_t)written >= sizeof(label)) {\\n    Serial.println(\"message truncated\");\\n    return;\\n  }\\n  Serial.println(label); // sensor_3\\n}\\n\\nvoid loop() {}",
        "terms": [
            ("C string", "Text stored in a character array and terminated by its first `\\0` byte.", "Buffer capacity must include visible characters and the terminator.", "char label[8] = \"sensor\";"),
            ("Null terminator", "A zero-valued byte that marks the end of a C string.", "An eight-byte buffer can hold at most seven text characters plus this byte.", "'\\0'"),
            ("snprintf", "A formatted-output function that writes within a supplied capacity.", "Its return value can be used to detect truncation.", "snprintf(buf, sizeof(buf), \"%u\", value)"),
        ],
    },
    "ru": {
        "title": "Хранение текста в C++: String и ограниченный буфер char[]",
        "scene": "Устройство форматирует измерение датчика перед отправкой через Serial. Многократная динамическая конкатенация `String` может фрагментировать heap на платах с малой RAM, например UNO; фиксированный буфер предсказуем, но его ёмкость и завершающий байт нужно учитывать.",
        "model": "`char[]` хранит символы в собственном массиве, а `char*` хранит только адрес и сам память не выделяет. C-строка заканчивается байтом `\\0`, поэтому для N символов нужно не менее N+1 байт. `snprintf` принимает ёмкость и позволяет проверить усечение.",
        "step1": "Добавление длинного текста в маленький буфер может привести к переполнению. Объявление `char*` не создаёт ёмкость, а лишь хранит адрес уже существующей памяти. Не выполняй опасную запись — сначала вычисли нужный размер.",
        "step2": "Для форматирования используй `snprintf`, явно передавая ёмкость. Если возвращённая длина не меньше размера буфера, вывод усечён; выбери больший буфер или раздели сообщение.",
        "edge": "`snprintf` оставляет место для терминатора, но не гарантирует, что поместится всё сообщение. `String` не является ошибкой сам по себе: несколько коротких выделений могут быть приемлемы на ESP32, но измеряй стоимость многократной конкатенации при ограниченном heap.",
        "activity": "Может ли `char label[8]` хранить семь видимых символов или восемь? Учти, что терминатор `\\0` занимает один байт.",
        "rules": ["Оставляй один байт буфера для терминатора.", "Не считай `char*` операцией выделения памяти.", "Для записи форматированного текста используй `snprintf` с ёмкостью.", "Проверяй усечение по результату и учитывай пределы RAM/heap целевой платы."],
        "diagram": "char[8]: 7 символов текста + '\\0'; snprintf(buffer, capacity, ...); если результат >= capacity, текст усечён.",
        "code1": "#include <string.h>\\n\\nvoid setup() {\\n  char label[8] = \"sensor\";\\n  const char* suffix = \"_channel\";\\n  // strcat(label, suffix); // ПЕРЕПОЛНЕНИЕ БУФЕРА: не запускай\\n  Serial.println(suffix);\\n  Serial.println(label);\\n}\\n\\nvoid loop() {}",
        "code2": "#include <stdio.h>\\n\\nvoid setup() {\\n  char label[24];\\n  const unsigned channel = 3;\\n  const int written = snprintf(label, sizeof(label),\\n                               \"sensor_%u\", channel);\\n  if (written < 0 || (size_t)written >= sizeof(label)) {\\n    Serial.println(\"message truncated\");\\n    return;\\n  }\\n  Serial.println(label); // sensor_3\\n}\\n\\nvoid loop() {}",
        "terms": [
            ("C-строка", "Текст в массиве символов, заканчивающийся первым байтом `\\0`.", "Ёмкость должна включать и видимые символы, и завершающий байт.", "char label[8] = \"sensor\";"),
            ("Нулевой терминатор", "Байт со значением ноль, обозначающий конец C-строки.", "В буфере на восемь байт помещается не более семи символов текста плюс терминатор.", "'\\0'"),
            ("snprintf", "Функция форматированного вывода, записывающая текст в пределах заданной ёмкости.", "Возвращённое значение помогает определить усечение.", "snprintf(buf, sizeof(buf), \"%u\", value)"),
        ],
    },
}

QUIZ_ADDITIONS = {
    "az": [
        {"id": "q5", "prompt": "char label[8] üçün sonlandırıcı nəzərə alınanda maksimum neçə görünən simvol qalır?", "options": ["6", "7", "8", "9"], "answer": "7", "explanation": "C sətri üçün bir bayt `\\0` terminatoruna ayrılır; səkkiz baytlıq massivdə yeddi görünən simvol qalır."},
        {"id": "q6", "prompt": "snprintf() çağırışından sonra mətnin kəsilib-kəsilmədiyini necə yoxlayırsan?", "options": ["Qayıdan uzunluğu bufer tutumu ilə müqayisə etməklə", "Yalnız buferin ilk simvoluna baxmaqla", "char* göstəricinin ünvanını yoxlamaqla", "Buferi təmizləyib yenidən yazmaqla"], "answer": "Qayıdan uzunluğu bufer tutumu ilə müqayisə etməklə", "explanation": "Qaytarılan tələb olunan uzunluq tutuma çatır və ya onu aşırsa, bütün mətn və terminator yerləşməyib."},
    ],
    "tr": [
        {"id": "q5", "prompt": "char label[8] için sonlandırıcı hesaba katıldığında en çok kaç görünür karakter kalır?", "options": ["6", "7", "8", "9"], "answer": "7", "explanation": "C dizgesinde bir bayt `\\0` sonlandırıcısına ayrılır; sekiz baytlık dizide yedi görünür karakter kalır."},
        {"id": "q6", "prompt": "snprintf() çağrısından sonra metnin kesilip kesilmediği nasıl denetlenir?", "options": ["Dönen uzunluğu tampon kapasitesiyle karşılaştırarak", "Yalnızca ilk karaktere bakarak", "char* işaretçisinin adresini denetleyerek", "Tamponu temizleyip yeniden yazarak"], "answer": "Dönen uzunluğu tampon kapasitesiyle karşılaştırarak", "explanation": "Gereken uzunluk kapasiteye eşit veya büyükse metnin tümü ve sonlandırıcısı sığmamıştır."},
    ],
    "en": [
        {"id": "q5", "prompt": "How many visible characters fit in `char label[8]` when the terminator is included?", "options": ["6", "7", "8", "9"], "answer": "7", "explanation": "A C string reserves one byte for `\\0`, leaving seven visible characters in an eight-byte array."},
        {"id": "q6", "prompt": "How can code detect whether `snprintf()` truncated its output?", "options": ["Compare its returned length with the buffer capacity", "Inspect only the first character", "Check the address of the char pointer", "Clear the buffer and write again"], "answer": "Compare its returned length with the buffer capacity", "explanation": "If the required length is at least the capacity, the full text and its terminator did not fit."},
    ],
    "ru": [
        {"id": "q5", "prompt": "Сколько видимых символов помещается в char label[8] с учётом терминатора?", "options": ["6", "7", "8", "9"], "answer": "7", "explanation": "Один байт C-строки занимает `\\0`, поэтому в массиве из восьми байт остаётся семь видимых символов."},
        {"id": "q6", "prompt": "Как определить, усекла ли функция snprintf() текст?", "options": ["Сравнить возвращённую длину с ёмкостью буфера", "Проверить только первый символ", "Проверить адрес char-указателя", "Очистить буфер и записать ещё раз"], "answer": "Сравнить возвращённую длину с ёмкостью буфера", "explanation": "Если требуемая длина равна ёмкости или больше неё, весь текст вместе с терминатором не поместился."},
    ],
}

TERMS = {
    "az": ("embedded-c-string", "embedded-null-terminator", "embedded-snprintf"),
    "tr": ("embedded-c-string", "embedded-null-terminator", "embedded-snprintf"),
    "en": ("embedded-c-string", "embedded-null-terminator", "embedded-snprintf"),
    "ru": ("embedded-c-string", "embedded-null-terminator", "embedded-snprintf"),
}
HEADINGS = {
    "az": ("Səhnə", "Zehni model", "Mərhələ 1: bufer riskini gör", "Mərhələ 2: tutumu yoxla", "Sərhəd halı", "Özün yoxla", "Yayğın səhv", "Yadda saxla", "İlk dəfə keçən termin və əmrlər"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1: tampon riskini gör", "Aşama 2: kapasiteyi denetle", "Sınır durumu", "Sen dene", "Yaygın hata", "Uygulanabilir kurallar", "İlk kez geçen terim ve komutlar"),
    "en": ("Scene", "Mental model", "Stage 1: spot the buffer risk", "Stage 2: check capacity", "Edge case", "Try it", "Common mistake", "Rules to keep", "Key terms and commands first introduced in this lesson"),
    "ru": ("Ситуация", "Ментальная модель", "Этап 1: найди риск буфера", "Этап 2: проверь ёмкость", "Граничный случай", "Попробуй", "Частая ошибка", "Практические правила", "Впервые встречающиеся термины и команды"),
}


def rewrite():
    for locale in LOCALES:
        content = CONTENT[locale]
        path = ROOT / "courses" / "embedded" / locale / "topics" / "cpp_string_char_buffer.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        scene, model, stage1, stage2, edge, activity, warning, rules_heading, terms_heading = HEADINGS[locale]
        data["title"] = content["title"]
        data["sources"] = [
            "https://docs.arduino.cc/language-reference/en/variables/data-types/string/",
            "https://en.cppreference.com/w/c/io/fprintf.html",
            "https://en.cppreference.com/w/c/string/byte/strcat.html",
        ]
        data["firstUseTerms"] = list(TERMS[locale])
        data["estimatedMinutes"] = 16
        data["visual_description"] = content["diagram"]
        data["spans"] = [
            {"type": "text", "text": f"{scene}: {content['title']}\n", "bold": True},
            {"type": "text", "text": content["scene"] + "\n\n"},
            {"type": "detail", "title": model, "text": content["model"]},
            {"type": "diagram", "id": f"cpp_string_buffer_model_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
            {"type": "text", "text": stage1 + "\n", "bold": True},
            {"type": "code", "language": "cpp", "code": content["code1"].replace("\\n", "\n"), "showCopyButton": True},
            {"type": "text", "text": content["step1"] + "\n\n"},
            {"type": "text", "text": stage2 + "\n", "bold": True},
            {"type": "code", "language": "cpp", "code": content["code2"].replace("\\n", "\n"), "showCopyButton": True},
            {"type": "text", "text": content["step2"] + "\n\n"},
            {"type": "detail", "title": edge, "text": content["edge"]},
            {"type": "tip", "title": activity, "text": content["activity"]},
            {"type": "warning", "title": warning, "text": content["edge"]},
            {"type": "text", "text": rules_heading + "\n", "bold": True},
            {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"},
            {"type": "text", "text": terms_heading + "\n", "bold": True},
            {"type": "text", "text": "\n".join(f"{term} — {short}" for term, short, _, _ in content["terms"]) + "\n"},
        ]
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sync_index_title(locale, "cpp_string_char_buffer", content["title"])

        dictionary_path = ROOT / "courses" / "embedded" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
        known = {entry.get("term", "").casefold() for entry in entries}
        section = next((item for item in dictionary.get("sections", []) if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in content["terms"]:
            if term.casefold() not in known:
                section.setdefault("entries", []).append({
                    "term": term, "kind": "technical term", "short": short,
                    "detail": detail, "example": example,
                })
                known.add(term.casefold())
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        quiz_path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_cpp_string_char_buffer_{locale}.json"
        quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
        existing = {question.get("id") for question in quiz.get("questions", [])}
        for question in QUIZ_ADDITIONS[locale]:
            if question["id"] not in existing:
                question["topicId"] = f"embedded_cpp_string_char_buffer_{locale}"
                question["type"] = "multiple_choice"
                quiz.setdefault("questions", []).append(question)
        quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rewrite()
