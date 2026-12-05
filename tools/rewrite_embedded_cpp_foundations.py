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

LESSONS = {
    "cpp_integer_types": {
        "az": {
            "title": "Tam ədədlər: byte, int və sabit enli tiplər",
            "scene": "Sensor paketi bəzən 255 bayta çatır, amma növbəti bayt əlavə ediləndə ölçü gözlənilmədən sıfırlanır. Problemin səbəbi dəyişənin adı deyil, onun neçə bit saxlaması və həmin diapazon dolanda nə baş verməsidir.",
            "model": "Tam ədəd tipini sabit sayda xanadan ibarət sayğac kimi düşün. `uint8_t` səkkiz bitdir və 0–255 aralığını saxlayır; artırıldıqda 255-dən sonra modul 256 ilə 0-a qayıdır. `int`-in dəqiq eni lövhənin alət zəncirindən asılıdır. `size_t` obyekt ölçüsü və massiv indeksləri üçündür.",
            "step1": "Kiçik 8-bit sayğacda wraparound-u gör. Bu, dilin müəyyən etdiyi unsigned davranışdır, yaddaş xətası deyil; lakin 255-in üzərinə gələn baytları saymaq üçün bu tip uyğun olmaya bilər.",
            "step2": "Sayğac diapazonunu böyütmək üçün uyğun enli `uint16_t` seç və daşmanı yoxla. Massivin element sayını `size_t` ilə saxla, çünki o, həmin platformada obyekt ölçülərini ifadə etmək üçün nəzərdə tutulub.",
            "edge": "Sərhəd dəyərini yoxlamadan signed ədədi unsigned tipə çevirmək mənfi dəyəri böyük müsbət rəqəmə çevirə bilər. Dəqiq enli `uintN_t` tipi platformada mövcud olmadıqda həmin tipi kitabxana təqdim etmir; alət zəncirini və datasheet-i yoxla.",
            "activity": "`uint8_t` dəyişəni 250-dən başlayır və səkkiz dəfə artırılır. Son qiymət nə olacaq? Cavabı 0–255 diapazonuna görə hesabla.",
            "rules": ["Protokol sahəsinə lazım olan minimum eni seç.", "`int`-in bütün lövhələrdə eyni olduğunu fərz etmə.", "Massiv ölçüsü və indeks üçün `size_t` istifadə et.", "Unsigned diapazon dolanda wraparound-u və signed çevirmələri nəzərə al."],
            "diagram": "uint8_t: 0 … 255 → +1 → 0; daha böyük sayğac: uint16_t; massiv ölçüsü/indeksi: size_t.",
            "code1": "#include <stdint.h>\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint8_t packetLength = 255;\\n  ++packetLength;\\n  Serial.println(packetLength); // 0: səkkiz bitlik wraparound\\n}\\n\\nvoid loop() {}",
            "code2": "#include <stdint.h>\\n#include <stddef.h>\\n\\nconst uint8_t payload[] = {0x10, 0x20, 0x30};\\nconst size_t payloadSize = sizeof(payload) / sizeof(payload[0]);\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint16_t received = 255;\\n  if (received < UINT16_MAX) {\\n    ++received;\\n  }\\n  for (size_t i = 0; i < payloadSize; ++i) {\\n    Serial.println(payload[i]);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Sabit enli tam ədəd tipi", "Bit eni standartla dəqiq müəyyən edilən tam ədəd tipi, məsələn uint8_t və uint32_t.", "Protokol sahələrinin platformalar arasında eyni enli olmasına kömək edir.", "uint8_t payloadByte = 42;"),
                ("Unsigned wraparound", "Unsigned tam ədəd maksimum qiyməti keçəndə sıfırdan davam edən modul arifmetikası.", "uint8_t üçün 255-dən bir sonrakı qiymət 0 olur.", "255 + 1 → 0 (uint8_t)"),
                ("size_t", "Obyekt ölçüsünü və massiv indeksini ifadə edən platforma tipidir.", "Massivin uzunluğu və dövr indeksləri üçün signed int-dən daha uyğun seçimdir.", "for (size_t i = 0; i < count; ++i)"),
            ],
        },
        "tr": {
            "title": "Tamsayı türleri: byte, int ve sabit genişlikli türler",
            "scene": "Bir sensör paketi 255 bayta ulaşıyor; bir bayt daha eklendiğinde sayaç beklenmedik biçimde sıfırlanıyor. Sorun değişkenin adı değil, kaç bit tuttuğu ve aralık dolduğunda ne olduğudur.",
            "model": "Tamsayı türünü sabit sayıda gözü olan bir sayaç gibi düşün. `uint8_t` sekiz bittir ve 0–255 aralığını tutar; 255’ten sonra artırılırsa mod 256 ile 0’a döner. `int` genişliği kartın araç zincirine bağlıdır. `size_t`, nesne boyutları ve dizi indeksleri içindir.",
            "step1": "8 bitlik küçük sayaçta wraparound davranışını gör. Bu, dilin tanımladığı unsigned davranıştır; bellek hatası değildir. Ancak 255’in ötesindeki baytları saymak için bu tür uygun olmayabilir.",
            "step2": "Daha geniş sayaç için uygun bir `uint16_t` seç ve taşmayı denetle. Dizi eleman sayısını `size_t` ile tut; bu tür platformda nesne boyutlarını ifade etmeye yöneliktir.",
            "edge": "Sınır denetimi yapmadan signed bir değeri unsigned türe çevirmek, negatif sayıyı büyük pozitif değere dönüştürebilir. Kesin genişlikli `uintN_t` türü her platformda bulunmayabilir; araç zincirini ve kart belgelerini denetle.",
            "activity": "`uint8_t` değişkeni 250’den başlıyor ve sekiz kez artırılıyor. Son değeri ne olur? 0–255 aralığını kullanarak hesapla.",
            "rules": ["Protokol alanı için gereken en küçük genişliği seç.", "`int` türünün her kartta aynı genişlikte olduğunu varsayma.", "Dizi boyutu ve indeksleri için `size_t` kullan.", "Unsigned taşmasını ve signed dönüşümlerini hesaba kat."],
            "diagram": "uint8_t: 0 … 255 → +1 → 0; daha büyük sayaç: uint16_t; dizi boyutu/indeksi: size_t.",
            "code1": "#include <stdint.h>\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint8_t packetLength = 255;\\n  ++packetLength;\\n  Serial.println(packetLength); // 0: sekiz bitlik wraparound\\n}\\n\\nvoid loop() {}",
            "code2": "#include <stdint.h>\\n#include <stddef.h>\\n\\nconst uint8_t payload[] = {0x10, 0x20, 0x30};\\nconst size_t payloadSize = sizeof(payload) / sizeof(payload[0]);\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint16_t received = 255;\\n  if (received < UINT16_MAX) {\\n    ++received;\\n  }\\n  for (size_t i = 0; i < payloadSize; ++i) {\\n    Serial.println(payload[i]);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Sabit genişlikli tamsayı türü", "Bit genişliği standartta kesin olarak belirtilen tamsayı türü; örneğin uint8_t ve uint32_t.", "Protokol alanlarının farklı platformlarda aynı genişlikte olmasına yardım eder.", "uint8_t payloadByte = 42;"),
                ("Unsigned wraparound", "Unsigned tamsayı en büyük değerini aşınca sıfırdan devam eden modüler aritmetik.", "uint8_t için 255’ten sonraki değer 0 olur.", "255 + 1 → 0 (uint8_t)"),
                ("size_t", "Nesne boyutunu ve dizi indeksini temsil eden platform türü.", "Dizi uzunluğu ve döngü indeksleri için signed int’ten daha uygun seçimdir.", "for (size_t i = 0; i < count; ++i)"),
            ],
        },
        "en": {
            "title": "Integer types: byte, int, and fixed-width types",
            "scene": "A sensor packet reaches 255 bytes, but adding one more byte makes its counter unexpectedly return to zero. The cause is not the variable's name; it is how many bits it stores and what happens at the limit.",
            "model": "Treat an integer type as a counter with a fixed number of slots. `uint8_t` has eight bits and represents 0–255; incrementing past 255 wraps modulo 256 to zero. The exact width of `int` depends on the board's toolchain. `size_t` is intended for object sizes and array indexes.",
            "step1": "Observe wraparound with a small 8-bit counter. This is defined unsigned arithmetic, not memory corruption, but the type may be too small for counting bytes beyond 255.",
            "step2": "Choose a wider `uint16_t` when the required range is larger, and check before incrementing at the limit. Keep an array's element count in `size_t`, which is designed to represent object sizes on that platform.",
            "edge": "Converting a signed value to an unsigned type without checking its range can turn a negative number into a large positive value. An exact-width `uintN_t` type is available only when the platform provides it; check the toolchain and board documentation.",
            "activity": "A `uint8_t` starts at 250 and is incremented eight times. What value remains? Work it out within the 0–255 range.",
            "rules": ["Choose the smallest width that safely holds a protocol field.", "Do not assume `int` has the same width on every board.", "Use `size_t` for array sizes and indexes.", "Account for unsigned wraparound and signed conversions."],
            "diagram": "uint8_t: 0 … 255 → +1 → 0; wider counter: uint16_t; array size/index: size_t.",
            "code1": "#include <stdint.h>\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint8_t packetLength = 255;\\n  ++packetLength;\\n  Serial.println(packetLength); // 0: eight-bit wraparound\\n}\\n\\nvoid loop() {}",
            "code2": "#include <stdint.h>\\n#include <stddef.h>\\n\\nconst uint8_t payload[] = {0x10, 0x20, 0x30};\\nconst size_t payloadSize = sizeof(payload) / sizeof(payload[0]);\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint16_t received = 255;\\n  if (received < UINT16_MAX) {\\n    ++received;\\n  }\\n  for (size_t i = 0; i < payloadSize; ++i) {\\n    Serial.println(payload[i]);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Fixed-width integer type", "An integer type whose bit width is specified exactly, such as uint8_t or uint32_t.", "It helps keep protocol fields the same width across platforms.", "uint8_t payloadByte = 42;"),
                ("Unsigned wraparound", "Modulo arithmetic where an unsigned integer continues at zero after its maximum value.", "For uint8_t, the value after 255 is 0.", "255 + 1 → 0 (uint8_t)"),
                ("size_t", "A platform type intended to represent object sizes and array indexes.", "It is a suitable choice for array lengths and loop indexes.", "for (size_t i = 0; i < count; ++i)"),
            ],
        },
        "ru": {
            "title": "Целочисленные типы: byte, int и типы фиксированной ширины",
            "scene": "Пакет датчика достигает 255 байт, но при добавлении следующего байта счётчик неожиданно становится равен нулю. Причина не в имени переменной, а в количестве её битов и поведении на границе диапазона.",
            "model": "Представь целочисленный тип счётчиком с фиксированным числом разрядов. `uint8_t` содержит восемь бит и хранит 0–255; после 255 значение переходит по модулю 256 к нулю. Точная ширина `int` зависит от целевой платы и toolchain. `size_t` предназначен для размеров объектов и индексов массивов.",
            "step1": "Посмотри на wraparound небольшого 8-битного счётчика. Это определённая модульная арифметика unsigned, а не повреждение памяти, но тип может быть слишком узким для подсчёта более 255 байт.",
            "step2": "Для большего диапазона выбери `uint16_t` и проверяй предел перед увеличением. Число элементов массива храни в `size_t`: этот тип предназначен для размеров объектов на данной платформе.",
            "edge": "Преобразование signed-значения в unsigned без проверки диапазона может превратить отрицательное число в большое положительное. Тип `uintN_t` существует только если платформа его предоставляет; проверь toolchain и документацию платы.",
            "activity": "`uint8_t` начинается со значения 250 и увеличивается восемь раз. Какое значение останется? Рассчитай в диапазоне 0–255.",
            "rules": ["Выбирай минимальную ширину, вмещающую поле протокола.", "Не считай, что `int` имеет одинаковую ширину на всех платах.", "Используй `size_t` для размеров и индексов массивов.", "Учитывай wraparound unsigned и преобразования signed-значений."],
            "diagram": "uint8_t: 0 … 255 → +1 → 0; более широкий счётчик: uint16_t; размер/индекс массива: size_t.",
            "code1": "#include <stdint.h>\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint8_t packetLength = 255;\\n  ++packetLength;\\n  Serial.println(packetLength); // 0: переполнение восьмибитного типа\\n}\\n\\nvoid loop() {}",
            "code2": "#include <stdint.h>\\n#include <stddef.h>\\n\\nconst uint8_t payload[] = {0x10, 0x20, 0x30};\\nconst size_t payloadSize = sizeof(payload) / sizeof(payload[0]);\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  uint16_t received = 255;\\n  if (received < UINT16_MAX) {\\n    ++received;\\n  }\\n  for (size_t i = 0; i < payloadSize; ++i) {\\n    Serial.println(payload[i]);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Целочисленный тип фиксированной ширины", "Тип целого числа с точно заданной шириной в битах, например uint8_t или uint32_t.", "Он помогает сохранять одинаковую ширину полей протокола на разных платформах.", "uint8_t payloadByte = 42;"),
                ("Unsigned wraparound", "Модульная арифметика, при которой unsigned-число после максимума продолжается с нуля.", "Для uint8_t после 255 следует 0.", "255 + 1 → 0 (uint8_t)"),
                ("size_t", "Тип платформы для представления размеров объектов и индексов массивов.", "Подходит для длины массива и индексов циклов.", "for (size_t i = 0; i < count; ++i)"),
            ],
        },
    },
    "cpp_volatile_interrupt": {
        "az": {
            "title": "volatile və interrupt: görünürlük atomiklik deyil",
            "scene": "Encoder impulslarını sayan ISR hər impulsda sayğacı artırır, əsas dövr isə onu ekrana yazır. Dəyişənin dəyişdiyini kompilyatora bildirmək lazımdır, amma 8-bit mikrokontrollerdə çoxbaytlı qiymət oxunarkən ISR araya girə bilər.",
            "model": "`volatile` kompilyatora dəyişənin gözlənilmədən dəyişə biləcəyini bildirir və yaddaşdan yenidən oxumağı tələb edir. Bu, oxu-yazı ardıcıllığını bölünməz etmir. Məsələn, 32-bit sayğac 8-bit MCU-da bir neçə əməliyyatla oxuna bilər; interrupt ortada baş verərsə qarışıq snapshot alınar.",
            "step1": "Sadə kodda sayğac `volatile` elan edilib, lakin əsas dövr onu qorumasız oxuyur. `volatile` kompilyatorun köhnə dəyəri keşləməsinin qarşısını alır, lakin çoxbaytlı oxunuşun yarıda dəyişməyəcəyinə zəmanət vermir.",
            "step2": "Klassik AVR Arduino lövhəsində dəyəri qısa `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)` daxilində götür. Bu üsul həmin AVR mühitinə aiddir; ESP32 və başqa RTOS/multicore hədəflərində uyğun kritik bölmə, atomik tip və ya növbə API-sindən istifadə et.",
            "edge": "ISR daxilində Serial yazma, gecikmə və yaddaş ayırma kimi uzanan işi görmə. `volatile` `std::atomic` ilə eyni deyil; multithread və multicore sinxronizasiyasını avtomatik təmin etmir.",
            "activity": "32-bit sayğacın aşağı baytları oxunduqdan sonra ISR sayğacı artırırsa, əsas dövr hansı uyğunsuz dəyəri görə bilər? Niyə sadəcə `volatile` bunu önləmir?",
            "rules": ["ISR ilə ortaq dəyişəni lazım olduqda `volatile` elan et.", "`volatile`-i atomiklik və ya mutex kimi qəbul etmə.", "Çoxbaytlı oxu-yazını hədəf platformanın qoruma vasitəsi ilə qoru.", "ISR-ni qısa saxla və işi əsas dövrə və ya tapşırığa ötür."],
            "diagram": "ISR dəyişəni yeniləyir → volatile kompilyatora görünürlük verir → qısa atomik snapshot → əsas dövr təhlükəsiz emal edir.",
            "code1": "volatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  const uint32_t snapshot = pulseCount; // 8-bit MCU-da yarımçıq oxuna bilər\\n  Serial.println(snapshot);\\n}",
            "code2": "#include <util/atomic.h> // yalnız klassik AVR Arduino\\n\\nvolatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  uint32_t snapshot;\\n  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {\\n    snapshot = pulseCount;\\n  }\\n  Serial.println(snapshot);\\n}",
            "terms": [
                ("ISR (interrupt service routine)", "Hardware interrupt baş verəndə çağırılan qısa funksiya.", "Encoder impulsu gəldikdə sayğacı artırır; uzun iş əsas dövrə saxlanılır.", "void onPulse() { ++pulseCount; }"),
                ("volatile", "Dəyəri proqram axınından kənar dəyişə bilən obyekt üçün kompilyator kvalifikatoru.", "ISR ilə paylaşılan dəyişənin hər istifadədə yenidən oxunmasını təmin edir, atomiklik vermir.", "volatile uint32_t pulseCount;"),
                ("Atomik bölmə", "Paylaşılan məlumatın oxu/yazısını interrupt ilə yarıda kəsilməyən qısa kritik sahə.", "AVR nümunəsində çoxbaytlı sayğacın ardıcıl snapshot-ını qoruyur.", "ATOMIC_BLOCK(ATOMIC_RESTORESTATE)"),
            ],
        },
        "tr": {
            "title": "volatile ve interrupt: görünürlük atomiklik değildir",
            "scene": "Encoder darbelerini sayan ISR her darbede sayacı artırırken ana döngü değeri ekrana yazıyor. Derleyiciye değerin değişebileceğini bildirmek gerekir; ancak 8 bitlik bir mikrodenetleyicide çok baytlı okuma sırasında ISR araya girebilir.",
            "model": "`volatile`, derleyiciye değerin beklenmedik biçimde değişebileceğini söyler ve bellekten yeniden okunmasını sağlar. Okuma-yazma işlemini bölünmez yapmaz. Örneğin 32 bitlik sayaç 8 bitlik MCU’da birkaç işlemle okunur; arada interrupt olursa tutarsız bir görüntü alınabilir.",
            "step1": "Basit örnekte sayaç `volatile` ilan edilir ama ana döngü onu korumasız okur. `volatile` derleyicinin eski değeri önbellekte tutmasını engeller; çok baytlı okumanın ortasında değişmeyeceğini garanti etmez.",
            "step2": "Klasik AVR Arduino kartında değeri kısa bir `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)` içinde al. Bu yöntem AVR’ye özgüdür; ESP32 ve diğer RTOS/çok çekirdekli hedeflerde uygun kritik bölüm, atomik tür veya kuyruk API’si kullan.",
            "edge": "ISR içinde Serial yazma, gecikme veya bellek ayırma gibi uzun işler yapma. `volatile`, `std::atomic` ile aynı değildir; çoklu iş parçacığı ve çok çekirdek eşzamanlamasını sağlamaz.",
            "activity": "32 bit sayacın düşük baytları okunduktan sonra ISR sayacı artırırsa ana döngü nasıl tutarsız bir değer görebilir? Yalnızca `volatile` bunu neden önlemez?",
            "rules": ["ISR ile paylaşılan değer gerekiyorsa `volatile` kullan.", "`volatile` türünü atomiklik veya mutex sanma.", "Çok baytlı okumayı hedef platformun koruma yöntemiyle yap.", "ISR’yi kısa tut; işi ana döngüye veya göreve aktar."],
            "diagram": "ISR değeri günceller → volatile derleyiciye görünürlük sağlar → kısa atomik snapshot → ana döngü güvenle işler.",
            "code1": "volatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  const uint32_t snapshot = pulseCount; // 8 bit MCU'da bölünmüş okunabilir\\n  Serial.println(snapshot);\\n}",
            "code2": "#include <util/atomic.h> // yalnızca klasik AVR Arduino\\n\\nvolatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  uint32_t snapshot;\\n  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {\\n    snapshot = pulseCount;\\n  }\\n  Serial.println(snapshot);\\n}",
            "terms": [
                ("ISR (kesme servis yordamı)", "Donanım kesmesi oluştuğunda çağrılan kısa işlev.", "Encoder darbesinde sayacı artırır; uzun işlem ana döngüye bırakılır.", "void onPulse() { ++pulseCount; }"),
                ("volatile", "Değeri program akışının dışında değişebilen nesne için derleyici niteleyicisi.", "ISR ile paylaşılan değerin her kullanımda yeniden okunmasını sağlar, atomiklik sağlamaz.", "volatile uint32_t pulseCount;"),
                ("Atomik bölüm", "Paylaşılan verinin okuma/yazmasını interrupt ile yarıda kesilmeye karşı koruyan kısa kritik alan.", "AVR örneğinde çok baytlı sayacın tutarlı snapshot’ını alır.", "ATOMIC_BLOCK(ATOMIC_RESTORESTATE)"),
            ],
        },
        "en": {
            "title": "volatile and interrupts: visibility is not atomicity",
            "scene": "An ISR increments a pulse counter whenever an encoder fires, while the main loop displays it. The compiler must know the value can change unexpectedly, but on an 8-bit MCU an interrupt can arrive partway through a multi-byte read.",
            "model": "`volatile` tells the compiler that a value may change outside the visible program flow and requires fresh memory reads. It does not make a read-modify-write sequence indivisible. A 32-bit value on an 8-bit MCU can take several operations to read, so an interrupt may produce a torn snapshot.",
            "step1": "The simple example marks the counter `volatile`, yet the main loop reads it without protection. This prevents the compiler from reusing a stale cached value; it does not guarantee that a multi-byte read cannot be interrupted.",
            "step2": "On a classic AVR Arduino board, take the snapshot inside a short `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)`. This is AVR-specific; ESP32 and other RTOS or multicore targets need their own critical-section, atomic, or queue API.",
            "edge": "Do not perform long work such as Serial output, delays, or allocation inside an ISR. `volatile` is not `std::atomic` and does not provide thread or multicore synchronization.",
            "activity": "If an ISR increments a 32-bit counter after its low bytes have been read, what inconsistent value might the main loop observe? Why does `volatile` alone not prevent it?",
            "rules": ["Use `volatile` when an ISR-shared value must be reloaded.", "Do not treat `volatile` as atomicity or a mutex.", "Protect multi-byte snapshots with the target platform's mechanism.", "Keep ISRs short and defer work to the main loop or a task."],
            "diagram": "ISR updates the value → volatile makes reads visible → short atomic snapshot → main loop processes it safely.",
            "code1": "volatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  const uint32_t snapshot = pulseCount; // may tear on an 8-bit MCU\\n  Serial.println(snapshot);\\n}",
            "code2": "#include <util/atomic.h> // classic AVR Arduino only\\n\\nvolatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  uint32_t snapshot;\\n  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {\\n    snapshot = pulseCount;\\n  }\\n  Serial.println(snapshot);\\n}",
            "terms": [
                ("ISR (interrupt service routine)", "A short function called when a hardware interrupt occurs.", "It increments the encoder count; longer work is deferred to the main loop.", "void onPulse() { ++pulseCount; }"),
                ("volatile", "A compiler qualifier for an object that may change outside the visible program flow.", "It requires fresh reads of ISR-shared data but does not make them atomic.", "volatile uint32_t pulseCount;"),
                ("Atomic block", "A brief critical region that prevents an interrupt from splitting a shared-data access.", "The AVR example uses it to take a consistent multi-byte counter snapshot.", "ATOMIC_BLOCK(ATOMIC_RESTORESTATE)"),
            ],
        },
        "ru": {
            "title": "volatile и прерывания: видимость не означает атомарность",
            "scene": "ISR увеличивает счётчик импульсов при каждом событии энкодера, а основной цикл выводит его. Компилятор должен знать, что значение может меняться неожиданно, но на 8-битном MCU прерывание может возникнуть посреди чтения нескольких байтов.",
            "model": "`volatile` сообщает компилятору, что значение может меняться вне видимого потока программы, и требует заново читать память. Это не делает последовательность чтения и записи неделимой. Чтение 32-битного значения на 8-битном MCU состоит из нескольких операций, поэтому прерывание может дать смешанный snapshot.",
            "step1": "В простом примере счётчик объявлен `volatile`, но основной цикл читает его без защиты. Это мешает компилятору повторно использовать устаревшее значение, но не гарантирует, что многобайтовое чтение не будет прервано.",
            "step2": "На классической плате AVR Arduino получай snapshot внутри короткого `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)`. Это решение для AVR; на ESP32 и других RTOS или multicore-целях используй соответствующий API критической секции, атомарного типа или очереди.",
            "edge": "Не выполняй в ISR долгую работу: вывод Serial, задержки или выделение памяти. `volatile` не является `std::atomic` и не обеспечивает синхронизацию потоков или ядер.",
            "activity": "Если ISR увеличит 32-битный счётчик после чтения его младших байтов, какое несогласованное значение может увидеть основной цикл? Почему одного `volatile` недостаточно?",
            "rules": ["Используй `volatile`, если значение из ISR нужно перечитывать.", "Не считай `volatile` атомарностью или mutex.", "Защищай многобайтовый snapshot механизмом целевой платформы.", "Оставляй ISR короткой и переноси работу в основной цикл или задачу."],
            "diagram": "ISR меняет значение → volatile обеспечивает видимость → короткий атомарный snapshot → основной цикл безопасно обрабатывает данные.",
            "code1": "volatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  const uint32_t snapshot = pulseCount; // на 8-битном MCU чтение может разорваться\\n  Serial.println(snapshot);\\n}",
            "code2": "#include <util/atomic.h> // только классическая AVR Arduino\\n\\nvolatile uint32_t pulseCount = 0;\\n\\nvoid onPulse() {\\n  ++pulseCount;\\n}\\n\\nvoid loop() {\\n  uint32_t snapshot;\\n  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {\\n    snapshot = pulseCount;\\n  }\\n  Serial.println(snapshot);\\n}",
            "terms": [
                ("ISR (обработчик прерывания)", "Короткая функция, вызываемая при аппаратном прерывании.", "Увеличивает счётчик импульсов энкодера; длительная работа остаётся основному циклу.", "void onPulse() { ++pulseCount; }"),
                ("volatile", "Квалификатор компилятора для объекта, который может меняться вне видимого потока программы.", "Требует перечитывать данные ISR, но не гарантирует атомарность доступа.", "volatile uint32_t pulseCount;"),
                ("Атомарный блок", "Короткий критический участок, защищающий доступ к общим данным от прерывания.", "В примере AVR он обеспечивает согласованный многобайтовый snapshot счётчика.", "ATOMIC_BLOCK(ATOMIC_RESTORESTATE)"),
            ],
        },
    },
}

TITLES = {
    "az": {"cpp_integer_types": "Mərhələ 1: eni müşahidə et", "cpp_volatile_interrupt": "Mərhələ 1: qorunmayan oxunuş"},
    "tr": {"cpp_integer_types": "Aşama 1: genişliği gözle", "cpp_volatile_interrupt": "Aşama 1: korumasız okuma"},
    "en": {"cpp_integer_types": "Stage 1: observe the width", "cpp_volatile_interrupt": "Stage 1: read without protection"},
    "ru": {"cpp_integer_types": "Этап 1: проверь ширину", "cpp_volatile_interrupt": "Этап 1: чтение без защиты"},
}
STAGE2 = {
    "az": {"cpp_integer_types": "Mərhələ 2: diapazonu uyğunlaşdır", "cpp_volatile_interrupt": "Mərhələ 2: snapshot-ı qoru"},
    "tr": {"cpp_integer_types": "Aşama 2: aralığı eşleştir", "cpp_volatile_interrupt": "Aşama 2: snapshot’ı koru"},
    "en": {"cpp_integer_types": "Stage 2: match the range", "cpp_volatile_interrupt": "Stage 2: protect the snapshot"},
    "ru": {"cpp_integer_types": "Этап 2: выбери диапазон", "cpp_volatile_interrupt": "Этап 2: защити snapshot"},
}
SOURCES = {
    "cpp_integer_types": [
        "https://en.cppreference.com/w/cpp/types/integer.html",
        "https://en.cppreference.com/w/cpp/types/size_t.html",
        "https://docs.arduino.cc/language-reference/en/variables/data-types/byte/",
    ],
    "cpp_volatile_interrupt": [
        "https://docs.arduino.cc/language-reference/en/variables/variable-scope-qualifiers/volatile/",
        "https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/",
        "https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/freertos_idf.html",
    ],
}
TERMS = {
    "cpp_integer_types": ("embedded-fixed-width-integer", "embedded-unsigned-wraparound", "embedded-size-t"),
    "cpp_volatile_interrupt": ("embedded-isr", "embedded-volatile", "embedded-atomic-block"),
}
HEADINGS = {
    "az": {"scene": "Səhnə", "model": "Zehni model", "edge": "Sərhəd halı", "activity": "Özün yoxla", "warning": "Yayğın səhv", "rules": "Yadda saxla", "terms": "İlk dəfə keçən termin və əmrlər"},
    "tr": {"scene": "Sahne", "model": "Zihinsel model", "edge": "Sınır durumu", "activity": "Sen dene", "warning": "Yaygın hata", "rules": "Uygulanabilir kurallar", "terms": "İlk kez geçen terim ve komutlar"},
    "en": {"scene": "Scene", "model": "Mental model", "edge": "Edge case", "activity": "Try it", "warning": "Common mistake", "rules": "Rules to keep", "terms": "Key terms and commands first introduced in this lesson"},
    "ru": {"scene": "Ситуация", "model": "Ментальная модель", "edge": "Граничный случай", "activity": "Попробуй", "warning": "Частая ошибка", "rules": "Практические правила", "terms": "Впервые встречающиеся термины и команды"},
}
QUIZ_ADDITIONS = {
    "cpp_integer_types": {
        "az": [
            {"id": "q5", "prompt": "uint8_t dəyişəni 255 olduqdan sonra bir dəfə artırılsa hansı qiyməti saxlayar?", "options": ["255", "1", "0", "256"], "answer": "0", "explanation": "Səkkiz bitli unsigned tip 0–255 aralığını saxlayır və modul 256 ilə sarınır; 255-dən sonrakı qiymət 0-dır."},
            {"id": "q6", "prompt": "Massivin element sayını və indeksini hansı tip üçün nəzərdə tutublar?", "options": ["bool", "size_t", "uint8_t", "float"], "answer": "size_t", "explanation": "size_t platformada obyekt ölçülərini ifadə etmək üçün müəyyən edilir və massiv ölçüləri/indeksləri üçün uyğundur."},
        ],
        "tr": [
            {"id": "q5", "prompt": "uint8_t değişkeni 255 değerindeyken bir kez artırılırsa hangi değeri alır?", "options": ["255", "1", "0", "256"], "answer": "0", "explanation": "Sekiz bitlik unsigned tür 0–255 aralığını tutar ve mod 256 ile sarar; 255’ten sonraki değer 0’dır."},
            {"id": "q6", "prompt": "Bir dizinin eleman sayısı ve indeksi için hangi tür tasarlanmıştır?", "options": ["bool", "size_t", "uint8_t", "float"], "answer": "size_t", "explanation": "size_t platformdaki nesne boyutlarını temsil etmek için tanımlanır ve dizi boyutu/indeksi için uygundur."},
        ],
        "en": [
            {"id": "q5", "prompt": "What value does a `uint8_t` hold after it is incremented once from 255?", "options": ["255", "1", "0", "256"], "answer": "0", "explanation": "An eight-bit unsigned type represents 0–255 and wraps modulo 256, so the value after 255 is 0."},
            {"id": "q6", "prompt": "Which type is intended for an array's element count and index?", "options": ["bool", "size_t", "uint8_t", "float"], "answer": "size_t", "explanation": "`size_t` represents object sizes on the platform and is appropriate for array sizes and indexes."},
        ],
        "ru": [
            {"id": "q5", "prompt": "Какое значение получит uint8_t после увеличения с 255 на единицу?", "options": ["255", "1", "0", "256"], "answer": "0", "explanation": "Восьмибитный unsigned-тип хранит 0–255 и переходит по модулю 256, поэтому после 255 следует 0."},
            {"id": "q6", "prompt": "Какой тип предназначен для количества элементов и индекса массива?", "options": ["bool", "size_t", "uint8_t", "float"], "answer": "size_t", "explanation": "size_t представляет размеры объектов платформы и подходит для размеров и индексов массивов."},
        ],
    },
    "cpp_volatile_interrupt": {
        "az": [
            {"id": "q5", "prompt": "volatile kompilyatora hansı davranışı bildirir?", "options": ["Hər oxunuşda yaddaşdan yenidən oxumaq", "Oxu-yazını atomik etmək", "Mutex yaratmaq", "Interrupt-i söndürmək"], "answer": "Hər oxunuşda yaddaşdan yenidən oxumaq", "explanation": "volatile dəyərin kənardan dəyişə biləcəyini bildirir; atomiklik və sinxronizasiya təmin etmir."},
            {"id": "q6", "prompt": "8-bit MCU-da 32-bit ISR sayğacını əsas dövr necə etibarlı oxumalıdır?", "options": ["Yalnız volatile ilə", "Oxunuşu platformaya uyğun qısa kritik bölmədə qorumaqla", "Dəyişəni float etmək", "ISR daxilində Serial yazmaqla"], "answer": "Oxunuşu platformaya uyğun qısa kritik bölmədə qorumaqla", "explanation": "Oxu bir neçə maşın əməliyyatına bölünə bilər; hədəf platformanın atomik/critical-section vasitəsi ISR-in snapshot-ı yarıda dəyişməsinin qarşısını alır."},
        ],
        "tr": [
            {"id": "q5", "prompt": "volatile derleyiciye hangi davranışı bildirir?", "options": ["Her okumada bellekten yeniden okumayı", "Okuma-yazmayı atomik yapmayı", "Mutex oluşturmayı", "Interrupt’ı kapatmayı"], "answer": "Her okumada bellekten yeniden okumayı", "explanation": "volatile değerin dışarıdan değişebileceğini bildirir; atomiklik veya eşzamanlama sağlamaz."},
            {"id": "q6", "prompt": "8 bitlik MCU’da 32 bitlik ISR sayacı ana döngüde nasıl güvenilir okunur?", "options": ["Yalnızca volatile ile", "Okumayı platforma uygun kısa bir kritik bölümde koruyarak", "Türü float yaparak", "ISR içinde Serial yazarak"], "answer": "Okumayı platforma uygun kısa bir kritik bölümde koruyarak", "explanation": "Okuma birkaç makine işlemine bölünebilir; hedef platformun atomik/kritik bölüm aracı snapshot’ın ISR tarafından yarıda değiştirilmesini önler."},
        ],
        "en": [
            {"id": "q5", "prompt": "What does `volatile` require the compiler to do for an access?", "options": ["Reload the value from memory", "Make the read-modify-write atomic", "Create a mutex", "Disable interrupts"], "answer": "Reload the value from memory", "explanation": "`volatile` signals that the value may change externally; it does not provide atomicity or synchronization."},
            {"id": "q6", "prompt": "How should a main loop safely read a 32-bit ISR counter on an 8-bit MCU?", "options": ["Use only `volatile`", "Protect the snapshot with the target's short critical-section mechanism", "Change the type to `float`", "Write to Serial inside the ISR"], "answer": "Protect the snapshot with the target's short critical-section mechanism", "explanation": "The read can span multiple machine operations; the target's atomic or critical-section facility prevents the ISR from changing the snapshot partway through."},
        ],
        "ru": [
            {"id": "q5", "prompt": "Какое действие `volatile` требует от компилятора при чтении?", "options": ["Заново читать значение из памяти", "Сделать чтение-изменение-запись атомарным", "Создать mutex", "Отключить прерывания"], "answer": "Заново читать значение из памяти", "explanation": "`volatile` сообщает о возможном внешнем изменении значения, но не обеспечивает атомарность или синхронизацию."},
            {"id": "q6", "prompt": "Как основному циклу безопасно читать 32-битный счётчик ISR на 8-битном MCU?", "options": ["Использовать только `volatile`", "Защитить snapshot короткой критической секцией целевой платформы", "Заменить тип на `float`", "Выводить Serial внутри ISR"], "answer": "Защитить snapshot короткой критической секцией целевой платформы", "explanation": "Чтение может состоять из нескольких машинных операций; атомарный механизм платформы не даст ISR изменить snapshot посреди чтения."},
        ],
    },
}


def heading(text):
    return {"type": "text", "text": text + "\n", "bold": True}


def add_terms(locale, terms):
    path = ROOT / "courses" / "embedded" / locale / "dictionary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [entry for section in data.get("sections", []) for entry in section.get("entries", [])]
    known = {entry.get("term", "").casefold() for entry in entries}
    section = next((item for item in data.get("sections", []) if item.get("id") == "course-glossary"), data["sections"][0])
    for term, short, detail, example in terms:
        if term.casefold() not in known:
            section.setdefault("entries", []).append({
                "term": term, "kind": "technical term", "short": short,
                "detail": detail, "example": example,
            })
            known.add(term.casefold())
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def add_quizzes():
    for stem, translations in QUIZ_ADDITIONS.items():
        for locale in LOCALES:
            path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            existing = {question.get("id") for question in data.get("questions", [])}
            for question in translations[locale]:
                if question["id"] not in existing:
                    question["topicId"] = f"embedded_{stem}_{locale}"
                    question["type"] = "multiple_choice"
                    data.setdefault("questions", []).append(question)
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def rewrite():
    for stem, translations in LESSONS.items():
        for locale in LOCALES:
            content = translations[locale]
            path = ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            retained_images = [
                span for span in data.get("spans", [])
                if span.get("type") == "image" and "course_story" not in span.get("path", "")
            ]
            code1 = content["code1"].replace("\\n", "\n").replace(
                "Serial.println(packetLength);",
                "Serial.println(static_cast<unsigned int>(packetLength));",
            )
            code2 = content["code2"].replace("\\n", "\n")
            code2 = code2.replace(
                "Serial.println(payload[i]);",
                "Serial.println(static_cast<unsigned int>(payload[i]));",
            ).replace(
                "  }\n  for (size_t",
                "  }\n  Serial.println(received);\n  for (size_t",
            )
            if stem == "cpp_volatile_interrupt":
                code1 = code1.replace(
                    "\nvoid loop()",
                    "\nvoid setup() { Serial.begin(9600); }\n\nvoid loop()",
                )
                code2 = code2.replace(
                    "\nvoid loop()",
                    "\nvoid setup() {\n  Serial.begin(9600);\n"
                    "  attachInterrupt(digitalPinToInterrupt(2), onPulse, RISING);\n}\n\nvoid loop()",
                )
            terms_heading = HEADINGS[locale]["terms"]
            spans = [
                heading(f"{HEADINGS[locale]['scene']}: {content['title']}"),
                {"type": "text", "text": content["scene"] + "\n\n"},
                {"type": "detail", "title": HEADINGS[locale]["model"], "text": content["model"]},
                {"type": "diagram", "id": f"{stem}_mental_model_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
                heading(TITLES[locale][stem]),
                {"type": "code", "language": "cpp", "code": code1, "showCopyButton": True},
                {"type": "text", "text": content["step1"] + "\n\n"},
                heading(STAGE2[locale][stem]),
                {"type": "code", "language": "cpp", "code": code2, "showCopyButton": True},
                {"type": "text", "text": content["step2"] + "\n\n"},
                {"type": "detail", "title": HEADINGS[locale]["edge"], "text": content["edge"]},
                {"type": "tip", "title": HEADINGS[locale]["activity"], "text": content["activity"]},
                {"type": "warning", "title": HEADINGS[locale]["warning"], "text": content["edge"]},
                heading(HEADINGS[locale]["rules"]),
                {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"},
                *retained_images,
                heading(terms_heading),
                {"type": "text", "text": "\n".join(f"{term} — {short}" for term, short, _, _ in content["terms"]) + "\n"},
            ]
            data["title"] = content["title"]
            data["spans"] = spans
            data["sources"] = SOURCES[stem]
            data["firstUseTerms"] = list(TERMS[stem])
            data["estimatedMinutes"] = 16
            data["visual_description"] = content["diagram"]
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            sync_index_title(locale, stem, content["title"])
            add_terms(locale, content["terms"])
    add_quizzes()


if __name__ == "__main__":
    rewrite()
