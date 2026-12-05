import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")

LESSONS = {
    "electronics_diodes": {
        "az": {
            "title": "Diod və LED: istiqamət, cərəyan və təhlükəsiz qoşulma",
            "scene": "Paneldəki LED yanmır: əvvəlcə onun istiqamətini, sonra cərəyan yolunu yoxlamaq lazımdır. Burada məqsəd yalnız diod simvolunu tanımaq deyil; gərginlik mənbəyindən torpağa qədər cərəyanın hansı komponentlərdən keçdiyini anlamaqdır.",
            "model": "Diodu birtərəfli klapan kimi təsəvvür et, amma ideal klapan sayma: irəli istiqamətdə gərginlik düşümü var, əks istiqamətdə isə yalnız müəyyən həddə qədər bloklayır. LED işıq saçan dioddur. Ardıcıl rezistor cərəyanı məhdudlaşdırır; LED-in özü cərəyanı təhlükəsiz həddə saxlamır.",
            "step1": "Əvvəl gərginlik mənbəyini, rezistoru və LED-i bir ardıcıl yol kimi çək: GPIO → rezistor → LED anodı → LED katodu → GND. Adi deşikli LED-də uzun ayaq çox vaxt anod olur, lakin korpus işarəsi və datasheet daha etibarlıdır.",
            "step2": "5 V mənbə, 2 V LED düşümü və 9 mA hədəf cərəyan üçün rezistoru təxmini hesabla: R = (5 − 2) / 0.009 ≈ 333 Ω. Standart 330 Ω seçilə bilər, amma GPIO-nun və LED-in cərəyan hədlərini də yoxla.",
            "edge": "Diodun əks gərginlik və cərəyan hədlərini aşmaq onu zədələyə bilər. LED-i rezistorsuz GPIO-ya qoşma; lövhənin icazə verdiyi pin cərəyanı tək LED-in həddindən də aşağı ola bilər.",
            "activity": "Eyni mənbədə LED-in irəli gərginlik düşümü 2 V olaraq qalırsa, 330 Ω əvəzinə 470 Ω seçəndə cərəyan artar, yoxsa azalar? I = V/R münasibəti ilə izah et.",
            "rules": ["Anod və katod istiqamətini yoxla.", "LED üçün ardıcıl cərəyan məhdudlaşdıran rezistor istifadə et.", "Hesablamada LED-in irəli gərginlik düşümünü mənbədən çıxar.", "Datasheet-də diodun və lövhənin cərəyan/gərginlik hədlərini yoxla."],
            "diagram": "GPIO / +5 V → 330 Ω rezistor → LED anodı → LED katodu → GND; rezistor LED ilə ardıcıl qoşulur.",
            "code1": "const uint8_t ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(250);\\n  digitalWrite(ledPin, LOW);\\n  delay(250);\\n}",
            "code2": "const float supplyV = 5.0;\\nconst float ledDropV = 2.0;\\nconst float targetCurrentA = 0.009;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  const float resistorOhms =\\n      (supplyV - ledDropV) / targetCurrentA;\\n  Serial.println(resistorOhms); // təxminən 333 ohm\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("İrəli gərginlik düşümü", "Diod irəli istiqamətdə cərəyan keçirərkən uclarında yaranan gərginlik.", "Rezistor hesabında LED-in düşümünü mənbə gərginliyindən çıxırıq.", "R = (5 V − 2 V) / 0,009 A"),
                ("Əks gərginlik", "Diodu cərəyan keçirməyən istiqamətdə saxlayan gərginlik.", "Əks hədd aşılarsa diod sıradan çıxa bilər; modelin datasheet-ini yoxla.", "katod → daha yüksək potensial"),
                ("Cərəyan məhdudlaşdıran rezistor", "Ardıcıl qoşularaq LED-dən keçən cərəyanı təhlükəsiz həddə yaxın saxlayan rezistor.", "GPIO ilə LED arasında yerləşdirilir; nominalı gərginlik düşümlərinə görə seçilir.", "330 Ω + LED"),
            ],
        },
        "tr": {
            "title": "Diyot ve LED: yön, akım ve güvenli bağlantı",
            "scene": "Paneldeki LED yanmıyor: önce yönünü, sonra akım yolunu denetlemelisin. Amaç yalnızca diyot simgesini tanımak değil; kaynaktan toprağa kadar akımın hangi parçalardan geçtiğini anlamak.",
            "model": "Diyotu tek yönlü bir vana gibi düşün, ama ideal vana sayma: ileri yönde gerilim düşümü vardır, ters yönde ise yalnızca belirli bir sınıra kadar akımı engeller. LED ışık yayan diyottur. Seri direnç akımı sınırlar; LED kendi başına akımı güvenli düzeyde tutmaz.",
            "step1": "Önce kaynağı, direnci ve LED’i tek bir seri yol olarak çiz: GPIO → direnç → LED anodu → LED katodu → GND. Delikli LED’lerde uzun bacak çoğunlukla anot olsa da gövde işareti ve veri sayfası daha güvenilirdir.",
            "step2": "5 V kaynak, 2 V LED düşümü ve 9 mA hedef akım için yaklaşık direnç değerini hesapla: R = (5 − 2) / 0,009 ≈ 333 Ω. Standart 330 Ω seçilebilir; yine de GPIO ve LED akım sınırlarını denetle.",
            "edge": "Diyotun ters gerilim veya akım sınırını aşmak parçayı bozabilir. LED’i dirençsiz GPIO’ya bağlama; kartın pin akım sınırı LED sınırından daha düşük olabilir.",
            "activity": "Aynı kaynakta LED’in ileri gerilim düşümü 2 V kalırken 330 Ω yerine 470 Ω seçersen akım artar mı azalır mı? I = V/R ilişkisiyle açıkla.",
            "rules": ["Anot ve katot yönünü denetle.", "LED için seri akım sınırlama direnci kullan.", "Hesapta LED’in ileri gerilim düşümünü kaynaktan çıkar.", "Veri sayfasında diyot ve kartın akım/gerilim sınırlarını denetle."],
            "diagram": "GPIO / +5 V → 330 Ω direnç → LED anodu → LED katodu → GND; direnç LED ile seri bağlıdır.",
            "code1": "const uint8_t ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(250);\\n  digitalWrite(ledPin, LOW);\\n  delay(250);\\n}",
            "code2": "const float supplyV = 5.0;\\nconst float ledDropV = 2.0;\\nconst float targetCurrentA = 0.009;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  const float resistorOhms =\\n      (supplyV - ledDropV) / targetCurrentA;\\n  Serial.println(resistorOhms); // yaklaşık 333 ohm\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("İleri gerilim düşümü", "Diyot ileri yönde akım geçirirken uçlarında oluşan gerilim.", "Direnç hesabında LED düşümünü kaynak geriliminden çıkarırız.", "R = (5 V − 2 V) / 0,009 A"),
                ("Ters gerilim", "Diyotun akım geçirmediği yönde üzerine uygulanan gerilim.", "Ters sınır aşılırsa diyot zarar görebilir; parçanın veri sayfasını denetle.", "katot → daha yüksek potansiyel"),
                ("Akım sınırlama direnci", "Seri bağlanarak LED akımını güvenli sınıra yakın tutan direnç.", "GPIO ile LED arasına konur; değeri gerilim düşümlerine göre seçilir.", "330 Ω + LED"),
            ],
        },
        "en": {
            "title": "Diodes and LEDs: direction, current, and safe wiring",
            "scene": "An indicator LED on a panel stays dark. Check its orientation first, then trace the complete current path. The goal is not only to recognize a diode symbol, but to see which components current crosses between the supply and ground.",
            "model": "Think of a diode as a one-way valve, but not an ideal one: it has a forward voltage drop and blocks reverse current only within its rated limit. An LED emits light. A series resistor limits current; the LED does not regulate its own current to a safe value.",
            "step1": "Draw the source, resistor, and LED as one series path: GPIO → resistor → LED anode → LED cathode → GND. A through-hole LED's longer lead is often the anode, but the package marking and datasheet are more reliable.",
            "step2": "For a 5 V source, 2 V LED drop, and 9 mA target, estimate R = (5 − 2) / 0.009 ≈ 333 Ω. A standard 330 Ω resistor is close; still check both the GPIO and LED current limits.",
            "edge": "Exceeding a diode's reverse-voltage or current rating can damage it. Never connect an LED directly to a GPIO without a resistor; the board's pin-current limit may be lower than the LED's limit.",
            "activity": "With the same source and a 2 V LED drop, would replacing 330 Ω with 470 Ω increase or decrease current? Explain using I = V/R.",
            "rules": ["Check anode and cathode orientation.", "Use a series current-limiting resistor with an LED.", "Subtract the LED's forward drop from the supply when estimating resistance.", "Check the diode and board current/voltage limits in their documentation."],
            "diagram": "GPIO / +5 V → 330 Ω resistor → LED anode → LED cathode → GND; the resistor is in series with the LED.",
            "code1": "const uint8_t ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(250);\\n  digitalWrite(ledPin, LOW);\\n  delay(250);\\n}",
            "code2": "const float supplyV = 5.0;\\nconst float ledDropV = 2.0;\\nconst float targetCurrentA = 0.009;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  const float resistorOhms =\\n      (supplyV - ledDropV) / targetCurrentA;\\n  Serial.println(resistorOhms); // about 333 ohms\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Forward voltage drop", "The voltage across a diode while it conducts in the forward direction.", "We subtract the LED drop from the supply when estimating its series resistor.", "R = (5 V − 2 V) / 0.009 A"),
                ("Reverse voltage", "Voltage applied across a diode in the direction where it blocks current.", "Exceeding the part's reverse rating can damage it; check its datasheet.", "cathode → higher potential"),
                ("Current-limiting resistor", "A series resistor that keeps current through an LED near a safe target.", "It sits in the LED path and is sized from the voltage drops.", "330 Ω + LED"),
            ],
        },
        "ru": {
            "title": "Диоды и LED: направление, ток и безопасное подключение",
            "scene": "Индикаторный LED на панели не светится. Сначала проверь его ориентацию, затем проследи весь путь тока. Важно не только узнать символ диода, но и понять, через какие компоненты ток проходит от питания к земле.",
            "model": "Представь диод односторонним клапаном, но не идеальным: при прямом включении на нём падает напряжение, а обратный ток блокируется лишь в пределах номинала. LED излучает свет. Последовательный резистор ограничивает ток; сам LED не поддерживает его безопасным.",
            "step1": "Нарисуй источник, резистор и LED одним последовательным путём: GPIO → резистор → анод LED → катод LED → GND. Длинный вывод сквозного LED часто является анодом, но маркировка корпуса и datasheet надёжнее.",
            "step2": "Для источника 5 В, падения LED 2 В и целевого тока 9 мА оцени R = (5 − 2) / 0,009 ≈ 333 Ω. Стандартные 330 Ω близки к расчёту; всё равно проверь пределы тока GPIO и LED.",
            "edge": "Превышение обратного напряжения или тока диода может повредить его. Не подключай LED к GPIO без резистора: предел тока вывода платы может быть ниже допустимого тока LED.",
            "activity": "При том же источнике и падении LED 2 В ток увеличится или уменьшится, если заменить 330 Ω на 470 Ω? Объясни через I = V/R.",
            "rules": ["Проверяй ориентацию анода и катода.", "Используй последовательный резистор для ограничения тока LED.", "При расчёте вычитай прямое падение LED из напряжения питания.", "Сверяй пределы тока и напряжения диода и платы с документацией."],
            "diagram": "GPIO / +5 В → резистор 330 Ω → анод LED → катод LED → GND; резистор включён последовательно с LED.",
            "code1": "const uint8_t ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(ledPin, HIGH);\\n  delay(250);\\n  digitalWrite(ledPin, LOW);\\n  delay(250);\\n}",
            "code2": "const float supplyV = 5.0;\\nconst float ledDropV = 2.0;\\nconst float targetCurrentA = 0.009;\\n\\nvoid setup() {\\n  Serial.begin(9600);\\n  const float resistorOhms =\\n      (supplyV - ledDropV) / targetCurrentA;\\n  Serial.println(resistorOhms); // около 333 Ом\\n}\\n\\nvoid loop() {}",
            "terms": [
                ("Прямое падение напряжения", "Напряжение на диоде при прохождении тока в прямом направлении.", "При расчёте резистора падение LED вычитают из напряжения питания.", "R = (5 В − 2 В) / 0,009 А"),
                ("Обратное напряжение", "Напряжение на диоде в направлении, в котором он блокирует ток.", "Превышение обратного предела может повредить деталь; проверь datasheet.", "катод → более высокий потенциал"),
                ("Токоограничивающий резистор", "Последовательный резистор, удерживающий ток LED около безопасного значения.", "Он входит в цепь LED, а его номинал выбирают по падениям напряжения.", "330 Ω + LED"),
            ],
        },
    },
    "electronics_transistors": {
        "az": {
            "title": "Tranzistorla yükün idarə edilməsi",
            "scene": "Mikrokontrollerin pinindən motoru birbaşa idarə etmək olmaz: pin yalnız kiçik idarəetmə siqnalı üçün nəzərdə tutulub. Tranzistor idarəetmə siqnalı ilə ayrıca enerji mənbəyindən gələn yük cərəyanını açıb-bağlamağa imkan verir.",
            "model": "N-kanallı MOSFET-i elektron açar kimi düşün: qapı (gate) gərginliyi drenaj-mənbə yolunun keçiriciliyini dəyişir. GPIO yükü qidalandırmır, yalnız açarı idarə edir. Motor və rele sarğacı induktiv yükdür; söndürüləndə yaranan gərginlik sıçrayışını qoruyucu diod məhdudlaşdırır.",
            "step1": "Əvvəl aşağı tərəfdən açarı qur: motorun müsbət ucu uyğun xarici mənbəyə, mənfi ucu MOSFET drenajına, mənbə ucu GND-yə qoşulur. GPIO gate-i idarə edir; məntiq səviyyəli MOSFET seç və mənbə ilə lövhənin torpağını ortaq et.",
            "step2": "Motor kimi induktiv yükə paralel flyback diod əlavə et: diodun katodu müsbət qida xəttinə, anodu MOSFET drenajına qoşulur. Beləliklə söndürülmə anında cərəyan üçün təhlükəsiz yol yaranır; diod və MOSFET cərəyan/gərginlik hədlərinə görə seçilməlidir.",
            "edge": "MOSFET-in gate həddi (VGS(th)) onun az müqavimətlə tam açıldığı anlamına gəlmir. Lövhənin GPIO gərginliyində RDS(on) göstəricisini yoxla; uyğun olmayan tranzistor qızıb yükü zəif idarə edə bilər.",
            "activity": "Motoru söndürəndə drenajda qısa gərginlik sıçrayışı yaranır. Flyback diodun katodu niyə müsbət qida tərəfə baxmalıdır? Cərəyanın söndürülmə anında davam etmək istədiyi yolu izah et.",
            "rules": ["GPIO ilə motoru və ya rele sarğacını birbaşa qidalandırma.", "Yük cərəyanına və GPIO gərginliyinə uyğun sürücü seç.", "İnduktiv yükə uyğun flyback qoruması əlavə et.", "Xarici mənbə və mikrokontroller arasında ortaq GND yarat."],
            "diagram": "Xarici +V → motor → MOSFET D; MOSFET S → GND; GPIO → gate; flyback diod: anod D-də, katod +V-də; mənbə GND-si lövhə GND-si ilə ortaqdır.",
            "code1": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(motorGate, HIGH); // yalnız uyğun MOSFET gate-i\\n  delay(1000);\\n  digitalWrite(motorGate, LOW);\\n  delay(1000);\\n}",
            "code2": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n  digitalWrite(motorGate, LOW); // başlanğıcda yük bağlıdır\\n}\\n\\nvoid loop() {\\n  // Xarici qida, uyğun MOSFET və flyback diod tələb olunur.\\n  digitalWrite(motorGate, HIGH);\\n  delay(250);\\n  digitalWrite(motorGate, LOW);\\n  delay(750);\\n}",
            "terms": [
                ("Məntiq səviyyəli MOSFET", "Mikrokontrollerin GPIO gərginliyində aşağı RDS(on) əldə edə bilən MOSFET.", "Gate həddi ilə tam açılma eyni şey deyil; uyğun gərginlikdəki RDS(on)-u yoxla.", "GPIO 3,3 V → MOSFET datasheet"),
                ("Flyback diod", "İnduktiv yük söndürülərkən yaranan cərəyan üçün alternativ yol verən diod.", "Motorla paralel qoşulur; normal qidalanmada əks istiqamətdə qalmalıdır.", "katod +V-də, anod MOSFET D-də"),
                ("Ortaq torpaq", "Ayrı qida mənbələrinin gərginlik ölçülərini eyni istinad nöqtəsinə bağlayan GND əlaqəsi.", "GPIO siqnalının gate üçün düzgün ölçülməsi üçün lövhə və xarici mənbənin GND-si birləşdirilir.", "board GND ↔ supply GND"),
            ],
        },
        "tr": {
            "title": "Transistörle yük anahtarlama",
            "scene": "Bir mikrodenetleyici pininden motoru doğrudan sürmek güvenli değildir; pin yalnızca küçük bir kontrol sinyali içindir. Transistör, bu kontrol sinyaliyle ayrı bir kaynaktan gelen yük akımını anahtarlamayı sağlar.",
            "model": "N-kanal MOSFET’i elektronik anahtar gibi düşün: gate gerilimi drain-source yolunun iletkenliğini değiştirir. GPIO yükü beslemez, yalnızca anahtarı kontrol eder. Motor ve röle bobini endüktif yüktür; kapanırken oluşan gerilim sıçramasını koruma diyodu sınırlar.",
            "step1": "Önce alçak tarafta anahtarlama kur: motorun pozitif ucu uygun harici kaynağa, negatif ucu MOSFET drain ucuna, source ucu GND’ye bağlanır. GPIO gate’i kontrol eder; mantık seviyeli MOSFET seç ve kartla kaynağın toprağını ortakla.",
            "step2": "Motor gibi endüktif yüke paralel flyback diyot ekle: katot pozitif beslemeye, anot MOSFET drain ucuna bağlanır. Böylece kapatma anında akım için güvenli bir yol oluşur; diyot ve MOSFET’i akım/gerilim sınırlarına göre seç.",
            "edge": "MOSFET’in gate eşiği (VGS(th)), düşük dirençle tamamen açıldığı anlamına gelmez. Kartın GPIO gerilimindeki RDS(on) değerini denetle; uygun olmayan parça ısınıp yükü zayıf sürebilir.",
            "activity": "Motor kapanırken drain ucunda kısa bir gerilim sıçraması oluşuyor. Flyback diyodunun katodu neden pozitif beslemeye bakmalı? Kapatma anında akımın sürdürmek istediği yolu açıkla.",
            "rules": ["Motoru veya röle bobinini GPIO’dan doğrudan besleme.", "Yük akımına ve GPIO gerilimine uygun sürücü seç.", "Endüktif yük için flyback koruması ekle.", "Harici kaynakla kart arasında ortak GND kur."],
            "diagram": "Harici +V → motor → MOSFET D; MOSFET S → GND; GPIO → gate; flyback diyot: anot D’de, katot +V’de; kaynak ve kart GND’si ortaktır.",
            "code1": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(motorGate, HIGH); // yalnızca uygun MOSFET gate'i\\n  delay(1000);\\n  digitalWrite(motorGate, LOW);\\n  delay(1000);\\n}",
            "code2": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n  digitalWrite(motorGate, LOW); // yük başlangıçta kapalı\\n}\\n\\nvoid loop() {\\n  // Harici kaynak, uygun MOSFET ve flyback diyodu gerekir.\\n  digitalWrite(motorGate, HIGH);\\n  delay(250);\\n  digitalWrite(motorGate, LOW);\\n  delay(750);\\n}",
            "terms": [
                ("Mantık seviyeli MOSFET", "Mikrodenetleyicinin GPIO geriliminde düşük RDS(on) sağlayabilen MOSFET.", "Gate eşiği tam açılma demek değildir; uygun gerilimdeki RDS(on) değerini denetle.", "GPIO 3,3 V → MOSFET veri sayfası"),
                ("Flyback diyodu", "Endüktif yük kapanırken oluşan akıma alternatif yol sağlayan diyot.", "Motorun uçlarına paralel bağlanır ve normal beslemede ters yönde kalmalıdır.", "katot +V’de, anot MOSFET D’de"),
                ("Ortak toprak", "Ayrı kaynaklardaki gerilim ölçümlerini aynı referans noktasına bağlayan GND bağlantısı.", "GPIO sinyalinin gate’e göre doğru ölçülmesi için kart ve harici kaynak GND’si birleşir.", "kart GND ↔ kaynak GND"),
            ],
        },
        "en": {
            "title": "Switching loads with a transistor",
            "scene": "A microcontroller pin is not a motor driver: it is intended for a small control signal. A transistor lets that signal switch load current supplied by a separate power source.",
            "model": "Treat an N-channel MOSFET as an electronic switch: gate voltage changes conduction through the drain-source path. The GPIO controls the switch; it does not power the load. A motor or relay coil is inductive, so a protection diode provides a path for current when switching off.",
            "step1": "Start with a low-side switch: connect the motor's positive lead to a suitable external supply, its negative lead to MOSFET drain, and source to GND. Drive the gate from GPIO, choose a logic-level MOSFET, and connect the supply and board grounds.",
            "step2": "Place a flyback diode across an inductive load: cathode to positive supply, anode to the MOSFET drain. It gives the collapsing current a path at turn-off. Select both diode and MOSFET for the load's voltage and current.",
            "edge": "A MOSFET's gate threshold (VGS(th)) does not mean it is fully on at low resistance. Check RDS(on) at the board's GPIO voltage; an unsuitable MOSFET can overheat and fail to switch the load well.",
            "activity": "When the motor switches off, a brief voltage spike appears at the drain. Why does the flyback diode's cathode face the positive supply? Trace where the current tries to continue flowing.",
            "rules": ["Never power a motor or relay coil directly from GPIO.", "Choose a driver for the load current and GPIO voltage.", "Add flyback protection for inductive loads.", "Use a common ground between the external supply and controller."],
            "diagram": "External +V → motor → MOSFET D; MOSFET S → GND; GPIO → gate; flyback diode: anode at D, cathode at +V; supply and board grounds are common.",
            "code1": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(motorGate, HIGH); // suitable MOSFET gate only\\n  delay(1000);\\n  digitalWrite(motorGate, LOW);\\n  delay(1000);\\n}",
            "code2": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n  digitalWrite(motorGate, LOW); // keep load off at startup\\n}\\n\\nvoid loop() {\\n  // Requires an external supply, suitable MOSFET, and flyback diode.\\n  digitalWrite(motorGate, HIGH);\\n  delay(250);\\n  digitalWrite(motorGate, LOW);\\n  delay(750);\\n}",
            "terms": [
                ("Logic-level MOSFET", "A MOSFET designed to achieve low RDS(on) at a microcontroller's GPIO voltage.", "A gate threshold is not full enhancement; check RDS(on) at the actual gate voltage.", "GPIO 3.3 V → MOSFET datasheet"),
                ("Flyback diode", "A diode that provides a path for inductive-load current when the switch turns off.", "It is placed across the motor and normally reverse-biased during operation.", "cathode at +V, anode at MOSFET D"),
                ("Common ground", "A connection that gives separate power sources the same voltage reference.", "The controller and load-supply grounds must meet so the GPIO gate voltage is meaningful.", "board GND ↔ supply GND"),
            ],
        },
        "ru": {
            "title": "Управление нагрузкой с помощью транзистора",
            "scene": "Вывод микроконтроллера не является драйвером двигателя: он предназначен для небольшого управляющего сигнала. Транзистор позволяет этим сигналом переключать ток нагрузки от отдельного источника питания.",
            "model": "Представь N-канальный MOSFET электронным ключом: напряжение на gate меняет проводимость пути drain-source. GPIO управляет ключом, но не питает нагрузку. Двигатель и катушка реле индуктивны; защитный диод даёт току путь при выключении.",
            "step1": "Начни с ключа по нижней стороне: положительный вывод двигателя подключи к подходящему внешнему источнику, отрицательный — к drain MOSFET, source — к GND. Управляй gate от GPIO, выбери logic-level MOSFET и объедини земли источника и платы.",
            "step2": "Подключи flyback-диод параллельно индуктивной нагрузке: катод к плюсу питания, анод к drain MOSFET. При выключении он создаёт путь для затухающего тока. Выбирай диод и MOSFET с подходящими пределами напряжения и тока.",
            "edge": "Порог gate (VGS(th)) не означает, что MOSFET полностью открыт с малым сопротивлением. Проверь RDS(on) при напряжении GPIO платы; неподходящий транзистор перегреется и будет плохо переключать нагрузку.",
            "activity": "При выключении двигателя на drain появляется короткий выброс напряжения. Почему катод flyback-диода направлен к плюсу питания? Проследи путь, по которому стремится продолжить течь ток.",
            "rules": ["Не питай двигатель или катушку реле напрямую от GPIO.", "Подбирай драйвер по току нагрузки и напряжению GPIO.", "Для индуктивной нагрузки добавляй flyback-защиту.", "Объединяй GND внешнего источника и контроллера."],
            "diagram": "Внешний +V → двигатель → MOSFET D; MOSFET S → GND; GPIO → gate; flyback-диод: анод на D, катод на +V; земли питания и платы общие.",
            "code1": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n}\\n\\nvoid loop() {\\n  digitalWrite(motorGate, HIGH); // только gate подходящего MOSFET\\n  delay(1000);\\n  digitalWrite(motorGate, LOW);\\n  delay(1000);\\n}",
            "code2": "const uint8_t motorGate = 5;\\n\\nvoid setup() {\\n  pinMode(motorGate, OUTPUT);\\n  digitalWrite(motorGate, LOW); // при запуске нагрузка выключена\\n}\\n\\nvoid loop() {\\n  // Нужны внешний источник, подходящий MOSFET и flyback-диод.\\n  digitalWrite(motorGate, HIGH);\\n  delay(250);\\n  digitalWrite(motorGate, LOW);\\n  delay(750);\\n}",
            "terms": [
                ("MOSFET логического уровня", "MOSFET, способный иметь низкое RDS(on) при напряжении GPIO микроконтроллера.", "Порог gate не означает полного открытия; проверь RDS(on) при реальном напряжении.", "GPIO 3,3 В → datasheet MOSFET"),
                ("Flyback-диод", "Диод, создающий путь току индуктивной нагрузки при выключении ключа.", "Он подключается параллельно двигателю и обычно закрыт при штатном питании.", "катод на +V, анод на MOSFET D"),
                ("Общая земля", "Соединение, задающее общий уровень отсчёта напряжения для разных источников.", "Земли платы и внешнего питания должны соединяться, чтобы уровень GPIO на gate был определён.", "GND платы ↔ GND источника"),
            ],
        },
    },
}


HEADINGS = {
    "az": {
        "scene": "Səhnə",
        "model": "Zehni model",
        "stage1": "Mərhələ 1: sxemi qur",
        "stage2": "Mərhələ 2: hədləri və qorumanı yoxla",
        "edge": "Sərhəd halı",
        "activity": "Özün yoxla",
        "warning": "Yayğın səhv",
        "rules": "Yadda saxla",
        "terms": "İlk dəfə keçən termin və əmrlər",
    },
    "tr": {
        "scene": "Sahne",
        "model": "Zihinsel model",
        "stage1": "Aşama 1: devreyi kur",
        "stage2": "Aşama 2: sınırları ve korumayı denetle",
        "edge": "Sınır durumu",
        "activity": "Sen dene",
        "warning": "Yaygın hata",
        "rules": "Uygulanabilir kurallar",
        "terms": "İlk kez geçen terim ve komutlar",
    },
    "en": {
        "scene": "Scene",
        "model": "Mental model",
        "stage1": "Stage 1: build the path",
        "stage2": "Stage 2: check limits and protection",
        "edge": "Edge case",
        "activity": "Try it",
        "warning": "Common mistake",
        "rules": "Rules to keep",
        "terms": "Key terms and commands first introduced in this lesson",
    },
    "ru": {
        "scene": "Ситуация",
        "model": "Ментальная модель",
        "stage1": "Этап 1: собери путь",
        "stage2": "Этап 2: проверь пределы и защиту",
        "edge": "Граничный случай",
        "activity": "Попробуй",
        "warning": "Частая ошибка",
        "rules": "Практические правила",
        "terms": "Впервые встречающиеся термины и команды",
    },
}

SOURCES = {
    "electronics_diodes": [
        "https://learn.sparkfun.com/tutorials/diodes/all",
        "https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalwrite/",
    ],
    "electronics_transistors": [
        "https://learn.sparkfun.com/tutorials/transistors/all",
        "https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalwrite/",
    ],
}

QUIZ_ADDITIONS = {
    "electronics_diodes": {
        "az": [
            {
                "id": "q5",
                "prompt": "5 V mənbə, 2 V LED düşümü və 9 mA hədəf cərəyan üçün hansı standart rezistor hesablamaya ən yaxındır?",
                "options": ["470 Ω", "330 Ω", "220 Ω", "560 Ω"],
                "answer": "330 Ω",
                "explanation": "R = (5 − 2) / 0,009 ≈ 333 Ω; yaxın standart nominal 330 Ω-dur. Son seçimdə GPIO və LED hədlərini də yoxlamaq lazımdır.",
            },
            {
                "id": "q6",
                "prompt": "Eyni mənbə və LED ilə 330 Ω rezistoru 470 Ω ilə əvəz etdikdə cərəyan necə dəyişir?",
                "options": ["Artır", "Azalır", "Dəyişmir", "Tamamilə sıfırlanır"],
                "answer": "Azalır",
                "explanation": "LED üzərindəki gərginlik təxminən sabitdirsə, daha böyük ardıcıl müqavimət I = V/R münasibətinə görə cərəyanı azaldır.",
            },
        ],
        "tr": [
            {
                "id": "q5",
                "prompt": "5 V kaynak, 2 V LED düşümü ve 9 mA hedef akım için hangi standart direnç hesaplamaya en yakındır?",
                "options": ["470 Ω", "330 Ω", "220 Ω", "560 Ω"],
                "answer": "330 Ω",
                "explanation": "R = (5 − 2) / 0,009 ≈ 333 Ω; en yakın standart değer 330 Ω’dur. Son seçimde GPIO ve LED sınırları da denetlenmelidir.",
            },
            {
                "id": "q6",
                "prompt": "Aynı kaynak ve LED ile 330 Ω direnci 470 Ω ile değiştirirsen akım nasıl değişir?",
                "options": ["Artar", "Azalır", "Değişmez", "Tamamen sıfırlanır"],
                "answer": "Azalır",
                "explanation": "LED üzerindeki gerilim yaklaşık sabitse daha büyük seri direnç, I = V/R ilişkisi gereği akımı azaltır.",
            },
        ],
        "en": [
            {
                "id": "q5",
                "prompt": "For a 5 V source, a 2 V LED drop, and a 9 mA target, which standard resistor is closest to the estimate?",
                "options": ["470 Ω", "330 Ω", "220 Ω", "560 Ω"],
                "answer": "330 Ω",
                "explanation": "R = (5 − 2) / 0.009 ≈ 333 Ω, so 330 Ω is the nearest standard value. The GPIO and LED limits still need checking.",
            },
            {
                "id": "q6",
                "prompt": "With the same source and LED, what happens to current if a 330 Ω resistor is replaced by 470 Ω?",
                "options": ["It increases", "It decreases", "It stays the same", "It becomes exactly zero"],
                "answer": "It decreases",
                "explanation": "If the LED drop is approximately constant, a larger series resistance reduces current according to I = V/R.",
            },
        ],
        "ru": [
            {
                "id": "q5",
                "prompt": "Для источника 5 В, падения LED 2 В и целевого тока 9 мА какой стандартный резистор ближе всего к расчёту?",
                "options": ["470 Ω", "330 Ω", "220 Ω", "560 Ω"],
                "answer": "330 Ω",
                "explanation": "R = (5 − 2) / 0,009 ≈ 333 Ω, поэтому ближайший стандартный номинал — 330 Ω. Также нужно проверить пределы GPIO и LED.",
            },
            {
                "id": "q6",
                "prompt": "Что произойдёт с током, если при том же источнике и LED заменить резистор 330 Ω на 470 Ω?",
                "options": ["Он увеличится", "Он уменьшится", "Он не изменится", "Он станет равен нулю"],
                "answer": "Он уменьшится",
                "explanation": "Если падение LED примерно постоянно, большее последовательное сопротивление уменьшает ток согласно I = V/R.",
            },
        ],
    },
    "electronics_transistors": {
        "az": [
            {
                "id": "q5",
                "prompt": "MOSFET-i 3,3 V GPIO ilə idarə edəndə hansı göstərici onun yükü tam aça biləcəyini müəyyən etməyə kömək edir?",
                "options": ["Yalnız VGS(th)", "RDS(on)-un 3,3 V gate gərginliyində verilən qiyməti", "Korpusun rəngi", "Yalnız maksimum gate gərginliyi"],
                "answer": "RDS(on)-un 3,3 V gate gərginliyində verilən qiyməti",
                "explanation": "VGS(th) başlanğıc həddidir, aşağı müqavimətlə tam açılma zəmanəti deyil. Yükə uyğun seçim üçün real gate gərginliyindəki RDS(on)-a bax.",
            },
            {
                "id": "q6",
                "prompt": "Aşağı tərəfdən MOSFET ilə motoru söndürən flyback diodun istiqaməti necə olmalıdır?",
                "options": ["Anod qida müsbətinə, katod drenaja", "Katod qida müsbətinə, anod drenaja", "Diod gate ilə GND arasında", "Diod çıxarılmalıdır"],
                "answer": "Katod qida müsbətinə, anod drenaja",
                "explanation": "Normal iş zamanı diod əks istiqamətdə qalır; açar söndürüləndə induktiv cərəyan üçün yol yaradır.",
            },
        ],
        "tr": [
            {
                "id": "q5",
                "prompt": "Bir MOSFET’i 3,3 V GPIO ile sürerken yükü tam anahtarlayabileceğini anlamak için hangi değer yararlıdır?",
                "options": ["Yalnızca VGS(th)", "3,3 V gate gerilimindeki RDS(on) değeri", "Gövde rengi", "Yalnızca en yüksek gate gerilimi"],
                "answer": "3,3 V gate gerilimindeki RDS(on) değeri",
                "explanation": "VGS(th) başlangıç eşiğidir; düşük dirençle tam açılmayı garanti etmez. Yüke uygun seçim için gerçek gate gerilimindeki RDS(on) değerine bak.",
            },
            {
                "id": "q6",
                "prompt": "Alçak taraftaki MOSFET ile motoru kapatırken flyback diyodu hangi yönde bağlanmalıdır?",
                "options": ["Anot kaynak artısına, katot drain’e", "Katot kaynak artısına, anot drain’e", "Diyot gate ile GND arasına", "Diyot devreden çıkarılmalı"],
                "answer": "Katot kaynak artısına, anot drain’e",
                "explanation": "Normal çalışmada diyot ters polarmalıdır; anahtar kapanırken endüktif akım için bir yol sağlar.",
            },
        ],
        "en": [
            {
                "id": "q5",
                "prompt": "When driving a MOSFET from a 3.3 V GPIO, which value helps establish whether it can switch the load fully?",
                "options": ["VGS(th) alone", "RDS(on) specified at a 3.3 V gate voltage", "The package color", "Maximum gate voltage alone"],
                "answer": "RDS(on) specified at a 3.3 V gate voltage",
                "explanation": "VGS(th) is a turn-on threshold, not a guarantee of low-resistance enhancement. Check RDS(on) at the actual gate voltage.",
            },
            {
                "id": "q6",
                "prompt": "How should a flyback diode be oriented when a low-side MOSFET switches a motor?",
                "options": ["Anode to supply positive, cathode to drain", "Cathode to supply positive, anode to drain", "Between gate and ground", "It should be omitted"],
                "answer": "Cathode to supply positive, anode to drain",
                "explanation": "The diode is reverse-biased during normal operation and provides a path for inductive current when the switch turns off.",
            },
        ],
        "ru": [
            {
                "id": "q5",
                "prompt": "Какой параметр помогает понять, сможет ли MOSFET полностью переключать нагрузку при управлении от GPIO 3,3 В?",
                "options": ["Только VGS(th)", "RDS(on), указанное для напряжения gate 3,3 В", "Цвет корпуса", "Только максимальное напряжение gate"],
                "answer": "RDS(on), указанное для напряжения gate 3,3 В",
                "explanation": "VGS(th) — порог начала проводимости, а не гарантия малого сопротивления. Проверь RDS(on) при реальном напряжении gate.",
            },
            {
                "id": "q6",
                "prompt": "Как ориентировать flyback-диод при переключении двигателя MOSFET по нижней стороне?",
                "options": ["Анод к плюсу питания, катод к drain", "Катод к плюсу питания, анод к drain", "Между gate и землёй", "Диод не нужен"],
                "answer": "Катод к плюсу питания, анод к drain",
                "explanation": "При обычной работе диод закрыт, а при выключении ключа создаёт путь для индуктивного тока.",
            },
        ],
    },
}

TERM_IDS = {
    "electronics_diodes": ("embedded-forward-voltage-drop", "embedded-reverse-voltage", "embedded-current-limiting-resistor"),
    "electronics_transistors": ("embedded-logic-level-mosfet", "embedded-flyback-diode", "embedded-common-ground"),
}


def heading(text):
    return {"type": "text", "text": text + "\n", "bold": True}


def update_glossary(locale, terms):
    path = ROOT / "courses" / "embedded" / locale / "dictionary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [entry for section in data.get("sections", []) for entry in section.get("entries", [])]
    known = {entry.get("term", "").casefold() for entry in entries}
    section = next((item for item in data.get("sections", []) if item.get("id") == "course-glossary"), data["sections"][0])
    for term, short, detail, example in terms:
        if term.casefold() not in known:
            section.setdefault("entries", []).append({
                "term": term,
                "kind": "technical term",
                "short": short,
                "detail": detail,
                "example": example,
            })
            known.add(term.casefold())
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_quizzes():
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
            spans = [
                heading(f"{HEADINGS[locale]['scene']}: {content['title']}"),
                {"type": "text", "text": content["scene"] + "\n\n"},
                {
                    "type": "detail",
                    "title": HEADINGS[locale]["model"],
                    "text": content["model"],
                },
                {
                    "type": "diagram",
                    "id": f"{stem}_mental_model_{locale}",
                    "caption": content["diagram"],
                    "alt": content["diagram"],
                },
                heading(HEADINGS[locale]["stage1"]),
                {"type": "code", "language": "cpp", "code": content["code1"].replace("\\n", "\n"), "showCopyButton": True},
                {"type": "text", "text": content["step1"] + "\n\n"},
                heading(HEADINGS[locale]["stage2"]),
                {"type": "code", "language": "cpp", "code": content["code2"].replace("\\n", "\n"), "showCopyButton": True},
                {"type": "text", "text": content["step2"] + "\n\n"},
                {"type": "detail", "title": HEADINGS[locale]["edge"], "text": content["edge"]},
                {"type": "tip", "title": HEADINGS[locale]["activity"], "text": content["activity"]},
                {"type": "warning", "title": HEADINGS[locale]["warning"], "text": content["edge"]},
                heading(HEADINGS[locale]["rules"]),
                {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"},
                *retained_images,
                heading(HEADINGS[locale]["terms"]),
                {"type": "text", "text": "\n".join(f"{term} — {short}" for term, short, _, _ in content["terms"]) + "\n"},
            ]
            data["spans"] = spans
            data["sources"] = SOURCES[stem]
            data["firstUseTerms"] = list(TERM_IDS[stem])
            data["estimatedMinutes"] = 16
            data["visual_description"] = content["diagram"]
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            update_glossary(locale, content["terms"])
    update_quizzes()


if __name__ == "__main__":
    rewrite()
