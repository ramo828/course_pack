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
    "cpp_pointer_reference": {
        "az": {
            "title": "Göstərici və istinad: ünvan, dəyişdirmə və ömür",
            "scene": "Sensorun ölçməsini funksiya emal etməlidir. Dəyəri parametrə vermək nüsxə yarada bilər; göstərici və istinad isə mövcud obyektə çıxış verir, amma hər ikisinin ömrü və istifadə qaydası var.",
            "model": "Obyekt yaddaşda dəyəri saxlayır, göstərici həmin obyektin ünvanını saxlayır, istinad isə mövcud obyekt üçün başqa addır. `*p` ünvanın göstərdiyi dəyərə çatır. Göstərici boş ola və yenidən yönləndirilə bilər; istinad başlanğıcda bağlanır və adi istifadədə boş olmur.",
            "step1": "Dəyəri parametr kimi ötürəndə funksiya yerli nüsxə alır. `addOne(reading)` daxilində artım yalnız nüsxəni dəyişir, çağıranın ölçməsi olduğu kimi qalır.",
            "step2": "Dəyişdiriləcək obyekt üçün `int&` qəbul et; göstərici lazım olduqda ünvanı `&` ilə ötür və istifadə etməzdən əvvəl `nullptr`-i yoxla. İstinad nüsxəsiz dəyişdirməyə imkan verir, göstərici isə seçilən obyektin olmamasını ifadə edə bilər.",
            "edge": "Funksiyadan yerli dəyişənin ünvanını qaytarma: funksiya bitəndə həmin obyektin ömrü başa çatır və göstərici dangling olur. Göstəricinin null olmaması onun hədəfinin hələ sağ olduğunu sübut etmir.",
            "activity": "`addOne(int value)` funksiyasından sonra çağıranın `reading` dəyəri niyə dəyişmir? İmzanı bir simvolla necə düzəldərdin?",
            "rules": ["Dəyişən dəyəri parametrə verməyin nüsxə yaradıb-yaratmadığını yoxla.", "Mövcud məcburi obyekt üçün istinad istifadə et.", "Seçimli obyekt və ya yenidən yönləndirmə üçün göstərici istifadə et.", "Göstəricini yoxla və hədəf obyektin ömrü boyunca saxla."],
            "diagram": "reading adlı obyekt → yaddaş ünvanı; `int&` həmin obyekt üçün başqa addır; `int*` ünvanı saxlayır, `*p` dəyəri oxuyur.",
            "code1": "void addOne(int value) {\\n  ++value; // yalnız parametrin nüsxəsi artır\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  addOne(reading);\\n  Serial.println(reading); // 4\\n}\\n\\nvoid loop() {}",
            "code2": "void addOne(int& value) {\\n  ++value; // çağıranın obyektini dəyişir\\n}\\n\\nvoid logIfPresent(const int* value) {\\n  if (value != nullptr) {\\n    Serial.println(*value);\\n  }\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  int* current = &reading;\\n  addOne(reading);\\n  logIfPresent(current); // 5\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Göstərici (pointer)", "Obyektin və ya funksiyanın yaddaş ünvanını saxlayan dəyişən.", "Sensor dəyərinin ünvanını verə və seçimli obyekt üçün nullptr istifadə edə bilər.", "int* current = &reading;"),
                ("İstinad (reference)", "Mövcud obyektə bağlanan alternativ ad.", "Parametrdə int& nüsxəsiz dəyişdirməyə imkan verir.", "void addOne(int& value);"),
                ("Dereferensiya", "Göstəricinin saxladığı ünvandakı obyektə çıxış əməliyyatı.", "Göstərici yoxlandıqdan sonra `*value` dəyəri oxuyur.", "Serial.println(*value);"),
            ],
        },
        "tr": {
            "title": "İşaretçi ve başvuru: adres, değişiklik ve ömür",
            "scene": "Bir işlevin sensör ölçümünü işlemesi gerekiyor. Değeri parametre olarak vermek kopya oluşturabilir; işaretçi ve başvuru ise var olan nesneye erişir, ancak ikisinin de yaşam süresi ve kullanım kuralları vardır.",
            "model": "Nesne değeri bellekte tutar, işaretçi nesnenin adresini tutar, başvuru ise var olan nesne için başka bir addır. `*p` adresin gösterdiği değere erişir. İşaretçi boş olabilir ve yeniden yönlendirilebilir; başvuru başlangıçta bağlanır ve olağan kullanımda boş olmaz.",
            "step1": "Değeri parametre olarak geçirmek işleve yerel bir kopya verir. `addOne(reading)` içindeki artış yalnızca kopyayı değiştirir; çağıranın ölçümü aynı kalır.",
            "step2": "Değiştirilecek nesne için `int&` al; işaretçi gerekiyorsa adresi `&` ile geçir ve kullanmadan önce `nullptr` denetle. Başvuru kopyasız değişiklik sağlar, işaretçi ise seçili bir nesnenin bulunmamasını ifade edebilir.",
            "edge": "İşlevden yerel değişkenin adresini döndürme: işlev bitince nesnenin ömrü sona erer ve işaretçi dangling olur. İşaretçinin null olmaması hedefinin hâlâ yaşadığını kanıtlamaz.",
            "activity": "`addOne(int value)` çağrısından sonra çağıranın `reading` değeri neden değişmiyor? İmzayı tek karakterle nasıl düzeltirsin?",
            "rules": ["Değer parametresinin kopya oluşturup oluşturmadığını denetle.", "Var olması gereken nesneyi değiştirmek için başvuru kullan.", "Seçimli nesne veya yeniden yönlendirme için işaretçi kullan.", "İşaretçiyi denetle ve hedefin ömrü boyunca sakla."],
            "diagram": "reading nesnesi → bellek adresi; `int&` aynı nesnenin başka adıdır; `int*` adresi tutar, `*p` değeri okur.",
            "code1": "void addOne(int value) {\\n  ++value; // yalnızca parametre kopyası artar\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  addOne(reading);\\n  Serial.println(reading); // 4\\n}\\n\\nvoid loop() {}",
            "code2": "void addOne(int& value) {\\n  ++value; // çağıranın nesnesini değiştirir\\n}\\n\\nvoid logIfPresent(const int* value) {\\n  if (value != nullptr) {\\n    Serial.println(*value);\\n  }\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  int* current = &reading;\\n  addOne(reading);\\n  logIfPresent(current); // 5\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("İşaretçi (pointer)", "Bir nesnenin veya işlevin bellek adresini tutan değişken.", "Sensör değerinin adresini taşır; seçili nesne yoksa nullptr kullanılabilir.", "int* current = &reading;"),
                ("Başvuru (reference)", "Var olan bir nesneye bağlanan alternatif ad.", "Parametrede int& kullanmak, nesneyi kopyalamadan değiştirmeyi sağlar.", "void addOne(int& value);"),
                ("Dereference", "İşaretçinin tuttuğu adresteki nesneye erişme işlemi.", "İşaretçi denetlendikten sonra `*value` değeri okur.", "Serial.println(*value);"),
            ],
        },
        "en": {
            "title": "Pointers and references: address, mutation, and lifetime",
            "scene": "A function needs to process a sensor reading. Passing a value may create a copy; a pointer or reference provides access to an existing object, but each has lifetime and usage rules.",
            "model": "An object stores its value in memory, a pointer stores the object's address, and a reference is another name for an existing object. `*p` accesses the value at the address. A pointer can be null or reseated; a reference is bound at initialization and is not ordinarily nullable.",
            "step1": "Passing a value gives the function a local copy. The increment inside `addOne(reading)` changes only that copy, so the caller's reading remains unchanged.",
            "step2": "Take an `int&` when the required object should be modified; use a pointer when absence or reseating matters, pass its address with `&`, and check for `nullptr` before use. A reference avoids copying while a pointer can represent an optional object.",
            "edge": "Do not return the address of a local variable: its lifetime ends when the function returns, leaving a dangling pointer. A non-null pointer does not prove that its target is still alive.",
            "activity": "Why is the caller's `reading` unchanged after `addOne(int value)`? What single character in the function signature would let it modify the caller's object?",
            "rules": ["Check whether a by-value parameter copies the object.", "Use a reference to modify an object that must exist.", "Use a pointer when the object is optional or the address may change.", "Check pointers and keep them within the target object's lifetime."],
            "diagram": "object `reading` → memory address; `int&` is another name for that object; `int*` stores its address and `*p` reads its value.",
            "code1": "void addOne(int value) {\\n  ++value; // changes only the parameter copy\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  addOne(reading);\\n  Serial.println(reading); // 4\\n}\\n\\nvoid loop() {}",
            "code2": "void addOne(int& value) {\\n  ++value; // changes the caller's object\\n}\\n\\nvoid logIfPresent(const int* value) {\\n  if (value != nullptr) {\\n    Serial.println(*value);\\n  }\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  int* current = &reading;\\n  addOne(reading);\\n  logIfPresent(current); // 5\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Pointer", "A variable that stores the memory address of an object or function.", "It can carry a sensor value's address and use nullptr to represent no selected object.", "int* current = &reading;"),
                ("Reference", "An alternative name bound to an existing object.", "An int& parameter allows mutation without copying the object.", "void addOne(int& value);"),
                ("Dereference", "The operation that accesses the object at a pointer's stored address.", "After checking the pointer, `*value` reads the object.", "Serial.println(*value);"),
            ],
        },
        "ru": {
            "title": "Указатели и ссылки: адрес, изменение и время жизни",
            "scene": "Функции нужно обработать показание датчика. Передача значения может создать копию; указатель или ссылка дают доступ к существующему объекту, но у каждого способа есть правила времени жизни и использования.",
            "model": "Объект хранит значение в памяти, указатель хранит адрес объекта, а ссылка служит другим именем существующего объекта. `*p` обращается к значению по адресу. Указатель может быть пустым и перенаправляться; ссылка связывается при инициализации и обычно не бывает пустой.",
            "step1": "Передача значения даёт функции локальную копию. Увеличение внутри `addOne(reading)` меняет только копию, поэтому показание вызывающего кода остаётся прежним.",
            "step2": "Принимай `int&`, если существующий объект нужно изменить; используй указатель, если объект может отсутствовать или адрес может меняться, и проверяй `nullptr` перед доступом. Ссылка не копирует объект, указатель выражает необязательность.",
            "edge": "Не возвращай адрес локальной переменной: после выхода из функции её время жизни заканчивается, и указатель становится висячим. Ненулевой указатель не гарантирует, что объект-цель ещё существует.",
            "activity": "Почему значение `reading` у вызывающего кода не меняется после `addOne(int value)`? Какой один символ в сигнатуре позволит менять исходный объект?",
            "rules": ["Проверяй, создаёт ли параметр-значение копию объекта.", "Используй ссылку для изменения объекта, который обязательно существует.", "Используй указатель для необязательного объекта или смены адреса.", "Проверяй указатели и не выходи за время жизни объекта-цели."],
            "diagram": "объект `reading` → адрес памяти; `int&` — другое имя объекта; `int*` хранит адрес, а `*p` читает значение.",
            "code1": "void addOne(int value) {\\n  ++value; // меняется только копия параметра\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  addOne(reading);\\n  Serial.println(reading); // 4\\n}\\n\\nvoid loop() {}",
            "code2": "void addOne(int& value) {\\n  ++value; // меняется объект вызывающего кода\\n}\\n\\nvoid logIfPresent(const int* value) {\\n  if (value != nullptr) {\\n    Serial.println(*value);\\n  }\\n}\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  int reading = 4;\\n  int* current = &reading;\\n  addOne(reading);\\n  logIfPresent(current); // 5\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Указатель", "Переменная, хранящая адрес объекта или функции в памяти.", "Передаёт адрес показания датчика и может обозначать отсутствие выбранного объекта через nullptr.", "int* current = &reading;"),
                ("Ссылка", "Другое имя, связанное с существующим объектом.", "Параметр int& позволяет изменить объект без его копирования.", "void addOne(int& value);"),
                ("Разыменование", "Операция доступа к объекту по адресу, который хранит указатель.", "После проверки указателя выражение `*value` читает объект.", "Serial.println(*value);"),
            ],
        },
    },
    "cpp_const_pointer": {
        "az": {
            "title": "const və constexpr: dəyişməz çıxış və göstəricilər",
            "scene": "ADC-dən gələn ölçməni bir funksiya yalnız oxumalı, digər hissə isə onu kalibrasiya etməlidir. `const` hansı çıxış yolu ilə dəyişiklik qadağan olunduğunu bildirir; göstəricidə `const`-un yerini səhv oxumaq kodun niyyətini tərsinə çevirə bilər.",
            "model": "`const int* p` göstərici ilə dəyərin dəyişdirilməsini qadağan edir, amma `p` başqa ünvana yönələ bilər. `int* const p` ünvanı sabitləyir, hədəf obyekt const deyilsə dəyəri dəyişməyə imkan verir. `const int* const p` hər iki əməliyyatı məhdudlaşdırır. `constexpr` isə başlanğıc dəyərinin compile-time sabit ifadə olmasını tələb edir.",
            "step1": "`const int*`-ı oxu icazəsi olan, yazı icazəsi olmayan baxış kimi düşün. Bu, başqa qeyri-const göstəricinin obyektin dəyərini dəyişməsinə mane olmur; yalnız həmin çıxış yolundan yazmağı qadağan edir.",
            "step2": "Hər tipdə ulduzun sağ və solundakı `const`-u ayrıca oxu. Sensor dəyəri runtime-da dəyişirsə, onu `constexpr` elan etmə; `constexpr` yalnız compile-time sabit üçün uyğundur.",
            "edge": "Həqiqətən `const` elan edilmiş obyektə `const_cast` ilə yazmaq müəyyən edilməmiş davranış yaradır. Obyekt əvvəlcə dəyişən olubsa, const-qualified çıxışdan kənar dəyişiklik mümkündür; `const` özü yaddaşı read-only etmir.",
            "activity": "`const int* p` və `int* const q` üçün hansının ünvanını dəyişə, hansının hədəf dəyərini dəyişə bilərsən? Hər deklarasiyada ulduzun sağındakı hissəni oxu.",
            "rules": ["`const`-un `*`-ın hansı tərəfində olduğunu yoxla.", "Const göstərici ilə göstərici-const anlayışlarını ayır.", "Runtime sensor ölçməsini `constexpr` etmə.", "Həqiqətən const olan obyekti cast edib dəyişdirmə."],
            "diagram": "`const int* p`: ünvan dəyişə bilər, `*p` yazıla bilməz; `int* const q`: ünvan sabitdir, `*q` yazıla bilər; `constexpr`: compile-time dəyər.",
            "code1": "int reading = 512;\\nconst int* readOnlyValue = &reading;\\nint* const fixedAddress = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  reading = 600; // mümkündür: obyektin özü const deyil\\n  Serial.println(*readOnlyValue);\\n  *fixedAddress = 700;\\n  Serial.println(reading);\\n}\\n\\nvoid loop() {}",
            "code2": "constexpr uint8_t sampleCount = 4;\\nint reading = 512;\\nconst int* const fixedReadOnly = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  for (uint8_t i = 0; i < sampleCount; ++i) {\\n    Serial.println(*fixedReadOnly);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Göstərici-const", "Ünvanı dəyişdirilə bilməyən, lakin const olmayan hədəfə yazan göstərici.", "`int* const p`-də const ulduzdan sonra gəlir və göstəricini sabitləyir.", "int* const p = &reading;"),
                ("Const göstərici", "Const-qualified çıxış yolu ilə hədəf dəyərin dəyişdirilməsini qadağan edən göstərici.", "`const int* p` başqa ünvana yönələ bilər, amma `*p` dəyişdirilə bilməz.", "const int* p = &reading;"),
                ("constexpr", "Compile-time sabit ifadə ilə başlanmalı olan dəyişən və ya funksiya kvalifikatoru.", "Sabit nümunə sayını ölçmə dəyişənindən ayırır.", "constexpr uint8_t sampleCount = 4;"),
            ],
        },
        "tr": {
            "title": "const ve constexpr: değişmez erişim ve işaretçiler",
            "scene": "ADC’den gelen ölçümü bir işlev yalnızca okumalı, başka bir bölüm ise kalibre etmelidir. `const`, hangi erişim yolundan değişiklik yapılamayacağını söyler; işaretçide `const` konumunu yanlış okumak niyeti tersine çevirebilir.",
            "model": "`const int* p`, işaretçi üzerinden değeri değiştirmeyi engeller ama `p` başka bir adrese atanabilir. `int* const p` adresi sabitler; hedef nesne const değilse değer değiştirilebilir. `const int* const p` iki işlemi de kısıtlar. `constexpr`, başlangıç değerinin derleme zamanı sabit ifadesi olmasını ister.",
            "step1": "`const int*` türünü okuma izni olan, yazma izni olmayan bir görünüm gibi düşün. Bu, başka bir const olmayan işaretçinin nesneyi değiştirmesini engellemez; yalnızca o erişim yolundan yazmayı yasaklar.",
            "step2": "Her türde yıldızın sağındaki ve solundaki `const` sözcüğünü ayrı oku. Sensör değeri çalışma anında değişiyorsa onu `constexpr` yapma; `constexpr` derleme zamanı sabitleri içindir.",
            "edge": "Gerçekten `const` ilan edilmiş nesneye `const_cast` ile yazmak tanımsız davranış oluşturur. Nesne önce değişkense const erişimin dışında değiştirilebilir; `const` belleği kendiliğinden salt okunur yapmaz.",
            "activity": "`const int* p` ve `int* const q` için hangisinin adresini, hangisinin hedef değerini değiştirebilirsin? Her bildirimde yıldızın yanındaki `const` konumuna bak.",
            "rules": ["`const` sözcüğünün `*` işaretinin hangi tarafında olduğunu denetle.", "Const işaretçi ile işaretçi-const ayrımını yap.", "Çalışma anında değişen sensör ölçümünü `constexpr` yapma.", "Gerçekten const olan nesneyi cast edip değiştirme."],
            "diagram": "`const int* p`: adres değişebilir, `*p` yazılamaz; `int* const q`: adres sabit, `*q` yazılabilir; `constexpr`: derleme zamanı değeri.",
            "code1": "int reading = 512;\\nconst int* readOnlyValue = &reading;\\nint* const fixedAddress = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  reading = 600; // mümkün: nesnenin kendisi const değil\\n  Serial.println(*readOnlyValue);\\n  *fixedAddress = 700;\\n  Serial.println(reading);\\n}\\n\\nvoid loop() {}",
            "code2": "constexpr uint8_t sampleCount = 4;\\nint reading = 512;\\nconst int* const fixedReadOnly = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  for (uint8_t i = 0; i < sampleCount; ++i) {\\n    Serial.println(*fixedReadOnly);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("İşaretçi-const", "Adresi değiştirilemeyen, ancak const olmayan hedefe yazabilen işaretçi.", "`int* const p` bildiriminde const yıldızdan sonra gelir ve işaretçiyi sabitler.", "int* const p = &reading;"),
                ("Const işaretçi", "Const erişim yoluyla hedef değerin değiştirilmesini engelleyen işaretçi.", "`const int* p` başka adrese atanabilir ama `*p` değiştirilemez.", "const int* p = &reading;"),
                ("constexpr", "Derleme zamanı sabit ifadesiyle başlatılması gereken değişken veya işlev niteleyicisi.", "Sabit örnek sayısını çalışma anındaki ölçüm değerinden ayırır.", "constexpr uint8_t sampleCount = 4;"),
            ],
        },
        "en": {
            "title": "const and constexpr: read-only access and pointers",
            "scene": "One function should read an ADC measurement while another part calibrates it. `const` describes which access path cannot modify a value; misreading where `const` sits in a pointer declaration can reverse the intended rule.",
            "model": "`const int* p` prevents changing the value through the pointer, but `p` can point elsewhere. `int* const p` fixes the address while still allowing mutation if the target is not const. `const int* const p` restricts both. `constexpr` requires a compile-time constant-expression initializer.",
            "step1": "Think of `const int*` as a read-only view. It does not stop another non-const pointer from modifying the object; it only forbids writing through this access path.",
            "step2": "Read the `const` on each side of `*` separately. A sensor value that changes at runtime is not `constexpr`; reserve `constexpr` for values known at compile time.",
            "edge": "Writing through `const_cast` to an object that was actually declared const is undefined behavior. A mutable object can still change through another non-const path; `const` alone does not make its storage read-only.",
            "activity": "For `const int* p` and `int* const q`, which address can be changed and which pointed-to value can be changed? Locate `const` relative to the asterisk in each declaration.",
            "rules": ["Check which side of `*` contains `const`.", "Distinguish a const pointer from a pointer to const.", "Do not make a runtime sensor reading `constexpr`.", "Never cast away const and modify a truly const object."],
            "diagram": "`const int* p`: address may change, `*p` cannot; `int* const q`: address fixed, `*q` may change; `constexpr`: compile-time value.",
            "code1": "int reading = 512;\\nconst int* readOnlyValue = &reading;\\nint* const fixedAddress = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  reading = 600; // allowed: the object itself is not const\\n  Serial.println(*readOnlyValue);\\n  *fixedAddress = 700;\\n  Serial.println(reading);\\n}\\n\\nvoid loop() {}",
            "code2": "constexpr uint8_t sampleCount = 4;\\nint reading = 512;\\nconst int* const fixedReadOnly = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  for (uint8_t i = 0; i < sampleCount; ++i) {\\n    Serial.println(*fixedReadOnly);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Const pointer", "A pointer whose stored address cannot be changed, though its non-const target may be modified.", "In `int* const p`, const follows the asterisk and qualifies the pointer.", "int* const p = &reading;"),
                ("Pointer to const", "A pointer access path that cannot modify the pointed-to value.", "`const int* p` may be reseated but cannot write through `*p`.", "const int* p = &reading;"),
                ("constexpr", "A variable or function qualifier requiring a constant-expression initializer at compile time.", "It represents a fixed sample count, unlike a runtime measurement.", "constexpr uint8_t sampleCount = 4;"),
            ],
        },
        "ru": {
            "title": "const и constexpr: доступ только для чтения и указатели",
            "scene": "Одна функция должна только читать измерение ADC, а другая часть программы — калибровать его. `const` определяет, через какой путь доступа нельзя менять значение; неверное положение `const` в объявлении указателя меняет смысл ограничения.",
            "model": "`const int* p` запрещает менять значение через указатель, но `p` можно направить на другой адрес. `int* const p` фиксирует адрес, однако позволяет менять цель, если она не const. `const int* const p` ограничивает оба действия. `constexpr` требует инициализатор — константное выражение времени компиляции.",
            "step1": "Представь `const int*` доступом только для чтения. Это не мешает другому неконстантному указателю менять объект; запись запрещена только через данный путь доступа.",
            "step2": "Отдельно прочитай `const` слева и справа от `*`. Значение датчика, меняющееся во время работы, не должно быть `constexpr`; этот квалификатор предназначен для значений, известных при компиляции.",
            "edge": "Запись через `const_cast` в объект, изначально объявленный const, приводит к неопределённому поведению. Изменяемый объект может меняться через другой неконстантный путь; `const` сам по себе не делает память доступной только для чтения.",
            "activity": "Для `const int* p` и `int* const q` какой адрес можно менять, а какое целевое значение — записывать? Найди положение `const` относительно звёздочки.",
            "rules": ["Проверяй, с какой стороны `*` стоит `const`.", "Различай указатель const и указатель на const.", "Не объявляй runtime-измерение датчика как `constexpr`.", "Не снимай const и не изменяй действительно константный объект."],
            "diagram": "`const int* p`: адрес меняется, `*p` нельзя; `int* const q`: адрес постоянен, `*q` можно менять; `constexpr`: значение времени компиляции.",
            "code1": "int reading = 512;\\nconst int* readOnlyValue = &reading;\\nint* const fixedAddress = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  reading = 600; // разрешено: сам объект не const\\n  Serial.println(*readOnlyValue);\\n  *fixedAddress = 700;\\n  Serial.println(reading);\\n}\\n\\nvoid loop() {}",
            "code2": "constexpr uint8_t sampleCount = 4;\\nint reading = 512;\\nconst int* const fixedReadOnly = &reading;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  for (uint8_t i = 0; i < sampleCount; ++i) {\\n    Serial.println(*fixedReadOnly);\\n  }\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Константный указатель", "Указатель с неизменяемым адресом, который может менять неконстантную цель.", "В `int* const p` const стоит после звёздочки и ограничивает сам указатель.", "int* const p = &reading;"),
                ("Указатель на константу", "Путь доступа через указатель, запрещающий изменять целевое значение.", "`const int* p` можно перенаправить, но нельзя записывать через `*p`.", "const int* p = &reading;"),
                ("constexpr", "Квалификатор переменной или функции, требующий константного выражения при компиляции.", "Он обозначает фиксированное число выборок, а не runtime-измерение.", "constexpr uint8_t sampleCount = 4;"),
            ],
        },
    },
}

QUIZ_ADDITIONS = {
    "cpp_pointer_reference": {
        "az": [
            {"id": "q5", "prompt": "Hansı parametr mövcud int obyektini nüsxələmədən dəyişir və boş ola bilmir?", "options": ["int value", "int& value", "int* value", "const int value"], "answer": "int& value", "explanation": "İstinad mövcud obyektə bağlanır və nüsxə yaratmadan onun dəyərini dəyişməyə imkan verir."},
            {"id": "q6", "prompt": "Funksiya bitdikdən sonra yerli dəyişənin ünvanını istifadə edən göstərici hansı riski daşıyır?", "options": ["Yaddaş ünvanı avtomatik uzanır", "Göstərici dangling olur, çünki hədəfin ömrü bitib", "Göstərici istinada çevrilir", "Dəyər avtomatik sıfırlanır"], "answer": "Göstərici dangling olur, çünki hədəfin ömrü bitib", "explanation": "Yerli obyekt funksiya çıxanda məhv edilir; onun ünvanı artıq etibarlı hədəfə istinad etmir."},
        ],
        "tr": [
            {"id": "q5", "prompt": "Hangi parametre var olan int nesnesini kopyalamadan değiştirebilir ve boş olamaz?", "options": ["int value", "int& value", "int* value", "const int value"], "answer": "int& value", "explanation": "Başvuru var olan nesneye bağlanır ve kopya oluşturmadan değerini değiştirmeye izin verir."},
            {"id": "q6", "prompt": "Bir işlev döndükten sonra yerel değişkeninin adresini kullanan işaretçi hangi riski taşır?", "options": ["Bellek adresi otomatik uzar", "Hedefin ömrü bittiği için işaretçi dangling olur", "İşaretçi başvuruya dönüşür", "Değer otomatik sıfırlanır"], "answer": "Hedefin ömrü bittiği için işaretçi dangling olur", "explanation": "Yerel nesne işlevden çıkınca yok edilir; adresi artık geçerli bir hedefi göstermez."},
        ],
        "en": [
            {"id": "q5", "prompt": "Which parameter can modify an existing `int` without copying it and cannot be null?", "options": ["`int value`", "`int& value`", "`int* value`", "`const int value`"], "answer": "`int& value`", "explanation": "A reference binds to an existing object and allows mutation without making a copy."},
            {"id": "q6", "prompt": "What risk does a pointer carry if it uses a local variable's address after the function returns?", "options": ["The memory address grows automatically", "It dangles because the target's lifetime has ended", "It turns into a reference", "The value resets automatically"], "answer": "It dangles because the target's lifetime has ended", "explanation": "The local object is destroyed when the function returns, so its address no longer refers to a live target."},
        ],
        "ru": [
            {"id": "q5", "prompt": "Какой параметр меняет существующий объект int без копирования и не может быть пустым?", "options": ["int value", "int& value", "int* value", "const int value"], "answer": "int& value", "explanation": "Ссылка связывается с существующим объектом и позволяет менять его без создания копии."},
            {"id": "q6", "prompt": "Какой риск возникает, если указатель использует адрес локальной переменной после возврата из функции?", "options": ["Адрес памяти автоматически продлевается", "Указатель становится висячим, поскольку время жизни цели закончилось", "Указатель превращается в ссылку", "Значение автоматически обнуляется"], "answer": "Указатель становится висячим, поскольку время жизни цели закончилось", "explanation": "Локальный объект уничтожается при выходе из функции, поэтому его адрес больше не указывает на живую цель."},
        ],
    },
    "cpp_const_pointer": {
        "az": [
            {"id": "q5", "prompt": "const int* p elanında p və *p üçün hansı əməliyyat mümkündür?", "options": ["p dəyişdirilə bilməz, *p dəyişdirilə bilər", "p başqa ünvana yönələ bilər, *p isə p ilə dəyişdirilə bilməz", "heç biri dəyişdirilə bilməz", "hər ikisi yalnız compile-time dəyişir"], "answer": "p başqa ünvana yönələ bilər, *p isə p ilə dəyişdirilə bilməz", "explanation": "const int* hədəf dəyəri çıxış yolu ilə qoruyur, göstəricinin özünü isə sabit etmir."},
            {"id": "q6", "prompt": "Sensorun runtime-da dəyişən oxunuşunu niyə constexpr elan etmək olmaz?", "options": ["constexpr yalnız göstəricilərdə işləyir", "constexpr başlanğıc dəyərinin compile-time sabit ifadə olmasını tələb edir", "const və constexpr eynidir", "Sensor dəyəri yalnız int ola bilər"], "answer": "constexpr başlanğıc dəyərinin compile-time sabit ifadə olmasını tələb edir", "explanation": "Runtime ölçmə compile-time sabit deyil; constexpr isə başlanğıc ifadəsinin kompilyasiya vaxtında qiymətləndirilməsini tələb edir."},
        ],
        "tr": [
            {"id": "q5", "prompt": "const int* p bildiriminde p ve *p için hangi işlem yapılabilir?", "options": ["p değiştirilemez, *p değiştirilebilir", "p başka adrese atanabilir, *p ise p üzerinden değiştirilemez", "ikisi de değiştirilemez", "ikisi de yalnızca derleme zamanında değişir"], "answer": "p başka adrese atanabilir, *p ise p üzerinden değiştirilemez", "explanation": "const int* hedef değeri bu erişim yolundan korur ama işaretçinin kendisini sabitlemez."},
            {"id": "q6", "prompt": "Çalışma anında değişen sensör okuması neden constexpr olamaz?", "options": ["constexpr yalnızca işaretçilerde çalışır", "constexpr başlangıç değerinin derleme zamanı sabit ifadesi olmasını ister", "const ile constexpr aynıdır", "Sensör değeri yalnızca int olabilir"], "answer": "constexpr başlangıç değerinin derleme zamanı sabit ifadesi olmasını ister", "explanation": "Çalışma zamanı ölçümü derleme zamanı sabiti değildir; constexpr başlangıç ifadesinin derleme sırasında hesaplanmasını gerektirir."},
        ],
        "en": [
            {"id": "q5", "prompt": "For `const int* p`, which operation is allowed for `p` and `*p`?", "options": ["`p` cannot change, but `*p` can", "`p` may point elsewhere, but `*p` cannot be changed through `p`", "Neither can change", "Both change only at compile time"], "answer": "`p` may point elsewhere, but `*p` cannot be changed through `p`", "explanation": "`const int*` restricts modification of the target through that access path, not reassignment of the pointer."},
            {"id": "q6", "prompt": "Why cannot a sensor reading that changes at runtime be declared `constexpr`?", "options": ["`constexpr` works only with pointers", "`constexpr` requires a compile-time constant-expression initializer", "`const` and `constexpr` are identical", "A sensor value must have type `int`"], "answer": "`constexpr` requires a compile-time constant-expression initializer", "explanation": "A runtime measurement is not known at compile time, while `constexpr` requires its initializer to be evaluated as a constant expression."},
        ],
        "ru": [
            {"id": "q5", "prompt": "Какая операция разрешена для p и *p в объявлении const int* p?", "options": ["p менять нельзя, а *p можно", "p можно направить на другой адрес, но менять *p через p нельзя", "Нельзя менять ни то, ни другое", "Оба меняются только во время компиляции"], "answer": "p можно направить на другой адрес, но менять *p через p нельзя", "explanation": "const int* запрещает менять цель через данный путь доступа, но не запрещает переназначить сам указатель."},
            {"id": "q6", "prompt": "Почему измерение датчика, меняющееся во время работы, нельзя объявить constexpr?", "options": ["constexpr работает только с указателями", "constexpr требует инициализатор — константное выражение времени компиляции", "const и constexpr означают одно и то же", "Значение датчика обязано иметь тип int"], "answer": "constexpr требует инициализатор — константное выражение времени компиляции", "explanation": "Runtime-измерение неизвестно при компиляции, а constexpr требует вычислить инициализатор как константное выражение."},
        ],
    },
}

SOURCES = {
    "cpp_pointer_reference": [
        "https://en.cppreference.com/w/cpp/language/pointer.html",
        "https://en.cppreference.com/w/cpp/language/reference.html",
    ],
    "cpp_const_pointer": [
        "https://en.cppreference.com/w/cpp/language/cv.html",
        "https://en.cppreference.com/w/cpp/language/constexpr.html",
    ],
}
TERM_IDS = {
    "cpp_pointer_reference": ("embedded-pointer", "embedded-reference", "embedded-dereference"),
    "cpp_const_pointer": ("embedded-const-pointer", "embedded-pointer-to-const", "embedded-constexpr"),
}
HEADINGS = {
    "az": ("Səhnə", "Zehni model", "Mərhələ 1: dəyəri ötür", "Mərhələ 2: obyektə çıxış ver", "Sərhəd halı", "Özün yoxla", "Yayğın səhv", "Yadda saxla", "İlk dəfə keçən termin və əmrlər"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1: değeri aktar", "Aşama 2: nesneye erişim ver", "Sınır durumu", "Sen dene", "Yaygın hata", "Uygulanabilir kurallar", "İlk kez geçen terim ve komutlar"),
    "en": ("Scene", "Mental model", "Stage 1: pass a value", "Stage 2: pass object access", "Edge case", "Try it", "Common mistake", "Rules to keep", "Key terms and commands first introduced in this lesson"),
    "ru": ("Ситуация", "Ментальная модель", "Этап 1: передай значение", "Этап 2: передай доступ к объекту", "Граничный случай", "Попробуй", "Частая ошибка", "Практические правила", "Впервые встречающиеся термины и команды"),
}


def rewrite():
    for stem, translations in LESSONS.items():
        for locale in LOCALES:
            content = translations[locale]
            path = ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            scene, model, stage1, stage2, edge, activity, warning, rules_heading, terms_heading = HEADINGS[locale]
            retained_images = [
                span for span in data.get("spans", [])
                if span.get("type") == "image" and "course_story" not in span.get("path", "")
            ]
            terms = content["terms"]
            data["title"] = content["title"]
            data["sources"] = SOURCES[stem]
            data["firstUseTerms"] = list(TERM_IDS[stem])
            data["estimatedMinutes"] = 16
            data["visual_description"] = content["diagram"]
            data["spans"] = [
                {"type": "text", "text": f"{scene}: {content['title']}\n", "bold": True},
                {"type": "text", "text": content["scene"] + "\n\n"},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": f"{stem}_mental_model_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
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
                *retained_images,
                {"type": "text", "text": terms_heading + "\n", "bold": True},
                {"type": "text", "text": "\n".join(f"{term} — {short}" for term, short, _, _ in terms) + "\n"},
            ]
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            sync_index_title(locale, stem, content["title"])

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

            quiz_path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json"
            quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
            existing = {question.get("id") for question in quiz.get("questions", [])}
            for question in QUIZ_ADDITIONS[stem][locale]:
                if question["id"] not in existing:
                    question["topicId"] = f"embedded_{stem}_{locale}"
                    question["type"] = "multiple_choice"
                    quiz.setdefault("questions", []).append(question)
            quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rewrite()
