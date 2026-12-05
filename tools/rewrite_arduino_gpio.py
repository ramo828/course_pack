import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")


def sync_index_title(locale, title):
    path = ROOT / "courses" / "embedded" / locale / "index.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    relative = f"courses/embedded/{locale}/topics/arduino_arduino_gpio.json"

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
        "title": "GPIO giriş və çıxışı: düymə ilə LED idarəsi",
        "scene": "Paneldə düymə LED-i yandırmalıdır, amma giriş pini heç nə qoşulmayanda sabit HIGH və ya LOW verməyə bilər. Girişin elektrik səviyyəsini müəyyən etmək və çıxış pinini yalnız nəzərdə tutulan yük üçün istifadə etmək lazımdır.",
        "model": "GPIO pinini iki rejimli elektrik qapısı kimi düşün: INPUT gərginliyi ölçür və yüksək müqavimətlidir; OUTPUT HIGH və ya LOW yaradır. Girişə bağlı olmayan naqil üzən ola bilər. INPUT_PULLUP daxili rezistorla girişi boş vəziyyətdə HIGH saxlayır; düyməni GND-yə qoşanda oxunuş LOW olur, yəni məntiq aktiv-aşağıdır.",
        "step1": "Sadə INPUT nümunəsi pinə düymə qoşulduqda işləyə bilər, amma düymə açıq olanda giriş üçün müəyyən elektrik yolu yoxdur. Ətrafdakı səs-küy oxunuşu dəyişə bilər; ekranda təsadüfi basılmalar görünə bilər.",
        "step2": "Düyməni pin ilə GND arasında qoş və `INPUT_PULLUP` seç. Buraxılmış düymə HIGH, basılmış düymə LOW oxunur. LOW şərtini `pressed` kimi adlandırmaq aktiv-aşağı məntiqi kodda aydın göstərir.",
        "edge": "Düymə kontaktı mexaniki titrəmə yarada bilər; hər LOW/HIGH keçidi ayrıca basış sayılmamalıdır. Həmçinin ESP32 GPIO-ları adətən 3,3 V səviyyəsindədir və bir çox model 5 V tolerant deyil; lövhənin pin hədlərini yoxla.",
        "activity": "Düymə D2 ilə GND arasındadırsa, basıldıqda `digitalRead(buttonPin)` HIGH, yoxsa LOW qaytarır? LED-i yandıran şərti yaz.",
        "rules": ["Düymə girişinə müəyyən idle səviyyəsi ver.", "INPUT_PULLUP istifadə edəndə basılmış vəziyyət LOW-dur.", "GPIO gərginlik və cərəyan hədlərini lövhə datasheet-indən yoxla.", "Düymə titrəməsini məntiq səviyyəsindən ayrı emal et."],
        "diagram": "INPUT_PULLUP daxili rezistoru pini HIGH saxlayır; düymə basıldıqda pin GND-yə çəkilir → LOW → pressed.",
        "code1": "const uint8_t buttonPin = 2;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == HIGH;\\n  // Düymə açıqdırsa giriş üzə bilər.\\n}",
        "code2": "const uint8_t buttonPin = 2;\\nconst uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT_PULLUP);\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == LOW;\\n  digitalWrite(ledPin, pressed ? HIGH : LOW);\\n}",
        "terms": [
            ("GPIO", "Proqramla giriş və ya çıxış kimi konfiqurasiya edilən ümumi təyinatlı pin.", "Düymə girişini oxuyur və LED çıxışını idarə edir.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Daxili pull-up rezistoru", "Giriş pinini düymə açıq olanda müəyyən HIGH səviyyəsində saxlayan rezistor.", "INPUT_PULLUP üzən giriş riskini azaldır; düymə basıldıqda pin GND-yə çəkilir.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Üzən giriş", "Mənbəyə müəyyən HIGH/LOW səviyyəsi ilə bağlanmayan rəqəmsal giriş.", "Düymə açıq və pull-up/down olmayan halda səs-küyə görə dəyişə bilər.", "pinMode(buttonPin, INPUT); // xarici bias yoxdursa"),
        ],
    },
    "tr": {
        "title": "GPIO girişi ve çıkışı: düğmeyle LED kontrolü",
        "scene": "Paneldeki düğme LED’i yakmalı; ancak giriş pinine hiçbir şey bağlanmadığında sabit HIGH veya LOW görülmeyebilir. Girişin elektrik seviyesini belirlemek ve çıkış pinini yalnızca uygun yük için kullanmak gerekir.",
        "model": "GPIO’yu iki modlu bir elektrik kapısı gibi düşün: INPUT gerilimi ölçer ve yüksek empedanslıdır; OUTPUT HIGH veya LOW üretir. Bağlantısız giriş tıpkı boşta kalan bir kablo gibi davranabilir. INPUT_PULLUP dahili dirençle boşta HIGH tutar; düğme GND’ye bağlandığında okuma LOW olur, yani mantık aktif düşüktür.",
        "step1": "Basit INPUT örneği, düğme pine bağlandığında çalışabilir; ancak düğme açıkken girişin tanımlı bir elektrik yolu yoktur. Çevresel gürültü okumayı değiştirebilir ve rastgele basışlar görülebilir.",
        "step2": "Düğmeyi pin ile GND arasına bağla ve `INPUT_PULLUP` seç. Düğme bırakıldığında HIGH, basıldığında LOW okunur. LOW koşulunu `pressed` adıyla belirtmek aktif-düşük mantığı kodda görünür kılar.",
        "edge": "Düğme kontağı mekanik sıçrama oluşturabilir; her LOW/HIGH geçişi ayrı bir basış sayılmamalıdır. Ayrıca ESP32 GPIO’ları genellikle 3,3 V düzeyindedir ve birçok model 5 V toleranslı değildir; kartın pin sınırlarını denetle.",
        "activity": "Düğme D2 ile GND arasındaysa basıldığında `digitalRead(buttonPin)` HIGH mı LOW mu döndürür? LED’i yakan koşulu yaz.",
        "rules": ["Düğme girişine tanımlı bir boşta seviyesi ver.", "INPUT_PULLUP kullanırken basılı durum LOW’dur.", "GPIO gerilim ve akım sınırlarını kart veri sayfasından denetle.", "Düğme sıçramasını mantık seviyesinden ayrı ele al."],
        "diagram": "INPUT_PULLUP dahili dirençle pini HIGH tutar; düğmeye basılınca pin GND’ye çekilir → LOW → pressed.",
        "code1": "const uint8_t buttonPin = 2;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == HIGH;\\n  // Düğme açıkken giriş boşta kalabilir.\\n}",
        "code2": "const uint8_t buttonPin = 2;\\nconst uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT_PULLUP);\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == LOW;\\n  digitalWrite(ledPin, pressed ? HIGH : LOW);\\n}",
        "terms": [
            ("GPIO", "Yazılımla giriş veya çıkış olarak yapılandırılabilen genel amaçlı pin.", "Düğme girişini okur ve LED çıkışını kontrol eder.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Dahili pull-up direnci", "Düğme açıkken giriş pinini tanımlı HIGH seviyesinde tutan direnç.", "INPUT_PULLUP boşta giriş riskini azaltır; düğmeye basınca pin GND’ye çekilir.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Boşta kalan giriş", "Belirli bir HIGH/LOW kaynağına bağlı olmayan dijital giriş.", "Düğme açıkken pull-up/down yoksa gürültüye göre değişebilir.", "pinMode(buttonPin, INPUT); // harici bias yoksa"),
        ],
    },
    "en": {
        "title": "GPIO input and output: control an LED with a button",
        "scene": "A panel button should turn on an LED, but an input pin may not settle at HIGH or LOW when nothing drives it. Give the input a defined electrical level and use an output pin only for a load within its limits.",
        "model": "Think of a GPIO as an electrical gate with two roles: INPUT measures voltage at high impedance; OUTPUT drives HIGH or LOW. An unconnected input can float. INPUT_PULLUP uses an internal resistor to hold it HIGH while idle; pressing a button to GND makes the reading LOW, an active-low signal.",
        "step1": "A basic INPUT sketch may appear to work when a button is connected, but an open button leaves no defined path for the input. Electrical noise can change the reading and cause apparent phantom presses.",
        "step2": "Wire the button between the pin and GND, then select `INPUT_PULLUP`. The released button reads HIGH and the pressed button reads LOW. Naming the LOW condition `pressed` makes the active-low logic explicit.",
        "edge": "A physical button can bounce, so each LOW/HIGH transition is not necessarily a separate press. ESP32 GPIO is generally 3.3 V and many models are not 5 V tolerant; verify the exact board's pin limits.",
        "activity": "With a button between D2 and GND, does `digitalRead(buttonPin)` return HIGH or LOW while pressed? Write the condition that turns on the LED.",
        "rules": ["Give a button input a defined idle level.", "With INPUT_PULLUP, pressed means LOW.", "Check GPIO voltage and current limits in the board documentation.", "Handle contact bounce separately from the logic level."],
        "diagram": "INPUT_PULLUP holds the pin HIGH; pressing the button connects it to GND → LOW → pressed.",
        "code1": "const uint8_t buttonPin = 2;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == HIGH;\\n  // With the button open, the input may float.\\n}",
        "code2": "const uint8_t buttonPin = 2;\\nconst uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT_PULLUP);\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == LOW;\\n  digitalWrite(ledPin, pressed ? HIGH : LOW);\\n}",
        "terms": [
            ("GPIO", "A general-purpose pin that software can configure as an input or output.", "It reads the button input and controls the LED output.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Internal pull-up resistor", "A resistor that holds an input at a defined HIGH level while a button is open.", "INPUT_PULLUP reduces floating-input behavior; pressing the button connects the pin to GND.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Floating input", "A digital input not driven to a defined HIGH or LOW level.", "With an open button and no bias, electrical noise can change its reading.", "pinMode(buttonPin, INPUT); // without external bias"),
        ],
    },
    "ru": {
        "title": "Входы и выходы GPIO: управление LED кнопкой",
        "scene": "Кнопка на панели должна включать LED, но входной вывод может не иметь устойчивого уровня HIGH или LOW, если его ничто не задаёт. Определи электрический уровень входа и используй выход только для нагрузки в пределах его номиналов.",
        "model": "Представь GPIO электрическим выводом с двумя режимами: INPUT измеряет напряжение и имеет высокое сопротивление; OUTPUT выдаёт HIGH или LOW. Неподключённый вход может плавать. INPUT_PULLUP удерживает его внутренним резистором в HIGH; нажатие кнопки, соединяющей вывод с GND, даёт LOW — активный низкий уровень.",
        "step1": "Простой пример INPUT может работать при подключённой кнопке, но открытая кнопка не задаёт входу определённый путь. Электрические помехи меняют чтение и создают ложные нажатия.",
        "step2": "Подключи кнопку между выводом и GND, затем выбери `INPUT_PULLUP`. В отпущенном состоянии читается HIGH, при нажатии — LOW. Имя `pressed` для условия LOW явно показывает активный низкий уровень.",
        "edge": "Механические контакты кнопки могут дребезжать, поэтому каждый переход LOW/HIGH не обязательно означает отдельное нажатие. GPIO ESP32 обычно работают с 3,3 В, и многие модели не толерантны к 5 В; проверь пределы конкретной платы.",
        "activity": "Если кнопка соединяет D2 с GND, что возвращает `digitalRead(buttonPin)` при нажатии — HIGH или LOW? Запиши условие включения LED.",
        "rules": ["Задавай кнопочному входу определённый уровень покоя.", "С INPUT_PULLUP нажатие означает LOW.", "Проверяй пределы напряжения и тока GPIO в документации платы.", "Обрабатывай дребезг отдельно от логического уровня."],
        "diagram": "INPUT_PULLUP удерживает вывод в HIGH; кнопка соединяет его с GND → LOW → pressed.",
        "code1": "const uint8_t buttonPin = 2;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == HIGH;\\n  // При разомкнутой кнопке вход может плавать.\\n}",
        "code2": "const uint8_t buttonPin = 2;\\nconst uint8_t ledPin = LED_BUILTIN;\\n\\nvoid setup() {\\n  pinMode(buttonPin, INPUT_PULLUP);\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const bool pressed = digitalRead(buttonPin) == LOW;\\n  digitalWrite(ledPin, pressed ? HIGH : LOW);\\n}",
        "terms": [
            ("GPIO", "Вывод общего назначения, который программа настраивает как вход или выход.", "Он считывает кнопку и управляет выходом LED.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Внутренний pull-up резистор", "Резистор, удерживающий вход в заданном уровне HIGH при отпущенной кнопке.", "INPUT_PULLUP снижает риск плавающего входа; при нажатии вывод соединяется с GND.", "pinMode(buttonPin, INPUT_PULLUP);"),
            ("Плавающий вход", "Цифровой вход, не подключённый к определённому уровню HIGH или LOW.", "При разомкнутой кнопке без pull-up/down помехи могут менять его показания.", "pinMode(buttonPin, INPUT); // без внешнего смещения"),
        ],
    },
}

QUIZ = {
    "az": [
        {"id": "arduino_arduino_gpio_1", "prompt": "INPUT_PULLUP ilə GND arasındakı düymə basıldıqda digitalRead() hansı səviyyəni qaytarır?", "options": ["HIGH, çünki daxili rezistor pini qidalandırır", "Pin rejimi dəyişmədiyi üçün əvvəlki dəyər", "LOW, çünki düymə pini GND-yə qoşur", "Hər dəfə təsadüfi dəyər"], "answer": "LOW, çünki düymə pini GND-yə qoşur", "explanation": "Basılmış düymə pini GND-yə çəkir; daxili pull-up yalnız düymə açıq olanda HIGH səviyyəsini saxlayır."},
        {"id": "arduino_arduino_gpio_2", "prompt": "Düymə açıq olanda INPUT pininin üzməsi hansı problem yarada bilər?", "options": ["Pin avtomatik OUTPUT olur", "Oxunuş elektrik səs-küyünə görə HIGH/LOW dəyişə bilər", "GND gərginliyi artır", "LED-in cərəyanı mütləq sıfır olur"], "answer": "Oxunuş elektrik səs-küyünə görə HIGH/LOW dəyişə bilər", "explanation": "Səviyyəsi müəyyən edilməyən giriş ətraf səs-küyünü antena kimi qəbul edib qeyri-sabit oxunuş verə bilər."},
        {"id": "arduino_arduino_gpio_3", "prompt": "ESP32 GPIO-ya qoşulmazdan əvvəl hansı elektrik xüsusiyyətini yoxlamaq vacibdir?", "options": ["Yalnız Arduino UNO pin nömrəsini", "Serial monitorun baud rate-ini", "Lövhənin məntiq gərginliyi və GPIO hədlərini", "Kodun rəng mövzusunu"], "answer": "Lövhənin məntiq gərginliyi və GPIO hədlərini", "explanation": "Bir çox ESP32 GPIO 5 V tolerant deyil; pinin gərginlik və cərəyan hədlərini lövhənin sənədlərindən yoxla."},
        {"id": "arduino_arduino_gpio_4", "prompt": "Düymənin INPUT_PULLUP girişinə qoşulduğu dövrədə LED-i düymə basılanda yandıran şərt hansıdır?", "options": ["digitalRead(buttonPin) == HIGH", "digitalRead(buttonPin) == INPUT_PULLUP", "digitalRead(buttonPin) == LOW", "pinMode(buttonPin, OUTPUT)"], "answer": "digitalRead(buttonPin) == LOW", "explanation": "Düymə basıldığında giriş GND-yə bağlanır və LOW oxunur; LED üçün bu vəziyyət true kimi şərh edilir."},
        {"id": "arduino_arduino_gpio_5", "prompt": "pinMode(ledPin, OUTPUT) funksiyası LED çıxışında nəyi konfiqurasiya edir?", "options": ["LED-in nominal cərəyanını", "Pinin rəqəmsal çıxış kimi işləməsini", "Serial portun sürətini", "Düymənin mexaniki bounce müddətini"], "answer": "Pinin rəqəmsal çıxış kimi işləməsini", "explanation": "pinMode istiqaməti müəyyən edir; LED və pinin elektrik hədlərinə uyğun rezistor və qoşulma ayrıca tələb olunur."},
        {"id": "arduino_arduino_gpio_6", "prompt": "Düymə ilə hər keçiddə sayğac artırılırsa, kontakt bounce niyə ayrıca emal edilməlidir?", "options": ["Bir basış bir neçə sürətli HIGH/LOW keçidi yarada bilər", "INPUT_PULLUP pini daimi söndürür", "Bounce yalnız analogRead()-a təsir edir", "Bounce GPIO gərginliyini standartlaşdırır"], "answer": "Bir basış bir neçə sürətli HIGH/LOW keçidi yarada bilər", "explanation": "Mexaniki kontakt bir dəfə basılanda qısa müddət titrəyir; debouncing bu keçidləri bir məntiqi basış kimi qruplaşdırır."},
    ],
    "tr": [
        {"id": "arduino_arduino_gpio_1", "prompt": "INPUT_PULLUP ile GND arasındaki düğmeye basıldığında digitalRead() hangi düzeyi döndürür?", "options": ["Dahili direnç pini beslediği için HIGH", "Pin modu değişmediği için önceki değer", "Düğme pini GND'ye bağladığı için LOW", "Her seferinde rastgele değer"], "answer": "Düğme pini GND'ye bağladığı için LOW", "explanation": "Düğmeye basılınca pin GND'ye çekilir; dahili pull-up yalnızca düğme açıkken HIGH seviyesini korur."},
        {"id": "arduino_arduino_gpio_2", "prompt": "Düğme açıkken INPUT pininin boşta kalması hangi soruna yol açabilir?", "options": ["Pin otomatik olarak OUTPUT olur", "Okuma elektriksel gürültüye göre HIGH/LOW değişebilir", "GND gerilimi yükselir", "LED akımı kesin olarak sıfırlanır"], "answer": "Okuma elektriksel gürültüye göre HIGH/LOW değişebilir", "explanation": "Seviyesi tanımlanmamış giriş çevresel gürültüyü toplayıp kararsız değerler verebilir."},
        {"id": "arduino_arduino_gpio_3", "prompt": "ESP32 GPIO’ya bağlamadan önce hangi elektriksel özelliği denetlemek önemlidir?", "options": ["Yalnızca Arduino UNO pin numarasını", "Seri monitör baud hızını", "Kartın mantık gerilimini ve GPIO sınırlarını", "Kodun renk temasını"], "answer": "Kartın mantık gerilimini ve GPIO sınırlarını", "explanation": "Birçok ESP32 GPIO 5 V toleranslı değildir; pinin gerilim ve akım sınırlarını kart belgelerinden denetle."},
        {"id": "arduino_arduino_gpio_4", "prompt": "Düğme INPUT_PULLUP girişine bağlıyken basıldığında LED’i yakan koşul hangisidir?", "options": ["digitalRead(buttonPin) == HIGH", "digitalRead(buttonPin) == INPUT_PULLUP", "digitalRead(buttonPin) == LOW", "pinMode(buttonPin, OUTPUT)"], "answer": "digitalRead(buttonPin) == LOW", "explanation": "Düğmeye basılınca giriş GND’ye bağlanır ve LOW okunur; LED için bu durum true kabul edilir."},
        {"id": "arduino_arduino_gpio_5", "prompt": "pinMode(ledPin, OUTPUT) LED çıkışında neyi yapılandırır?", "options": ["LED’in anma akımını", "Pinin dijital çıkış olarak çalışmasını", "Seri portun hızını", "Düğmenin mekanik sıçrama süresini"], "answer": "Pinin dijital çıkış olarak çalışmasını", "explanation": "pinMode yönü belirler; LED ve pinin elektrik sınırlarına uygun direnç ve bağlantı ayrıca gerekir."},
        {"id": "arduino_arduino_gpio_6", "prompt": "Düğmeye her geçişte sayaç artırılıyorsa kontak sıçraması neden ayrıca ele alınmalıdır?", "options": ["Tek basış birden fazla hızlı HIGH/LOW geçişi oluşturabilir", "INPUT_PULLUP pini sürekli kapatır", "Sıçrama yalnızca analogRead() işlevini etkiler", "Sıçrama GPIO gerilimini standartlaştırır"], "answer": "Tek basış birden fazla hızlı HIGH/LOW geçişi oluşturabilir", "explanation": "Mekanik kontak basıldığında kısa süre titreşebilir; debounce bu geçişleri tek mantıksal basış olarak gruplar."},
    ],
    "en": [
        {"id": "arduino_arduino_gpio_1", "prompt": "With a button between an INPUT_PULLUP pin and GND, what does digitalRead() return while pressed?", "options": ["HIGH because the internal resistor drives the pin", "The previous value because pin mode is unchanged", "LOW because the button connects the pin to GND", "A random value every time"], "answer": "LOW because the button connects the pin to GND", "explanation": "Pressing the button pulls the pin to GND; the internal pull-up holds it HIGH only while the button is open."},
        {"id": "arduino_arduino_gpio_2", "prompt": "What can happen when an INPUT pin floats while a button is open?", "options": ["The pin automatically becomes OUTPUT", "Electrical noise can make the reading change between HIGH and LOW", "The GND voltage increases", "The LED current always becomes zero"], "answer": "Electrical noise can make the reading change between HIGH and LOW", "explanation": "An input without a defined level can pick up surrounding electrical noise and produce unstable readings."},
        {"id": "arduino_arduino_gpio_3", "prompt": "What should be checked before connecting a signal to an ESP32 GPIO?", "options": ["Only the Arduino UNO pin number", "The Serial Monitor baud rate", "The board's logic voltage and GPIO limits", "The code editor's color theme"], "answer": "The board's logic voltage and GPIO limits", "explanation": "Many ESP32 GPIOs are not 5 V tolerant; check the board documentation for pin voltage and current limits."},
        {"id": "arduino_arduino_gpio_4", "prompt": "With a button connected to an INPUT_PULLUP pin, which condition turns on the LED when pressed?", "options": ["digitalRead(buttonPin) == HIGH", "digitalRead(buttonPin) == INPUT_PULLUP", "digitalRead(buttonPin) == LOW", "pinMode(buttonPin, OUTPUT)"], "answer": "digitalRead(buttonPin) == LOW", "explanation": "Pressing the button connects the input to GND, so it reads LOW; the sketch treats that state as true."},
        {"id": "arduino_arduino_gpio_5", "prompt": "What does pinMode(ledPin, OUTPUT) configure for the LED pin?", "options": ["The LED's rated current", "The pin to operate as a digital output", "The Serial port's baud rate", "The button's mechanical bounce interval"], "answer": "The pin to operate as a digital output", "explanation": "pinMode sets direction; a suitable resistor and wiring for the LED and pin's electrical limits are still required."},
        {"id": "arduino_arduino_gpio_6", "prompt": "Why must contact bounce be handled separately when each button edge increments a counter?", "options": ["One press can create several rapid HIGH/LOW transitions", "INPUT_PULLUP permanently disables the pin", "Bounce affects only analogRead()", "Bounce standardizes the GPIO voltage"], "answer": "One press can create several rapid HIGH/LOW transitions", "explanation": "A mechanical contact may chatter briefly during one press; debouncing groups those transitions into one logical press."},
    ],
    "ru": [
        {"id": "arduino_arduino_gpio_1", "prompt": "Что вернёт digitalRead() при нажатии кнопки между INPUT_PULLUP и GND?", "options": ["HIGH, потому что внутренний резистор подаёт уровень", "Предыдущее значение, так как режим не меняется", "LOW, потому что кнопка соединяет вывод с GND", "Каждый раз случайное значение"], "answer": "LOW, потому что кнопка соединяет вывод с GND", "explanation": "При нажатии кнопка соединяет вывод с GND; внутренний pull-up удерживает HIGH только при разомкнутой кнопке."},
        {"id": "arduino_arduino_gpio_2", "prompt": "Что может происходить, если вход INPUT плавает при разомкнутой кнопке?", "options": ["Вывод автоматически станет OUTPUT", "Помехи могут менять чтение между HIGH и LOW", "Напряжение GND увеличится", "Ток LED обязательно станет нулевым"], "answer": "Помехи могут менять чтение между HIGH и LOW", "explanation": "Вход без заданного уровня может принимать электрические помехи и выдавать нестабильные значения."},
        {"id": "arduino_arduino_gpio_3", "prompt": "Что проверить перед подключением сигнала к GPIO ESP32?", "options": ["Только номер вывода Arduino UNO", "Скорость Serial Monitor", "Логический уровень платы и пределы GPIO", "Цветовую тему редактора"], "answer": "Логический уровень платы и пределы GPIO", "explanation": "Многие GPIO ESP32 не толерантны к 5 В; проверь допустимые напряжение и ток в документации платы."},
        {"id": "arduino_arduino_gpio_4", "prompt": "Кнопка подключена к INPUT_PULLUP. Какое условие включает LED при нажатии?", "options": ["digitalRead(buttonPin) == HIGH", "digitalRead(buttonPin) == INPUT_PULLUP", "digitalRead(buttonPin) == LOW", "pinMode(buttonPin, OUTPUT)"], "answer": "digitalRead(buttonPin) == LOW", "explanation": "При нажатии вход соединяется с GND и читается как LOW; программа трактует это состояние как true."},
        {"id": "arduino_arduino_gpio_5", "prompt": "Что настраивает pinMode(ledPin, OUTPUT) для вывода LED?", "options": ["Номинальный ток LED", "Работу вывода как цифрового выхода", "Скорость Serial-порта", "Интервал дребезга кнопки"], "answer": "Работу вывода как цифрового выхода", "explanation": "pinMode задаёт направление; для LED всё ещё нужны подходящий резистор и соблюдение электрических пределов."},
        {"id": "arduino_arduino_gpio_6", "prompt": "Почему нужно отдельно обрабатывать дребезг, если каждое изменение кнопки увеличивает счётчик?", "options": ["Одно нажатие может дать несколько быстрых переходов HIGH/LOW", "INPUT_PULLUP навсегда отключает вывод", "Дребезг влияет только на analogRead()", "Дребезг стабилизирует напряжение GPIO"], "answer": "Одно нажатие может дать несколько быстрых переходов HIGH/LOW", "explanation": "Механический контакт может кратко дребезжать при одном нажатии; debounce объединяет переходы в одно логическое нажатие."},
    ],
}


def rewrite():
    for locale in LOCALES:
        content = CONTENT[locale]
        topic_path = ROOT / "courses" / "embedded" / locale / "topics" / "arduino_arduino_gpio.json"
        topic = json.loads(topic_path.read_text(encoding="utf-8"))
        topic["title"] = content["title"]
        topic["sources"] = [
            "https://docs.arduino.cc/language-reference/en/functions/digital-io/pinMode/",
            "https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalread/",
            "https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalwrite/",
            "https://docs.arduino.cc/built-in-examples/digital/InputPullupSerial/",
            "https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html",
        ]
        topic["estimatedMinutes"] = 16
        topic["firstUseTerms"] = ["embedded-gpio", "embedded-internal-pull-up", "embedded-floating-input"]
        topic["visual_description"] = content["diagram"]
        headings = {
            "az": ("Səhnə", "Zehni model", "Mərhələ 1: qeyri-müəyyən giriş", "Mərhələ 2: daxili pull-up", "Sərhəd halı", "Özün yoxla", "Yayğın səhv", "Yadda saxla", "İlk dəfə keçən termin və əmrlər"),
            "tr": ("Sahne", "Zihinsel model", "Aşama 1: tanımsız giriş", "Aşama 2: dahili pull-up", "Sınır durumu", "Sen dene", "Yaygın hata", "Uygulanabilir kurallar", "İlk kez geçen terim ve komutlar"),
            "en": ("Scene", "Mental model", "Stage 1: an undefined input", "Stage 2: internal pull-up", "Edge case", "Try it", "Common mistake", "Rules to keep", "Key terms and commands first introduced in this lesson"),
            "ru": ("Ситуация", "Ментальная модель", "Этап 1: неопределённый вход", "Этап 2: внутренний pull-up", "Граничный случай", "Попробуй", "Частая ошибка", "Практические правила", "Впервые встречающиеся термины и команды"),
        }[locale]
        scene, model, stage1, stage2, edge, activity, warning, rules_heading, terms_heading = headings
        code1 = content["code1"].replace("\\n", "\n").replace(
            "  pinMode(buttonPin, INPUT);",
            "  Serial.begin(9600);\n  pinMode(buttonPin, INPUT);",
        ).replace(
            "  const bool pressed = digitalRead(buttonPin) == HIGH;",
            "  const bool pressed = digitalRead(buttonPin) == HIGH;\n  Serial.println(pressed);",
        )
        topic["spans"] = [
            {"type": "text", "text": f"{scene}: {content['title']}\n", "bold": True},
            {"type": "text", "text": content["scene"] + "\n\n"},
            {"type": "detail", "title": model, "text": content["model"]},
            {"type": "diagram", "id": f"arduino_gpio_button_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
            {"type": "text", "text": stage1 + "\n", "bold": True},
            {"type": "code", "language": "cpp", "code": code1, "showCopyButton": True},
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
        topic_path.write_text(json.dumps(topic, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sync_index_title(locale, content["title"])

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

        quiz_path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_arduino_arduino_gpio_{locale}.json"
        quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
        quiz["title"] = content["title"]
        quiz["questions"] = []
        for question in QUIZ[locale]:
            question["topicId"] = f"embedded_arduino_arduino_gpio_{locale}"
            question["type"] = "multiple_choice"
            quiz["questions"].append(question)
        quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rewrite()
