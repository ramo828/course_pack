import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")


def sync_index_title(locale, title):
    path = ROOT / "courses" / "embedded" / locale / "index.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    relative = f"courses/embedded/{locale}/topics/arduino_millis_timing.json"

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
        "title": "Bloklamayan vaxtlama: millis() ilə LED və sensor",
        "scene": "Lövhə LED-i hər saniyə dəyişməli, eyni zamanda Serial-dan gələn sensor əmrlərini itirməməlidir. `delay()` ilə qurulan gözləmə zamanı əsas dövr başqa işi görmədiyi üçün gecikən sensor və ya rabitə xidməti cavabsız qala bilər.",
        "model": "`delay()` prosessorun proqram axınını gözlədir. `millis()` isə başlanğıcdan keçən vaxtı qaytarır; əsas dövr işləməyə davam edir və hər keçiddə vaxt fərqini yoxlayır. Bu, vaxtı idarəetmə axınından ayırır.",
        "step1": "Sadə Blink nümunəsi LED-i dəyişdikdən sonra bir saniyə dayanır. Bu müddətdə dövr Serial buferini oxuya və ya başqa tapşırığa vaxt ayıra bilmir; gecikmə davranışı sadə olsa da, sistemin reaksiyasını bloklayır.",
        "step2": "Əvvəlki keçiddən bəri keçən vaxtı ölç: `now - previous >= interval`. Müqayisəni vaxtın özünə yox, unsigned fərqə əsaslandır. LED dəyişəndən sonra sensor oxunuşu və Serial emalı eyni dövrdə davam edə bilər.",
        "edge": "`millis()` sayğacı 32-bit unsigned olduğundan təxminən 49,7 gündən sonra sıfıra qayıdır. Unsigned çıxma bir rollover-u düzgün idarə edir; lakin proqramın yoxlamasız tam rollover müddətindən çox yatması keçən vaxtı bərpa etməyə imkan verməz.",
        "activity": "LED yanılı ikən Serial buferinə komanda gəlsə, `delay(1000)` və `millis()` variantlarından hansı onu daha tez emal edə bilər? Niyə?",
        "rules": ["Uzun gözləmə üçün `delay()`-dən qaç.", "Hər dövrdə indiki vaxtla əvvəlki vaxtın unsigned fərqini yoxla.", "`millis()`-in rollover-u üçün dəqiq vaxtların birbaşa müqayisəsi yox, fərq müqayisəsi et.", "Sensor, rabitə və vaxt yoxlamalarını bloklamayan qısa dövrədə saxla."],
        "diagram": "delay(): gözlə → işlə; millis(): vaxtı yoxla → LED-i dəyiş → sensor/Serial işini davam etdir.",
        "code1": "const uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(1000); // bu müddətdə loop dayanır\\n  digitalWrite(ledPin, LOW);\\n  delay(1000);\\n}",
        "code2": "const uint8_t ledPin = LED_BUILTIN;\\nconst uint32_t intervalMs = 1000;\\nuint32_t previousMs = 0;\\nbool ledOn = false;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const uint32_t now = millis();\\n  if ((uint32_t)(now - previousMs) >= intervalMs) {\\n    previousMs = now;\\n    ledOn = !ledOn;\\n    digitalWrite(ledPin, ledOn ? HIGH : LOW);\\n  }\\n  // Sensor və Serial işləri burada davam edə bilər.\\n}",
        "terms": [
            ("millis()", "Lövhə işə düşəndən bəri keçən millisaniyələri qaytaran vaxt funksiyası.", "Əsas dövrü dayandırmadan interval ölçməyə imkan verir.", "if ((uint32_t)(millis() - previous) >= interval)"),
            ("Bloklayan gecikmə", "Cari proqram axınını müəyyən müddət dayandıran gözləmə əməliyyatı.", "delay() çağırışı zamanı loop sensor və Serial işini emal etmir.", "delay(1000);"),
            ("Sayğac rollover-u", "Sabit enli sayğac maksimuma çatdıqdan sonra başlanğıca qayıtması.", "millis() təxminən 49,7 gündən sonra sıfırlanır; unsigned fərq üsulu bir rollover-u idarə edir.", "uint32_t now - previous"),
        ],
    },
    "tr": {
        "title": "Bloklamayan zamanlama: millis() ile LED ve sensör",
        "scene": "Kart LED’i her saniye değiştirmeli, aynı zamanda Serial’dan gelen sensör komutlarını kaçırmamalı. `delay()` ile beklerken ana döngü başka iş yapmadığından geciken sensör veya iletişim hizmeti yanıtsız kalabilir.",
        "model": "`delay()` program akışını bekletir. `millis()` ise başlangıçtan beri geçen süreyi verir; ana döngü çalışmayı sürdürür ve her turda süre farkını denetler. Böylece zamanlama, kontrol akışını durdurmadan yapılır.",
        "step1": "Basit Blink örneği LED’i değiştirdikten sonra bir saniye bekler. Bu sırada döngü Serial arabelleğini okuyamaz veya başka göreve zaman ayıramaz; kod basit olsa da sistemin yanıt vermesini engeller.",
        "step2": "Önceki kontrolden beri geçen süreyi ölç: `now - previous >= interval`. Karşılaştırmayı mutlak zamana değil unsigned farka dayandır. LED değişirken sensör okuma ve Serial işleme aynı döngüde sürdürülebilir.",
        "edge": "`millis()` sayacı 32 bit unsigned olduğundan yaklaşık 49,7 gün sonra sıfıra döner. Unsigned çıkarma tek bir rollover’ı doğru yönetir; ancak program kontrol etmeden tam bir rollover’dan uzun süre uyursa geçen süre geri çıkarılamaz.",
        "activity": "LED yanarken Serial arabelleğine komut gelirse hangisi daha erken işleyebilir: `delay(1000)` kullanan sürüm mü, `millis()` kullanan mı? Neden?",
        "rules": ["Uzun beklemeler için `delay()` kullanmaktan kaçın.", "Her turda şimdiki zaman ile önceki zamanın unsigned farkını denetle.", "`millis()` rollover’u için mutlak zamanı değil farkı karşılaştır.", "Sensör, iletişim ve zaman denetimini kısa, bloklamayan döngüde sürdür."],
        "diagram": "delay(): bekle → çalış; millis(): zamanı denetle → LED’i değiştir → sensör/Serial işine devam et.",
        "code1": "const uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(1000); // bu sürede loop durur\\n  digitalWrite(ledPin, LOW);\\n  delay(1000);\\n}",
        "code2": "const uint8_t ledPin = LED_BUILTIN;\\nconst uint32_t intervalMs = 1000;\\nuint32_t previousMs = 0;\\nbool ledOn = false;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const uint32_t now = millis();\\n  if ((uint32_t)(now - previousMs) >= intervalMs) {\\n    previousMs = now;\\n    ledOn = !ledOn;\\n    digitalWrite(ledPin, ledOn ? HIGH : LOW);\\n  }\\n  // Sensör ve Serial işleri burada sürebilir.\\n}",
        "terms": [
            ("millis()", "Kart çalışmaya başladıktan beri geçen milisaniyeleri döndüren zaman işlevi.", "Ana döngüyü durdurmadan zaman aralığı ölçmeyi sağlar.", "if ((uint32_t)(millis() - previous) >= interval)"),
            ("Bloklayan gecikme", "Geçerli program akışını belirli bir süre durduran bekleme işlemi.", "delay() çağrısında loop sensör ve Serial işleyemez.", "delay(1000);"),
            ("Sayaç rollover’u", "Sabit genişlikli sayacın en büyük değerinden sonra başlangıca dönmesi.", "millis() yaklaşık 49,7 günde sıfırlanır; unsigned fark yöntemi bir rollover’u yönetir.", "uint32_t now - previous"),
        ],
    },
    "en": {
        "title": "Non-blocking timing: an LED and sensor with millis()",
        "scene": "The board must toggle an LED every second without missing sensor commands arriving over Serial. While a `delay()` call waits, the main loop does no other work, so a late sensor or communication service can remain unanswered.",
        "model": "`delay()` suspends the current program flow. `millis()` returns elapsed time since startup; the main loop keeps running and checks the elapsed interval on each pass. Timing is separated from waiting.",
        "step1": "A basic Blink example waits one second after changing the LED. During that wait, the loop cannot read the Serial buffer or service another task. The code is simple, but the system stops responding.",
        "step2": "Measure elapsed time since the previous check: `now - previous >= interval`. Compare the unsigned difference, not absolute timestamps. Sensor reads and Serial processing can continue in the same loop while the LED is timed.",
        "edge": "The 32-bit unsigned `millis()` counter wraps to zero after about 49.7 days. Unsigned subtraction handles one rollover; if the program goes unchecked for longer than a full counter period, it cannot recover how much time passed.",
        "activity": "If a command arrives in the Serial buffer while the LED is on, which version can process it sooner: `delay(1000)` or the `millis()` loop? Why?",
        "rules": ["Avoid `delay()` for long waits.", "Check the unsigned difference between current and previous timestamps on every pass.", "Handle `millis()` rollover with elapsed-time subtraction, not absolute-time comparison.", "Keep sensor, communication, and timing checks in a short non-blocking loop."],
        "diagram": "delay(): wait → work; millis(): check time → toggle LED → continue sensor/Serial work.",
        "code1": "const uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(1000); // loop is blocked here\\n  digitalWrite(ledPin, LOW);\\n  delay(1000);\\n}",
        "code2": "const uint8_t ledPin = LED_BUILTIN;\\nconst uint32_t intervalMs = 1000;\\nuint32_t previousMs = 0;\\nbool ledOn = false;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const uint32_t now = millis();\\n  if ((uint32_t)(now - previousMs) >= intervalMs) {\\n    previousMs = now;\\n    ledOn = !ledOn;\\n    digitalWrite(ledPin, ledOn ? HIGH : LOW);\\n  }\\n  // Sensor and Serial work can continue here.\\n}",
        "terms": [
            ("millis()", "A time function returning milliseconds elapsed since the board started.", "It measures intervals without stopping the main loop.", "if ((uint32_t)(millis() - previous) >= interval)"),
            ("Blocking delay", "A wait operation that suspends the current program flow for a period.", "During delay(), loop cannot service sensors or Serial input.", "delay(1000);"),
            ("Counter rollover", "A fixed-width counter returning to its start after reaching its maximum.", "millis() wraps after about 49.7 days; unsigned elapsed-time subtraction handles one rollover.", "uint32_t now - previous"),
        ],
    },
    "ru": {
        "title": "Неблокирующее время: LED и датчик с millis()",
        "scene": "Плата должна переключать LED каждую секунду и не пропускать команды датчика через Serial. Пока выполняется `delay()`, основной цикл не делает другую работу, поэтому ответ датчика или службы связи может задержаться.",
        "model": "`delay()` приостанавливает текущий поток программы. `millis()` возвращает время с момента запуска; основной цикл продолжает выполняться и проверяет интервал на каждом проходе. Так измерение времени не превращается в ожидание.",
        "step1": "Простой пример Blink ждёт секунду после переключения LED. В это время цикл не читает буфер Serial и не обслуживает другие задачи. Код прост, но система перестаёт реагировать.",
        "step2": "Измеряй время с предыдущей проверки: `now - previous >= interval`. Сравнивай unsigned-разность, а не абсолютные отметки времени. Чтение датчика и обработка Serial могут продолжаться в том же цикле.",
        "edge": "32-битный unsigned-счётчик `millis()` обнуляется примерно через 49,7 дня. Беззнаковое вычитание корректно обрабатывает один rollover; если программа не проверяет время дольше полного периода счётчика, восстановить прошедшее время нельзя.",
        "activity": "Если команда приходит в буфер Serial, пока LED включён, какой вариант обработает её раньше: `delay(1000)` или цикл с `millis()`? Почему?",
        "rules": ["Избегай `delay()` для длительных ожиданий.", "На каждом проходе проверяй unsigned-разность текущей и предыдущей отметки.", "Учитывай rollover `millis()` вычитанием интервала, а не сравнением абсолютного времени.", "Оставляй обработку датчика, связи и времени в коротком неблокирующем цикле."],
        "diagram": "delay(): ждать → работать; millis(): проверить время → переключить LED → продолжить работу датчика/Serial.",
        "code1": "const uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(1000); // цикл здесь заблокирован\\n  digitalWrite(ledPin, LOW);\\n  delay(1000);\\n}",
        "code2": "const uint8_t ledPin = LED_BUILTIN;\\nconst uint32_t intervalMs = 1000;\\nuint32_t previousMs = 0;\\nbool ledOn = false;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const uint32_t now = millis();\\n  if ((uint32_t)(now - previousMs) >= intervalMs) {\\n    previousMs = now;\\n    ledOn = !ledOn;\\n    digitalWrite(ledPin, ledOn ? HIGH : LOW);\\n  }\\n  // Здесь можно продолжать работу датчика и Serial.\\n}",
        "terms": [
            ("millis()", "Функция времени, возвращающая миллисекунды с момента запуска платы.", "Позволяет измерять интервал, не останавливая основной цикл.", "if ((uint32_t)(millis() - previous) >= interval)"),
            ("Блокирующая задержка", "Ожидание, приостанавливающее текущий поток программы на заданное время.", "Во время delay() цикл не обрабатывает датчики и Serial.", "delay(1000);"),
            ("Переполнение счётчика", "Возврат счётчика фиксированной ширины к началу после максимального значения.", "millis() обнуляется примерно через 49,7 дня; unsigned-вычитание обрабатывает один rollover.", "uint32_t now - previous"),
        ],
    },
}

QUIZ_ADDITIONS = {
    "az": [
        {"id": "q5", "prompt": "millis() sayğacı rollover etdikdən sonra intervalı necə etibarlı yoxlamaq olar?", "options": ["now > previous + interval", "(uint32_t)(now - previous) >= interval", "now == interval", "delay(interval)"], "answer": "(uint32_t)(now - previous) >= interval", "explanation": "Unsigned fərq bir sayğac rollover-unu düzgün idarə edir; mütləq vaxtların sadə müqayisəsi etmir."},
        {"id": "q6", "prompt": "delay(1000) çağırışının əsas dövrə təsiri nədir?", "options": ["Bir saniyə ərzində dövr başqa işi emal etmir", "Sensor oxunuşlarını paralel icra edir", "millis() sayğacını sıfırlayır", "Bütün interrupt-ları daimi söndürür"], "answer": "Bir saniyə ərzində dövr başqa işi emal etmir", "explanation": "delay() cari proqram axınını gözlədir; bu müddətdə loop-da sensor və Serial emalı davam etmir."},
    ],
    "tr": [
        {"id": "q5", "prompt": "millis() sayacı rollover yaptıktan sonra aralık nasıl güvenilir denetlenir?", "options": ["now > previous + interval", "(uint32_t)(now - previous) >= interval", "now == interval", "delay(interval)"], "answer": "(uint32_t)(now - previous) >= interval", "explanation": "Unsigned fark tek bir sayaç rollover’unu doğru yönetir; mutlak zamanların basit karşılaştırması yönetmez."},
        {"id": "q6", "prompt": "delay(1000) çağrısının ana döngüye etkisi nedir?", "options": ["Döngü bir saniye boyunca başka iş yapmaz", "Sensör okumalarını paralel yürütür", "millis() sayacını sıfırlar", "Tüm interrupt’ları kalıcı kapatır"], "answer": "Döngü bir saniye boyunca başka iş yapmaz", "explanation": "delay() program akışını bekletir; bu sırada loop içindeki sensör ve Serial işleme sürmez."},
    ],
    "en": [
        {"id": "q5", "prompt": "How can an interval be checked reliably after the `millis()` counter rolls over?", "options": ["`now > previous + interval`", "`(uint32_t)(now - previous) >= interval`", "`now == interval`", "`delay(interval)`"], "answer": "`(uint32_t)(now - previous) >= interval`", "explanation": "Unsigned elapsed-time subtraction handles one counter rollover; a direct comparison of absolute timestamps does not."},
        {"id": "q6", "prompt": "What is the effect of calling `delay(1000)` in the main loop?", "options": ["The loop does no other work for one second", "Sensor reads run in parallel", "The `millis()` counter resets", "All interrupts stay disabled"], "answer": "The loop does no other work for one second", "explanation": "`delay()` suspends the current flow; sensor and Serial processing in loop do not continue during the wait."},
    ],
    "ru": [
        {"id": "q5", "prompt": "Как надёжно проверить интервал после rollover счётчика millis()?", "options": ["now > previous + interval", "(uint32_t)(now - previous) >= interval", "now == interval", "delay(interval)"], "answer": "(uint32_t)(now - previous) >= interval", "explanation": "Unsigned-вычитание прошедшего времени обрабатывает один rollover счётчика, а прямое сравнение абсолютных отметок — нет."},
        {"id": "q6", "prompt": "Как вызов delay(1000) влияет на основной цикл?", "options": ["Цикл не выполняет другую работу одну секунду", "Чтение датчиков выполняется параллельно", "Счётчик millis() обнуляется", "Все прерывания отключаются навсегда"], "answer": "Цикл не выполняет другую работу одну секунду", "explanation": "delay() приостанавливает поток программы; обработка датчиков и Serial в loop во время ожидания не продолжается."},
    ],
}

TERMS = {
    "az": ("embedded-millis", "embedded-blocking-delay", "embedded-counter-rollover"),
    "tr": ("embedded-millis", "embedded-blocking-delay", "embedded-counter-rollover"),
    "en": ("embedded-millis", "embedded-blocking-delay", "embedded-counter-rollover"),
    "ru": ("embedded-millis", "embedded-blocking-delay", "embedded-counter-rollover"),
}
HEADINGS = {
    "az": ("Səhnə", "Zehni model", "Mərhələ 1: bloklanan dövr", "Mərhələ 2: vaxtı yoxla", "Sərhəd halı", "Özün yoxla", "Yayğın səhv", "Yadda saxla", "İlk dəfə keçən termin və əmrlər"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1: bloklanan döngü", "Aşama 2: zamanı denetle", "Sınır durumu", "Sen dene", "Yaygın hata", "Uygulanabilir kurallar", "İlk kez geçen terim ve komutlar"),
    "en": ("Scene", "Mental model", "Stage 1: the blocked loop", "Stage 2: check elapsed time", "Edge case", "Try it", "Common mistake", "Rules to keep", "Key terms and commands first introduced in this lesson"),
    "ru": ("Ситуация", "Ментальная модель", "Этап 1: заблокированный цикл", "Этап 2: проверь прошедшее время", "Граничный случай", "Попробуй", "Частая ошибка", "Практические правила", "Впервые встречающиеся термины и команды"),
}


def rewrite():
    for locale in LOCALES:
        content = CONTENT[locale]
        path = ROOT / "courses" / "embedded" / locale / "topics" / "arduino_millis_timing.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        scene, model, stage1, stage2, edge, activity, warning, rules_heading, terms_heading = HEADINGS[locale]
        code1 = content["code1"].replace("\\n", "\n")
        code2 = content["code2"].replace("\\n", "\n")
        terms = content["terms"]
        data["title"] = content["title"]
        data["sources"] = [
            "https://docs.arduino.cc/language-reference/en/functions/time/millis/",
            "https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/",
        ]
        data["firstUseTerms"] = list(TERMS[locale])
        data["estimatedMinutes"] = 16
        data["visual_description"] = content["diagram"]
        data["spans"] = [
            {"type": "text", "text": f"{scene}: {content['title']}\n", "bold": True},
            {"type": "text", "text": content["scene"] + "\n\n"},
            {"type": "detail", "title": model, "text": content["model"]},
            {"type": "diagram", "id": f"arduino_millis_model_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
            {"type": "text", "text": stage1 + "\n", "bold": True},
            {"type": "code", "language": "cpp", "code": code1, "showCopyButton": True},
            {"type": "text", "text": content["step1"] + "\n\n"},
            {"type": "text", "text": stage2 + "\n", "bold": True},
            {"type": "code", "language": "cpp", "code": code2, "showCopyButton": True},
            {"type": "text", "text": content["step2"] + "\n\n"},
            {"type": "detail", "title": edge, "text": content["edge"]},
            {"type": "tip", "title": activity, "text": content["activity"]},
            {"type": "warning", "title": warning, "text": content["edge"]},
            {"type": "text", "text": rules_heading + "\n", "bold": True},
            {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"},
            {"type": "text", "text": terms_heading + "\n", "bold": True},
            {"type": "text", "text": "\n".join(f"{term} — {short}" for term, short, _, _ in terms) + "\n"},
        ]
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sync_index_title(locale, content["title"])

        dictionary_path = ROOT / "courses" / "embedded" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
        known = {entry.get("term", "").casefold() for entry in entries}
        section = next((item for item in dictionary.get("sections", []) if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in terms:
            if term.casefold() not in known:
                section.setdefault("entries", []).append({
                    "term": term, "kind": "technical term", "short": short,
                    "detail": detail, "example": example,
                })
                known.add(term.casefold())
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        quiz_path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_arduino_millis_timing_{locale}.json"
        quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
        existing = {question.get("id") for question in quiz.get("questions", [])}
        for question in QUIZ_ADDITIONS[locale]:
            if question["id"] not in existing:
                question["topicId"] = f"embedded_arduino_millis_timing_{locale}"
                question["type"] = "multiple_choice"
                quiz.setdefault("questions", []).append(question)
        quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rewrite()
