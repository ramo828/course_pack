import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")

RUST = {
    "en": {
        "scene": "A log formatter must read a large String without taking it from its caller. Rust permits a temporary borrow, but the reference must not outlive the String it points into.",
        "model": "Picture one owner holding the String and a temporary view borrowing it. Many shared `&T` views can read together; a mutable `&mut T` view must be exclusive. The compiler checks that the owner remains alive whenever a view is used. A lifetime describes that valid region and relationship; it does not extend storage.",
        "error": "This intentionally fails: `drop` takes ownership while `view` is still used. Rust rejects the dangling-reference risk at compile time, typically as E0505.",
        "fixed": "`byte_len` borrows `&str`, so the caller remains the owner of `name`. The borrow ends after the call; no clone is needed just to inspect the text.",
        "lifetime": "The annotation ties the returned slice to `left`; it does not allocate or extend either input. Rust often infers simple relationships, while an explicit name makes the contract visible.",
        "edge": "Finish a shared read before creating a mutable borrow of the same String. A reference to a local value cannot be returned after that value is dropped.",
        "activity": "Predict whether this is accepted: create `view = &name[..]`, print it, then append to `name`. Which borrow must end before the append?",
        "rules": ["Pass `&str` when a function only reads text.", "Use `&mut T` only for exclusive mutation.", "A reference is valid only while its owner lives.", "Use compiler errors to locate conflicting access."],
        "diagram": "One String owner → temporary shared view → view ends before its owner is moved or mutated.",
    },
    "az": {
        "scene": "Log sətrini formatlayan funksiya böyük String-i çağırandan almadan oxumalıdır. Rust mətnə müvəqqəti borc götürülmüş istinadla baxmağa imkan verir, amma istinad göstərdiyi String-dən uzun yaşamamalıdır.",
        "model": "String-in bir sahibi, ona baxan müvəqqəti görüntüsü olduğunu düşün. Bir neçə dəyişməz `&T` eyni vaxtda oxuya bilər; dəyişən `&mut T` isə tək olmalıdır. Kompilyator istinadın istifadəsi zamanı sahibin yaşadığını yoxlayır. Ömür etibarlı sahəni və əlaqəni təsvir edir, yaddaşın ömrünü uzatmır.",
        "error": "Bu nümunə qəsdən derlənmir: `drop` sahibliyi götürür, amma `view` sonra istifadə olunur. Rust asılı qalmış istinad riskini kompilyasiya vaxtında (adətən E0505 ilə) rədd edir.",
        "fixed": "`byte_len` `&str` borc alır, ona görə `name`-in sahibi çağıranda qalır. Borc funksiya bitəndə sona çatır; mətni oxumaq üçün kopya yaratmaq lazım deyil.",
        "lifetime": "Annotasiya qaytarılan kəsiyi `left` ilə əlaqələndirir; yaddaş ayırmır və girişləri uzatmır. Sadə əlaqələri Rust özü çıxara bilər, adı açıq yazmaq isə müqaviləni görünən edir.",
        "edge": "Eyni String-dən dəyişən borc almadan əvvəl paylaşılmış oxu borcunu bitir. Yerli dəyərə istinad həmin dəyər silindikdən sonra qaytarıla bilməz.",
        "activity": "Əvvəl təxmin et: `view = &name[..]` yarat, onu çap et, sonra `name`-ə mətn əlavə et. Əlavədən əvvəl hansı borc bitməlidir?",
        "rules": ["Funksiya yalnız oxuyursa `&str` ötür.", "`&mut T`-ni yalnız tək dəyişiklik lazım olduqda işlət.", "İstinad yalnız sahibi yaşadığı müddətdə etibarlıdır.", "Ziddiyyətli istifadənin yerini kompilyator xətasından tap."],
        "diagram": "Bir String sahibi → müvəqqəti oxu istinadı → sahib köçürülməzdən və ya dəyişdirilməzdən əvvəl istinad bitir.",
    },
    "tr": {
        "scene": "Bir günlük biçimlendirici, büyük String değerini çağırandan almadan okumalı. Rust geçici bir ödünç almaya izin verir; ancak referans, gösterdiği String’den uzun yaşamamalıdır.",
        "model": "String’in tek sahibi ve ona bakan geçici bir görünüm olduğunu düşün. Birden çok değiştirilemez `&T` birlikte okuyabilir; değiştirilebilir `&mut T` ise tekil olmalıdır. Derleyici, görünüm kullanılırken sahibin yaşadığını denetler. Ömür geçerli bölgeyi ve ilişkiyi anlatır; belleği uzatmaz.",
        "error": "Bu örnek bilerek derlenmez: `drop` sahipliği alır, ancak `view` daha sonra kullanılır. Rust, sarkan referans riskini derleme zamanında (genellikle E0505 ile) reddeder.",
        "fixed": "`byte_len`, `&str` ödünç alır; böylece `name` çağıranda kalır. Ödünç alma çağrı bitince sona erer; yalnızca okumak için kopya gerekmez.",
        "lifetime": "Anotasyon, dönen dilimi `left` ile ilişkilendirir; bellek ayırmaz ve girdileri uzatmaz. Rust basit ilişkileri çoğu zaman çıkarır, açık ad ise sözleşmeyi görünür kılar.",
        "edge": "Aynı String’den değiştirilebilir referans almadan önce paylaşımlı okuma ödüncünü bitir. Yerel bir değere referans, değer bırakıldıktan sonra döndürülemez.",
        "activity": "Önce tahmin et: `view = &name[..]` oluştur, yazdır, sonra `name`’e ekleme yap. Eklemeden önce hangi ödünç alma bitmeli?",
        "rules": ["Yalnızca okuyan fonksiyonlara `&str` ver.", "`&mut T`’yi yalnızca tekil değişiklik gerekiyorsa kullan.", "Referans yalnızca sahibi yaşarken geçerlidir.", "Çakışan erişimi derleyici hatasından bul."],
        "diagram": "Tek String sahibi → geçici paylaşımlı görünüm → sahip taşınmadan veya değiştirilmeden önce görünüm sona erer.",
    },
    "ru": {
        "scene": "Форматировщику журнала нужно прочитать большую строку String, не забирая её у вызывающего кода. Rust позволяет временно заимствовать текст, но ссылка не должна жить дольше самой строки.",
        "model": "Представь одного владельца String и временный вид на его данные. Несколько общих ссылок `&T` могут читать одновременно; изменяемая `&mut T` должна быть единственной. Компилятор проверяет, что владелец жив при использовании ссылки. Срок жизни описывает допустимую область и связь, но не продлевает хранение.",
        "error": "Пример намеренно не компилируется: `drop` забирает владение, но `view` используется позже. Rust отклоняет риск висячей ссылки во время компиляции (обычно E0505).",
        "fixed": "`byte_len` заимствует `&str`, поэтому владельцем `name` остаётся вызывающий код. Заимствование завершается после вызова; копировать строку ради чтения не нужно.",
        "lifetime": "Аннотация связывает возвращённый срез с `left`; она не выделяет память и не продлевает входные значения. Простые связи Rust часто выводит сам, а явное имя делает контракт понятным.",
        "edge": "Заверши общую ссылку для чтения до создания изменяемого заимствования той же String. Ссылку на локальное значение нельзя вернуть после его уничтожения.",
        "activity": "Предскажи результат: создай `view = &name[..]`, выведи его, затем допиши строку в `name`. Какое заимствование должно закончиться до изменения?",
        "rules": ["Передавай `&str`, если функция только читает текст.", "Используй `&mut T` только для исключительного изменения.", "Ссылка действительна, пока жив её владелец.", "По ошибке компилятора найди конфликтующий доступ."],
        "diagram": "Один владелец String → временная общая ссылка для чтения → ссылка завершается до перемещения или изменения владельца.",
    },
}

PYTHON = {
    "en": {
        "scene": "A report must total items in nested folders. Recursion fits when each folder contains smaller folders, but one missing stopping rule can keep adding calls until Python raises RecursionError.",
        "model": "Each call keeps its own local `n` and waits for a smaller call to return. Suspended calls form the call stack. The base case returns without another call; each recursive step must move a valid input toward that base case.",
        "error": "The function keeps calling itself with smaller integers, including negative values. There is no return path that ends the chain, so the stack eventually reaches Python’s recursion limit.",
        "trace": "For `sum_to(3)`, calls expand as `3 + sum_to(2)`, `2 + sum_to(1)`, then `1 + sum_to(0)`. The base case returns 0; results unwind as 1, 3, 6.",
        "edge": "A correct base case does not make recursion unlimited. Deep or user-controlled input can exceed Python’s limit; use a loop or explicit stack for large trees or lists.",
        "activity": "Predict `sum_to(4)` before running it. If the base case becomes `n == 1`, what must it return so the total stays correct?",
        "rules": ["Write the base case before the recursive step.", "Prove each call gets closer to the base case.", "Handle invalid input explicitly.", "Prefer iteration when depth can grow with untrusted input."],
        "diagram": "sum_to(3) → sum_to(2) → sum_to(1) → sum_to(0); results unwind in reverse order.",
        "terms": ["Base case — stops recursion and returns a known result.", "Recursive step — reduces the problem and calls the function again.", "Call stack — stores each active call’s local state and return point."],
    },
    "az": {
        "scene": "Hesabat iç-içə qovluqlardakı elementləri cəmləməlidir. Hər qovluqda daha kiçik qovluqlar olduqda rekursiya əlverişlidir, amma dayanma qaydası unudularsa Python RecursionError verənədək çağırışlar artır.",
        "model": "Hər çağırış öz lokal `n` dəyişənini saxlayır və daha kiçik çağırışın qayıtmasını gözləyir. Gözləyən çağırışlar çağırış stekini yaradır. Baza halı yeni çağırış etmədən qayıdır; rekursiv addım düzgün girişi bu hala yaxınlaşdırmalıdır.",
        "error": "Funksiya mənfi ədədlər daxil olmaqla getdikcə kiçilən ədədlərlə özünü çağırır. Zənciri bitirən qayıdış yoxdur; nəticədə stek Python rekursiya limitinə çatır.",
        "trace": "`sum_to(3)` çağırışları `3 + sum_to(2)`, `2 + sum_to(1)`, sonra `1 + sum_to(0)` şəklində açılır. Baza halı 0 qaytarır; cavablar geriyə 1, 3, 6 kimi hesablanır.",
        "edge": "Düzgün baza halı rekursiyanı sonsuz dərin etmir. Böyük və ya istifadəçidən gələn giriş Python limitini keçə bilər; uzun ağac və siyahılarda dövr və ya açıq stek işlət.",
        "activity": "İşə salmazdan əvvəl `sum_to(4)` nəticəsini təxmin et. Baza halını `n == 1` etsən, cəmin düzgün qalması üçün nə qaytarmalısan?",
        "rules": ["Əvvəl baza halını yaz.", "Hər çağırışın baza halına yaxınlaşdığını yoxla.", "Yanlış girişi ayrıca yoxla.", "Dərinlik etibarsız girişdən asılıdırsa dövr seç."],
        "diagram": "sum_to(3) → sum_to(2) → sum_to(1) → sum_to(0); nəticələr tərs sıra ilə qayıdır.",
        "terms": ["Baza halı — rekursiyanı dayandırıb məlum nəticə qaytarır.", "Rekursiv addım — problemi kiçildərək funksiyanı yenidən çağırır.", "Çağırış steki — aktiv çağırışların lokal vəziyyətini və qayıdış yerini saxlayır."],
    },
    "tr": {
        "scene": "Bir rapor, iç içe klasörlerdeki öğeleri toplamalı. Her klasör daha küçük klasörler içeriyorsa özyineleme uygundur; durma kuralı unutulursa Python RecursionError verene dek çağrılar birikir.",
        "model": "Her çağrı kendi yerel `n` değerini tutar ve daha küçük çağrının dönmesini bekler. Bekleyen çağrılar çağrı yığınını oluşturur. Taban durumu yeni çağrı yapmadan döner; her özyinelemeli adım geçerli girdiyi tabana yaklaştırmalıdır.",
        "error": "Fonksiyon, negatif sayılar dahil giderek küçülen sayılarla kendini çağırır. Zinciri bitiren bir dönüş yolu yoktur; sonunda yığın Python’ın özyineleme sınırına ulaşır.",
        "trace": "`sum_to(3)` önce `3 + sum_to(2)`, sonra `2 + sum_to(1)`, en son `1 + sum_to(0)` olur. Taban durumu 0 döndürür; sonuçlar geri açılarak 1, 3, 6 değerlerini verir.",
        "edge": "Doğru taban durumu özyinelemeyi sınırsız yapmaz. Derin veya kullanıcı kontrollü girdi sınırı aşabilir; büyük ağaç ve listelerde döngü ya da açık yığın kullan.",
        "activity": "Çalıştırmadan önce `sum_to(4)` sonucunu tahmin et. Taban durumunu `n == 1` yaparsan toplamın doğru kalması için ne döndürmelisin?",
        "rules": ["Önce taban durumunu yaz.", "Her çağrının tabana yaklaştığını doğrula.", "Geçersiz girdiyi açıkça ele al.", "Derinlik güvenilmeyen girdiye bağlıysa döngüyü tercih et."],
        "diagram": "sum_to(3) → sum_to(2) → sum_to(1) → sum_to(0); sonuçlar ters sırada açılır.",
        "terms": ["Taban durumu — özyinelemeyi durdurur ve bilinen sonucu döndürür.", "Özyinelemeli adım — problemi küçültüp fonksiyonu yeniden çağırır.", "Çağrı yığını — etkin çağrıların yerel durumunu ve dönüş noktasını tutar."],
    },
    "ru": {
        "scene": "Отчёту нужно просуммировать элементы во вложенных папках. Рекурсия подходит, когда каждая папка содержит меньшие папки, но без условия остановки вызовы будут накапливаться до RecursionError.",
        "model": "У каждого вызова своё локальное `n`; он ждёт результата от вызова с меньшим значением. Приостановленные вызовы образуют стек вызовов. Базовый случай возвращает результат без нового вызова, а каждый шаг приближает корректный ввод к базе.",
        "error": "Функция вызывает себя с всё меньшими числами, включая отрицательные. У цепочки нет завершающего возврата, поэтому стек достигает предела рекурсии Python.",
        "trace": "`sum_to(3)` раскрывается как `3 + sum_to(2)`, затем `2 + sum_to(1)`, затем `1 + sum_to(0)`. База возвращает 0, а результаты сворачиваются как 1, 3, 6.",
        "edge": "Даже правильная база не делает глубину бесконечной. Глубокий или пользовательский ввод может превысить предел Python; для больших деревьев и списков используй цикл или явный стек.",
        "activity": "Предскажи `sum_to(4)` до запуска. Если база — `n == 1`, что нужно вернуть, чтобы сумма осталась верной?",
        "rules": ["Сначала определи базовый случай.", "Проверь, что каждый вызов приближает к базе.", "Явно обработай недопустимый ввод.", "При неограниченной глубине выбери цикл."],
        "diagram": "sum_to(3) → sum_to(2) → sum_to(1) → sum_to(0); результаты сворачиваются в обратном порядке.",
        "terms": ["Базовый случай — останавливает рекурсию и возвращает известный результат.", "Рекурсивный шаг — уменьшает задачу и вызывает функцию снова.", "Стек вызовов — хранит локальное состояние активных вызовов и точки возврата."],
    },
}

PYTHON_GLOSSARY = {
    "en": [
        ("Base case", "A condition that stops recursive calls and returns a known result.", "Without a reachable base case, calls continue until the recursion limit.", "if n == 0: return 0"),
        ("Recursive step", "The part of a recursive function that reduces the input and calls itself.", "Each step must make progress toward the base case.", "return n + sum_to(n - 1)"),
        ("Call stack", "The runtime structure that stores active function calls, their local values, and return points.", "Recursive calls wait on the stack until deeper calls return.", "sum_to(3) → sum_to(2) → sum_to(1)"),
    ],
    "az": [
        ("Baza halı", "Rekursiv çağırışları dayandırıb məlum nəticə qaytaran şərt.", "Çatılan baza halı olmazsa çağırışlar rekursiya limitinədək davam edir.", "if n == 0: return 0"),
        ("Rekursiv addım", "Girişi kiçildib funksiyanı yenidən çağıran hissə.", "Hər addım baza halına doğru irəliləməlidir.", "return n + sum_to(n - 1)"),
        ("Çağırış steki", "Aktiv funksiya çağırışlarını, lokal dəyərləri və qayıdış nöqtələrini saxlayan icra quruluşu.", "Dərin çağırışlar qayıdana qədər əvvəlkilər stekdə gözləyir.", "sum_to(3) → sum_to(2) → sum_to(1)"),
    ],
    "tr": [
        ("Taban durumu", "Özyinelemeli çağrıları durdurup bilinen sonucu döndüren koşul.", "Ulaşılabilir bir taban durumu yoksa çağrılar özyineleme sınırına dek sürer.", "if n == 0: return 0"),
        ("Özyinelemeli adım", "Girdiyi küçültüp fonksiyonu yeniden çağıran bölüm.", "Her adım taban durumuna doğru ilerlemelidir.", "return n + sum_to(n - 1)"),
        ("Çağrı yığını", "Etkin fonksiyon çağrılarını, yerel değerleri ve dönüş noktalarını tutan çalışma zamanı yapısı.", "Derin çağrılar dönene dek önceki çağrılar yığında bekler.", "sum_to(3) → sum_to(2) → sum_to(1)"),
    ],
    "ru": [
        ("Базовый случай", "Условие, останавливающее рекурсивные вызовы и возвращающее известный результат.", "Без достижимой базы вызовы продолжаются до предела рекурсии.", "if n == 0: return 0"),
        ("Рекурсивный шаг", "Часть функции, которая уменьшает задачу и вызывает себя снова.", "Каждый шаг должен приближать к базовому случаю.", "return n + sum_to(n - 1)"),
        ("Стек вызовов", "Структура времени выполнения, хранящая активные вызовы, локальные значения и точки возврата.", "Предыдущие вызовы ждут в стеке, пока завершатся более глубокие.", "sum_to(3) → sum_to(2) → sum_to(1)"),
    ],
}


def s_text(value, **extra):
    return {"type": "text", "text": value, **extra}


def heading(value):
    return s_text(value + "\n", bold=True)


def detail(title, value):
    return {"type": "detail", "title": title, "text": value}


def code(language, value):
    return {"type": "code", "language": language, "code": value, "showCopyButton": language != "text"}


def old_story_image(data):
    return next(
        (
            span
            for span in data.get("spans", [])
            if span.get("type") == "image" and "course_story" in span.get("path", "")
        ),
        None,
    )


for locale in LOCALES:
    r = RUST[locale]
    rust_path = ROOT / "courses" / "rust" / locale / "topics" / "006_rust_borrow.json"
    rust_data = json.loads(rust_path.read_text(encoding="utf-8"))
    rust_spans = [
        heading({"en": "Lesson scene", "az": "Dərs səhnəsi", "tr": "Ders sahnesi", "ru": "Ситуация"}[locale]),
        s_text(r["scene"] + "\n\n"),
        detail({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], r["model"]),
        s_text("\n"),
        heading({"en": "Stage 1: see the compiler error", "az": "Mərhələ 1: kompilyator xətasını gör", "tr": "Aşama 1: derleyici hatasını gör", "ru": "Этап 1: изучи ошибку компилятора"}[locale]),
        code("rust", 'fn main() {\n    let name = String::from("router: ready");\n    let view = &name[..];\n    drop(name); // borrow is still used below\n    println!("{view}");\n}'),
        s_text(r["error"] + "\n\n"),
        heading({"en": "Stage 2: borrow instead of moving", "az": "Mərhələ 2: köçürmək əvəzinə borc al", "tr": "Aşama 2: taşımak yerine ödünç al", "ru": "Этап 2: заимствуй вместо перемещения"}[locale]),
        code("rust", 'fn byte_len(text: &str) -> usize {\n    text.len()\n}\n\nfn main() {\n    let name = String::from("router: ready");\n    let size = byte_len(&name);\n    println!("{name}: {size} bytes");\n}'),
        s_text(r["fixed"] + "\n\n"),
        code("rust", "fn first<'a>(left: &'a str, _right: &str) -> &'a str {\n    left\n}\n\nfn main() {\n    println!(\"{}\", first(\"valid\", \"also valid\"));\n}"),
        detail({"en": "Lifetime relationship", "az": "Ömür əlaqəsi", "tr": "Ömür ilişkisi", "ru": "Связь сроков жизни"}[locale], r["lifetime"]),
        detail({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], r["edge"]),
        {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": r["activity"]},
        {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": r["edge"]},
        {"type": "diagram", "id": "rust_borrow_model_" + locale, "caption": r["diagram"], "alt": r["diagram"]},
        heading({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
        s_text("\n".join(f"{i}. {rule}" for i, rule in enumerate(r["rules"], 1)) + "\n"),
    ]
    image = old_story_image(rust_data)
    if image:
        rust_spans.append(image)
    rust_data["spans"] = rust_spans
    rust_data["firstUseTerms"] = []
    rust_data["estimatedMinutes"] = 20
    rust_path.write_text(json.dumps(rust_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    p = PYTHON[locale]
    py_path = ROOT / "courses" / "python" / locale / "topics" / "041_py_recursion.json"
    py_data = json.loads(py_path.read_text(encoding="utf-8"))
    py_spans = [
        heading({"en": "Scene: a nested-folder report", "az": "Səhnə: iç-içə qovluqlar hesabatı", "tr": "Sahne: iç içe klasör raporu", "ru": "Ситуация: отчёт по вложенным папкам"}[locale]),
        s_text(p["scene"] + "\n\n"),
        detail({"en": "Mental model: calls wait on a stack", "az": "Zehni model: çağırışlar stekdə gözləyir", "tr": "Zihinsel model: çağrılar yığında bekler", "ru": "Модель: вызовы ждут в стеке"}[locale], p["model"]),
        s_text("\n"),
        heading({"en": "Stage 1: a call with no exit", "az": "Mərhələ 1: çıxışı olmayan çağırış", "tr": "Aşama 1: bitişi olmayan çağrı", "ru": "Этап 1: вызов без выхода"}[locale]),
        code("python", "def sum_to(n):\n    return n + sum_to(n - 1)\n\n# Calling sum_to(3) never reaches a stopping case."),
        s_text(p["error"] + "\n\n"),
        heading({"en": "Stage 2: base case plus progress", "az": "Mərhələ 2: baza halı və irəliləyiş", "tr": "Aşama 2: taban durumu ve ilerleme", "ru": "Этап 2: базовый случай и продвижение"}[locale]),
        code("python", 'def sum_to(n):\n    if n < 0:\n        raise ValueError("n must be non-negative")\n    if n == 0:              # base case\n        return 0\n    return n + sum_to(n - 1)  # recursive step\n\nprint(sum_to(4))  # 10'),
        s_text(p["trace"] + "\n\n"),
        detail({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], p["edge"]),
        {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": p["activity"]},
        {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": p["edge"]},
        {"type": "diagram", "id": "python_recursion_stack_" + locale, "caption": p["diagram"], "alt": p["diagram"]},
        heading({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
        s_text("\n".join(f"{i}. {rule}" for i, rule in enumerate(p["rules"], 1)) + "\n"),
    ]
    image = old_story_image(py_data)
    if image:
        py_spans.append(image)
    py_spans.extend([
        heading({"en": "Key terms and commands first introduced in this lesson", "az": "İlk dəfə keçən termin və əmrlər", "tr": "İlk kez geçen terim ve komutlar", "ru": "Впервые встречающиеся термины и команды"}[locale]),
        s_text("\n".join(p["terms"]) + "\n"),
    ])
    py_data["spans"] = py_spans
    py_data["firstUseTerms"] = ["python-base-case", "python-recursive-step", "python-call-stack"]
    py_data["estimatedMinutes"] = 16
    py_path.write_text(json.dumps(py_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    glossary_path = ROOT / "courses" / "python" / locale / "dictionary.json"
    glossary = json.loads(glossary_path.read_text(encoding="utf-8"))
    entries = [entry for section in glossary.get("sections", []) for entry in section.get("entries", [])]
    known = {entry.get("term", "").casefold() for entry in entries}
    section = next((item for item in glossary.get("sections", []) if item.get("id") == "course-glossary"), glossary["sections"][0])
    for term, short, detail_text, example in PYTHON_GLOSSARY[locale]:
        if term.casefold() not in known:
            section.setdefault("entries", []).append({
                "term": term,
                "kind": "technical term",
                "short": short,
                "detail": detail_text,
                "example": example,
            })
            known.add(term.casefold())
    glossary_path.write_text(json.dumps(glossary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print("Rewrote adjacent Rust borrowing and Python recursion lessons in AZ/TR/EN/RU.")
