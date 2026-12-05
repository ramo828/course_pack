import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")

TOPICS = {
    "arduino_analog_read_adc": {
        "az": {
            "title": "analogRead və ADC: xam dəyərdən gərginliyə",
            "scene": "Potensiometrin mövqeyini oxuyub mühərrik sürətinə çevirmək istəyirsən. `analogRead()` ədəd qaytarır, amma bu ədəd özü-özlüyündə volt və ya sensor ölçüsü deyil; lövhənin ADC diapazonu və sensorun xarakteristikası ilə mənalandırılmalıdır.",
            "model": "ADC davamlı giriş gərginliyini sonlu sayda rəqəmsal pilləyə kvantlaşdırır. 10-bit UNO nümunəsində 0–1023 aralığında 1024 kod var. Eyni kod ESP32-də eyni gərginlik demək olmaya bilər: həllolma, istinad və attenuation ayarı hədəfə bağlıdır.",
            "step1": "Əvvəlcə xam kodu oxu və Serial-da müşahidə et. Potensiometr çevrildikcə ədəd dəyişir, lakin bu addım onu hələ volt və ya temperatur etmir.",
            "step2": "Yalnız 10-bit Arduino UNO və 5 V analog reference fərziyyəsi ilə `voltage = raw * 5.0 / 1023.0` hesabla. Termistor kimi sensor üçün temperatur almaqdan ötrü əlavə bölücü modeli və kalibrləmə əyrisi lazımdır.",
            "edge": "ESP32 ADC pininə 5 V tətbiq etmə. Hətta xam kod eyni olsa belə, istinad, attenuation, qeyri-xətti xəta və sensor kalibrləməsi dəyişə bilər; lövhə və Arduino core sənədlərini yoxla.",
            "activity": "UNO-da 10-bit oxunuş 512 qaytarırsa, 5 V reference fərziyyəsi ilə təxmini gərginlik nədir? 0–1023 ölçü şkalasını istifadə et.",
            "rules": ["Xam ADC kodunu birbaşa fiziki vahid sayma.", "Həllolma, pin və istinad gərginliyini hədəf lövhəyə görə seç.", "Gərginlikdən sensor vahidinə keçid üçün sensor modelini və kalibrləməni əlavə et.", "ADC pininin maksimum gərginliyini aşma."],
            "diagram": "Sensor gərginliyi → ADC diapazonu/ref → kvantlaşdırılmış raw kod → gərginlik hesabı → sensorun kalibrlənmiş vahidi.",
            "code1": "const int sensorPin = A0;\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  Serial.println(raw); // xam kod, volt deyil\\n  delay(200);\\n}",
            "code2": "const int sensorPin = A0;\\nconstexpr float referenceV = 5.0; // UNO nümunəsi\\nconstexpr float maxAdcCode = 1023.0; // 10-bit\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const float voltage = raw * referenceV / maxAdcCode;\\n  Serial.println(voltage);\\n  delay(200);\\n}",
            "terms": [
                ("ADC (analoq-rəqəmsal çevirici)", "Giriş gərginliyini rəqəmsal kodlardan birinə çevirən periferiya.", "analogRead xam kod qaytarır; diapazon və reference lövhəyə bağlıdır.", "analogRead(A0)"),
                ("ADC həllolması", "ADC-nin təmsil edə bildiyi fərqli kodların sayını müəyyən edən bit eni.", "10-bit nümunədə 2^10 = 1024 kod, yəni 0–1023 aralığı var.", "10-bit → 0…1023"),
                ("İstinad gərginliyi", "ADC kodunun yuxarı həddini gərginliyə bağlayan ölçü istinadı.", "Raw kodu volta çevirmək üçün faktiki reference bilinməlidir.", "voltage ≈ raw × Vref / maxCode"),
            ],
        },
        "tr": {
            "title": "analogRead ve ADC: ham değerden gerilime",
            "scene": "Potansiyometrenin konumunu okuyup motor hızına dönüştürmek istiyorsun. `analogRead()` bir sayı verir; fakat sayı tek başına volt veya sensör ölçümü değildir. Kartın ADC aralığı ve sensörün davranışıyla yorumlanmalıdır.",
            "model": "ADC sürekli giriş gerilimini sonlu sayıda dijital basamağa kuantalar. 10 bitlik UNO örneğinde 0–1023 aralığında 1024 kod vardır. Aynı kod ESP32’de aynı gerilimi göstermeyebilir; çözünürlük, referans ve attenuation hedefe bağlıdır.",
            "step1": "Önce ham kodu oku ve Serial’da gözlemle. Potansiyometre çevrildikçe sayı değişir, ancak bu adım onu henüz gerilim veya sıcaklık yapmaz.",
            "step2": "Yalnızca 10 bit Arduino UNO ve 5 V analog referans varsayımıyla `voltage = raw * 5.0 / 1023.0` hesapla. Termistör gibi bir sensörden sıcaklık bulmak için ayrıca bölücü modeli ve kalibrasyon eğrisi gerekir.",
            "edge": "ESP32 ADC pinine 5 V uygulama. Ham kod aynı olsa bile referans, attenuation, doğrusal olmama ve sensör kalibrasyonu farklı olabilir; kart ve Arduino core belgelerini denetle.",
            "activity": "UNO’da 10 bitlik okuma 512 ise, 5 V referans varsayımıyla yaklaşık gerilim nedir? 0–1023 ölçeğini kullan.",
            "rules": ["Ham ADC kodunu doğrudan fiziksel birim sayma.", "Çözünürlük, pin ve referans gerilimini hedef karta göre belirle.", "Sensör birimine dönüşüm için sensör modelini ve kalibrasyonu ekle.", "ADC pininin en yüksek gerilimini aşma."],
            "diagram": "Sensör gerilimi → ADC aralığı/referans → kuantalanmış ham kod → gerilim hesabı → kalibre edilmiş sensör birimi.",
            "code1": "const int sensorPin = A0;\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  Serial.println(raw); // ham kod, volt değil\\n  delay(200);\\n}",
            "code2": "const int sensorPin = A0;\\nconstexpr float referenceV = 5.0; // UNO örneği\\nconstexpr float maxAdcCode = 1023.0; // 10 bit\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const float voltage = raw * referenceV / maxAdcCode;\\n  Serial.println(voltage);\\n  delay(200);\\n}",
            "terms": [
                ("ADC (analog-dijital dönüştürücü)", "Giriş gerilimini dijital kodlardan birine dönüştüren çevre birimi.", "analogRead ham kod verir; aralık ve referans karta bağlıdır.", "analogRead(A0)"),
                ("ADC çözünürlüğü", "ADC’nin temsil edebildiği farklı kod sayısını belirleyen bit genişliği.", "10 bitlik örnekte 2^10 = 1024 kod, yani 0–1023 aralığı vardır.", "10 bit → 0…1023"),
                ("Referans gerilimi", "ADC kodunun üst sınırını gerilime bağlayan ölçüm referansı.", "Ham kodu volta çevirmek için gerçek referansı bilmek gerekir.", "voltage ≈ raw × Vref / maxCode"),
            ],
        },
        "en": {
            "title": "analogRead and ADC: from raw code to voltage",
            "scene": "You want to read a potentiometer position and map it to motor speed. `analogRead()` returns a number, but that number is not volts or a sensor measurement by itself; interpret it using the target board's ADC range and the sensor's behavior.",
            "model": "An ADC quantizes a continuous input voltage into a finite set of digital codes. A 10-bit UNO example has 1024 codes, 0–1023. The same code on an ESP32 may not represent the same voltage because resolution, reference, and attenuation are target-specific.",
            "step1": "Read the raw code first and observe it over Serial. Turning the potentiometer changes the number, but this step does not yet convert it to volts or temperature.",
            "step2": "Only for a 10-bit Arduino UNO with a 5 V analog reference, estimate `voltage = raw * 5.0 / 1023.0`. A thermistor needs an additional divider model and calibration curve before the reading can represent temperature.",
            "edge": "Never apply 5 V directly to an ESP32 ADC pin. Even when raw codes look similar, reference, attenuation, nonlinearity, and sensor calibration can differ; check the board and Arduino core documentation.",
            "activity": "A 10-bit UNO reading is 512. Assuming a 5 V reference, what is the approximate input voltage? Use the 0–1023 scale.",
            "rules": ["Do not treat a raw ADC code as a physical unit.", "Choose resolution, pin, and reference for the target board.", "Use the sensor model and calibration to convert voltage to a physical quantity.", "Stay within the ADC pin's maximum voltage."],
            "diagram": "Sensor voltage → ADC range/reference → quantized raw code → voltage calculation → calibrated sensor unit.",
            "code1": "const int sensorPin = A0;\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  Serial.println(raw); // raw code, not volts\\n  delay(200);\\n}",
            "code2": "const int sensorPin = A0;\\nconstexpr float referenceV = 5.0; // UNO example\\nconstexpr float maxAdcCode = 1023.0; // 10-bit\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const float voltage = raw * referenceV / maxAdcCode;\\n  Serial.println(voltage);\\n  delay(200);\\n}",
            "terms": [
                ("ADC (analog-to-digital converter)", "A peripheral that converts an input voltage into one of a finite set of digital codes.", "analogRead returns a raw code; its range and reference depend on the board.", "analogRead(A0)"),
                ("ADC resolution", "The bit width that determines how many distinct codes an ADC can represent.", "A 10-bit example has 2^10 = 1024 codes, or 0–1023.", "10-bit → 0…1023"),
                ("Reference voltage", "The voltage reference that maps the ADC code range to an input voltage range.", "The actual reference is needed to convert a raw count to volts.", "voltage ≈ raw × Vref / maxCode"),
            ],
        },
        "ru": {
            "title": "analogRead и ADC: от сырого кода к напряжению",
            "scene": "Нужно считать положение потенциометра и преобразовать его в скорость двигателя. `analogRead()` возвращает число, но само по себе оно не является ни вольтами, ни измерением датчика; интерпретируй его по диапазону ADC платы и характеристике датчика.",
            "model": "ADC квантует непрерывное входное напряжение в конечный набор цифровых кодов. В примере UNO с 10 битами доступно 1024 кода: 0–1023. Тот же код ESP32 может соответствовать другому напряжению: разрешение, опорное напряжение и attenuation зависят от цели.",
            "step1": "Сначала считай сырой код и наблюдай его в Serial. При повороте потенциометра число меняется, но это ещё не переводит его в вольты или температуру.",
            "step2": "Только для Arduino UNO с 10-битным ADC и опорным напряжением 5 В оцени `voltage = raw * 5.0 / 1023.0`. Для температуры по термистору дополнительно нужны модель делителя и калибровочная зависимость.",
            "edge": "Не подавай 5 В напрямую на вход ADC ESP32. Даже при похожих сырых кодах могут отличаться опорное напряжение, attenuation, нелинейность и калибровка датчика; сверяйся с документацией платы и Arduino core.",
            "activity": "10-битный ADC UNO вернул 512. Каково примерное входное напряжение при опорном 5 В? Используй шкалу 0–1023.",
            "rules": ["Не считай сырой код ADC физической единицей.", "Выбирай разрешение, вывод и опорное напряжение для целевой платы.", "Для перевода напряжения в величину датчика используй его модель и калибровку.", "Не превышай максимальное напряжение вывода ADC."],
            "diagram": "Напряжение датчика → диапазон/опора ADC → квантованный код → расчёт напряжения → калиброванная единица датчика.",
            "code1": "const int sensorPin = A0;\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  Serial.println(raw); // сырой код, не вольты\\n  delay(200);\\n}",
            "code2": "const int sensorPin = A0;\\nconstexpr float referenceV = 5.0; // пример UNO\\nconstexpr float maxAdcCode = 1023.0; // 10 бит\\n\\nvoid setup() {\\n  Serial.begin(115200);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const float voltage = raw * referenceV / maxAdcCode;\\n  Serial.println(voltage);\\n  delay(200);\\n}",
            "terms": [
                ("ADC (аналого-цифровой преобразователь)", "Периферия, преобразующая входное напряжение в один из цифровых кодов.", "analogRead возвращает сырой код; диапазон и опора зависят от платы.", "analogRead(A0)"),
                ("Разрешение ADC", "Ширина в битах, определяющая число различных кодов преобразователя.", "В примере 10 бит дают 2^10 = 1024 кода, то есть 0–1023.", "10 бит → 0…1023"),
                ("Опорное напряжение", "Напряжение, связывающее диапазон кодов ADC с входным диапазоном.", "Для перевода сырого кода в вольты нужно знать фактическую опору.", "voltage ≈ raw × Vref / maxCode"),
            ],
        },
    },
    "arduino_arduino_analog_pwm": {
        "az": {
            "title": "ADC və PWM: sensor oxunuşundan LED parlaqlığına",
            "scene": "İşıq sensoru qaranlıqda aşağı, işıqda yüksək qiymət verir; həmin qiymətlə LED parlaqlığını dəyişmək istəyirsən. Giriş ölçmə və çıxış idarəetməsi iki ayrı çevirmədir: ADC gərginliyi rəqəmsallaşdırır, PWM isə rəqəmsal çıxışın HIGH vaxtını dəyişir.",
            "model": "PWM həqiqi analoq gərginlik yaratmaya bilər: pin sürətlə HIGH və LOW arasında keçid edir. Duty cycle periodun HIGH olan payıdır. LED-in gördüyü orta enerji parlaqlığa təsir edir; ADC və PWM diapazonları/ayaqları lövhəyə görə fərqlənir.",
            "step1": "Əvvəl ADC-dən xam oxunuş al və onu UNO-nun 0–1023 şkalasından PWM-in 0–255 aralığına xətti xəritələ. Xəritələmə fiziki vahid deyil, sadəcə iki rəqəm diapazonunu uyğunlaşdırır.",
            "step2": "UNO nümunəsində PWM dəstəkləyən D9 çıxışını `analogWrite()` ilə idarə et. Aşağı oxunuş az duty cycle, yüksək oxunuş isə daha çox HIGH vaxtı yaradır. ESP32 və başqa lövhələrdə PWM kanalı, tezliyi və aralığı dəyişə bilər.",
            "edge": "PWM çıxışını LED-ə qoşanda ardıcıl rezistor istifadə et. PWM-i DAC ilə qarışdırma: osiloskopda impulslar görünür; başqa dövrənin orta gərginlik görməsi üçün filtr tələb oluna bilər.",
            "activity": "PWM periodu 1 ms, HIGH müddəti 250 µs olsa, duty cycle neçə faizdir? Bu 0–255 UNO analogWrite şkalasında təxminən hansı qiymətə uyğundur?",
            "rules": ["ADC girişini lövhənin sənədləşdirilmiş diapazonuna görə oxu.", "Xam ADC şkalasını PWM şkalasına açıq şəkildə uyğunlaşdır.", "Yalnız PWM dəstəkləyən çıxış pinindən istifadə et.", "PWM-in impuls olduğunu, DAC gərginliyi olmadığını unutma."],
            "diagram": "sensor → analogRead (0…1023) → xəritələmə (0…255) → PWM duty cycle → LED parlaqlığı.",
            "code1": "const int sensorPin = A0;\\nconst int ledPin = 9; // UNO-da PWM pini\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int duty = map(raw, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "code2": "const int sensorPin = A0;\\nconst int ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int bounded = constrain(raw, 0, 1023);\\n  const int duty = map(bounded, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "terms": [
                ("PWM (impuls eninin modulyasiyası)", "Rəqəmsal çıxışın HIGH və LOW müddətlərini period ərzində dəyişən idarəetmə üsulu.", "LED parlaqlığını duty cycle ilə dəyişir, amma çıxış dalğa forması rəqəmsal impulsdur.", "analogWrite(9, 128);"),
                ("Duty cycle", "PWM periodunda siqnalın HIGH olduğu vaxtın faizlə payı.", "Daha böyük duty cycle LED-in orta aldığı enerjini artırır.", "250 µs / 1000 µs = 25%"),
                ("DAC", "Rəqəmsal kodu analoq gərginliyə çevirən rəqəmsal-analoq çevirici.", "PWM özü DAC deyil; sabit analoq səviyyə üçün DAC və ya uyğun filtr lazımdır.", "DAC output ≠ raw PWM"),
            ],
        },
        "tr": {
            "title": "ADC ve PWM: sensör okumasından LED parlaklığına",
            "scene": "Işık sensörü karanlıkta düşük, aydınlıkta yüksek değer veriyor; bu değerle LED parlaklığını değiştirmek istiyorsun. Giriş ölçümü ve çıkış kontrolü iki ayrı dönüşümdür: ADC gerilimi sayısallaştırır, PWM ise dijital çıkışın HIGH süresini ayarlar.",
            "model": "PWM gerçek bir analog gerilim üretmeyebilir: pin hızla HIGH ve LOW arasında geçiş yapar. Duty cycle, bir periyodun HIGH olan bölümüdür. LED’in aldığı ortalama enerji parlaklığını etkiler; ADC ve PWM aralıkları/pinleri karta göre değişir.",
            "step1": "Önce ADC’den ham okuma al ve UNO’nun 0–1023 ölçeğini PWM’in 0–255 aralığına doğrusal eşle. Bu eşleme fiziksel birim değildir; yalnızca iki sayısal aralığı birbirine uyarlar.",
            "step2": "UNO örneğinde PWM destekli D9 çıkışını `analogWrite()` ile sür. Düşük okuma daha küçük duty cycle, yüksek okuma ise daha uzun HIGH süresi üretir. ESP32 ve diğer kartlarda PWM kanalı, frekansı ve aralığı değişebilir.",
            "edge": "PWM çıkışını LED’e bağlarken seri direnç kullan. PWM’i DAC ile karıştırma: osiloskopta darbeler görülür; başka bir devrenin ortalama gerilim görmesi için filtre gerekebilir.",
            "activity": "PWM periyodu 1 ms ve HIGH süresi 250 µs ise duty cycle yüzde kaçtır? UNO’nun 0–255 analogWrite ölçeğinde yaklaşık hangi değere karşılık gelir?",
            "rules": ["ADC girişini kartın belgelenmiş aralığında oku.", "Ham ADC ölçeğini PWM aralığına açıkça eşle.", "Yalnızca PWM destekleyen çıkış pinini kullan.", "PWM’in darbe olduğunu, DAC gerilimi olmadığını hatırla."],
            "diagram": "sensör → analogRead (0…1023) → eşleme (0…255) → PWM duty cycle → LED parlaklığı.",
            "code1": "const int sensorPin = A0;\\nconst int ledPin = 9; // UNO'da PWM pini\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int duty = map(raw, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "code2": "const int sensorPin = A0;\\nconst int ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int bounded = constrain(raw, 0, 1023);\\n  const int duty = map(bounded, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "terms": [
                ("PWM (darbe genişliği modülasyonu)", "Bir periyot içindeki HIGH ve LOW sürelerini değiştirerek dijital çıkışı denetleme yöntemi.", "Duty cycle ile LED parlaklığını değiştirir; çıkış dalga biçimi dijital darbedir.", "analogWrite(9, 128);"),
                ("Duty cycle", "PWM periyodunda sinyalin HIGH kaldığı sürenin yüzde oranı.", "Duty cycle yükseldikçe LED’in ortalama aldığı enerji artar.", "250 µs / 1000 µs = 25%"),
                ("DAC", "Dijital kodu analog gerilime dönüştüren sayısal-analog dönüştürücü.", "PWM tek başına DAC değildir; sabit analog seviye için DAC veya uygun filtre gerekir.", "DAC output ≠ raw PWM"),
            ],
        },
        "en": {
            "title": "ADC and PWM: map a sensor reading to LED brightness",
            "scene": "A light sensor reads low in darkness and high in bright light; you want that reading to control LED brightness. Input measurement and output control are separate conversions: an ADC digitizes voltage, while PWM changes how long a digital output stays HIGH.",
            "model": "PWM may not produce a true analog voltage: the pin switches rapidly between HIGH and LOW. Duty cycle is the fraction of each period spent HIGH. The LED responds to average delivered energy; ADC and PWM ranges and pins depend on the board.",
            "step1": "Read the ADC first, then linearly map the UNO's 0–1023 range to PWM's 0–255 range. This mapping is not a physical unit; it only aligns two numeric scales.",
            "step2": "For the UNO example, drive PWM-capable pin D9 with `analogWrite()`. A lower reading gives a smaller duty cycle; a higher reading keeps the pin HIGH longer. ESP32 and other boards may use different PWM channels, frequencies, and ranges.",
            "edge": "Use a series resistor with the LED. Do not confuse PWM with a DAC: an oscilloscope shows pulses, and another circuit may need a filter to observe an average voltage.",
            "activity": "If a PWM period is 1 ms and its HIGH time is 250 µs, what is the duty cycle? About what value is that on the UNO's 0–255 analogWrite scale?",
            "rules": ["Read the ADC within the board's documented range.", "Explicitly map the raw ADC scale to the PWM range.", "Use an output pin that supports PWM on the target board.", "Remember that PWM is a pulse train, not a DAC voltage."],
            "diagram": "sensor → analogRead (0…1023) → map (0…255) → PWM duty cycle → LED brightness.",
            "code1": "const int sensorPin = A0;\\nconst int ledPin = 9; // PWM-capable on UNO\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int duty = map(raw, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "code2": "const int sensorPin = A0;\\nconst int ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int bounded = constrain(raw, 0, 1023);\\n  const int duty = map(bounded, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "terms": [
                ("PWM (pulse-width modulation)", "A method of controlling a digital output by changing its HIGH and LOW times within each period.", "It varies LED brightness by duty cycle, while the output waveform remains digital pulses.", "analogWrite(9, 128);"),
                ("Duty cycle", "The percentage of a PWM period for which the signal is HIGH.", "A higher duty cycle increases the LED's average delivered energy.", "250 µs / 1000 µs = 25%"),
                ("DAC", "A digital-to-analog converter that maps a digital code to an analog voltage.", "PWM is not itself a DAC; a DAC or suitable filter is needed for a steady analog level.", "DAC output ≠ raw PWM"),
            ],
        },
        "ru": {
            "title": "ADC и PWM: от показания датчика к яркости LED",
            "scene": "Датчик света выдаёт низкое значение в темноте и высокое на свету; этим значением нужно управлять яркостью LED. Измерение входа и управление выходом — разные преобразования: ADC оцифровывает напряжение, а PWM меняет длительность уровня HIGH на цифровом выводе.",
            "model": "PWM может не создавать настоящее аналоговое напряжение: вывод быстро переключается между HIGH и LOW. Duty cycle — доля периода, в течение которой сигнал HIGH. LED реагирует на среднюю энергию; диапазоны и выводы ADC/PWM зависят от платы.",
            "step1": "Сначала считай ADC, затем линейно сопоставь диапазон UNO 0–1023 с PWM 0–255. Это сопоставление не является физической единицей, оно лишь связывает две числовые шкалы.",
            "step2": "В примере для UNO управляй поддерживающим PWM выводом D9 через `analogWrite()`. Низкое показание даёт меньший duty cycle, высокое — более длительный уровень HIGH. На ESP32 и других платах канал, частота и диапазон PWM могут отличаться.",
            "edge": "Подключай LED через последовательный резистор. Не путай PWM с DAC: осциллограф покажет импульсы; другой схеме может понадобиться фильтр, чтобы получить среднее напряжение.",
            "activity": "Если период PWM равен 1 мс, а уровень HIGH длится 250 мкс, чему равен duty cycle? Какое это примерно значение на шкале UNO analogWrite 0–255?",
            "rules": ["Считывай ADC в пределах, указанных для платы.", "Явно сопоставляй сырую шкалу ADC с диапазоном PWM.", "Используй вывод с поддержкой PWM на целевой плате.", "Помни: PWM — последовательность импульсов, а не напряжение DAC."],
            "diagram": "датчик → analogRead (0…1023) → сопоставление (0…255) → duty cycle PWM → яркость LED.",
            "code1": "const int sensorPin = A0;\\nconst int ledPin = 9; // PWM вывод UNO\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int duty = map(raw, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "code2": "const int sensorPin = A0;\\nconst int ledPin = 9;\\n\\nvoid setup() {\\n  pinMode(ledPin, OUTPUT);\\n}\\n\\nvoid loop() {\\n  const int raw = analogRead(sensorPin);\\n  const int bounded = constrain(raw, 0, 1023);\\n  const int duty = map(bounded, 0, 1023, 0, 255);\\n  analogWrite(ledPin, duty);\\n}",
            "terms": [
                ("PWM (широтно-импульсная модуляция)", "Способ управления цифровым выходом через изменение длительности HIGH и LOW в периоде.", "Duty cycle меняет яркость LED, хотя форма сигнала остаётся цифровыми импульсами.", "analogWrite(9, 128);"),
                ("Duty cycle", "Процент периода PWM, в течение которого сигнал находится в HIGH.", "Увеличение duty cycle повышает среднюю энергию, поступающую к LED.", "250 мкс / 1000 мкс = 25%"),
                ("DAC", "Цифро-аналоговый преобразователь, переводящий код в аналоговое напряжение.", "PWM сам по себе не DAC; для постоянного уровня нужен DAC или подходящий фильтр.", "DAC output ≠ raw PWM"),
            ],
        },
    },
}

QUIZ_ADDITIONS = {
    "arduino_analog_read_adc": {
        "az": [
            {"id": "q5", "prompt": "UNO-da 10-bit ADC 512 xam kodu qaytarır. 5 V reference fərziyyəsi ilə giriş gərginliyi təxminən neçə voltdur?", "options": ["0,50 V", "1,25 V", "2,50 V", "5,00 V"], "answer": "2,50 V", "explanation": "Gərginlik təxminən 512 × 5 / 1023 = 2,50 V alınır; başqa lövhədə reference və həllolma fərqli ola bilər."},
            {"id": "q6", "prompt": "analogRead() nəticəsini temperatur kimi istifadə etmək üçün əlavə nə lazımdır?", "options": ["Yalnız xam kodu 100-ə bölmək", "ADC diapazonu/reference və sensorun kalibrləmə münasibəti", "LED-in duty cycle-ı", "Serial baud rate-i"], "answer": "ADC diapazonu/reference və sensorun kalibrləmə münasibəti", "explanation": "ADC kodu əvvəlcə düzgün gərginlik şkalasına çevrilir; temperatur üçün sensorun transfer modeli və kalibrləmə də tələb olunur."},
        ],
        "tr": [
            {"id": "q5", "prompt": "UNO’daki 10 bit ADC 512 ham kodunu veriyor. 5 V referans varsayımıyla giriş gerilimi yaklaşık kaç volttur?", "options": ["0,50 V", "1,25 V", "2,50 V", "5,00 V"], "answer": "2,50 V", "explanation": "Gerilim yaklaşık 512 × 5 / 1023 = 2,50 V olur; başka kartlarda referans ve çözünürlük değişebilir."},
            {"id": "q6", "prompt": "analogRead() sonucunu sıcaklık olarak kullanmak için ayrıca ne gerekir?", "options": ["Yalnızca ham kodu 100’e bölmek", "ADC aralığı/referansı ve sensörün kalibrasyon ilişkisi", "LED duty cycle’ı", "Seri baud hızı"], "answer": "ADC aralığı/referansı ve sensörün kalibrasyon ilişkisi", "explanation": "ADC kodu önce doğru gerilim ölçeğine çevrilir; sıcaklık için sensörün aktarım modeli ve kalibrasyonu da gerekir."},
        ],
        "en": [
            {"id": "q5", "prompt": "A 10-bit UNO ADC returns raw code 512. Assuming a 5 V reference, what is the approximate input voltage?", "options": ["0.50 V", "1.25 V", "2.50 V", "5.00 V"], "answer": "2.50 V", "explanation": "The estimate is 512 × 5 / 1023 ≈ 2.50 V; another board may use a different reference and resolution."},
            {"id": "q6", "prompt": "What else is needed before using an `analogRead()` result as temperature?", "options": ["Only divide the raw code by 100", "The ADC range/reference and the sensor's calibration relationship", "The LED duty cycle", "The Serial baud rate"], "answer": "The ADC range/reference and the sensor's calibration relationship", "explanation": "First map the ADC code to the right voltage scale, then apply the sensor's transfer model and calibration to obtain temperature."},
        ],
        "ru": [
            {"id": "q5", "prompt": "10-битный ADC UNO вернул код 512. Каково примерное входное напряжение при опоре 5 В?", "options": ["0,50 В", "1,25 В", "2,50 В", "5,00 В"], "answer": "2,50 В", "explanation": "Оценка равна 512 × 5 / 1023 ≈ 2,50 В; у другой платы опора и разрешение могут отличаться."},
            {"id": "q6", "prompt": "Что ещё нужно, чтобы использовать результат analogRead() как температуру?", "options": ["Только разделить сырой код на 100", "Диапазон/опора ADC и калибровочная зависимость датчика", "Duty cycle LED", "Скорость Serial"], "answer": "Диапазон/опора ADC и калибровочная зависимость датчика", "explanation": "Сначала код ADC переводят в правильную шкалу напряжения, затем применяют модель и калибровку датчика."},
        ],
    },
    "arduino_arduino_analog_pwm": {
        "az": [
            {"id": "arduino_arduino_analog_pwm_1", "prompt": "PWM çıxışının HIGH olduğu vaxtın perioda nisbəti nə adlanır?", "options": ["ADC reference", "Duty cycle", "Kvantlaşdırma", "GPIO ünvanı"], "answer": "Duty cycle", "explanation": "Duty cycle periodda siqnalın HIGH qaldığı faizi göstərir və LED-in orta aldığı enerjiyə təsir edir."},
            {"id": "arduino_arduino_analog_pwm_2", "prompt": "UNO-da analogRead() 0–1023, analogWrite() isə 0–255 aralığında işləyirsə, uyğunlaşdırma nə üçün lazımdır?", "options": ["ADC xam kodunu PWM diapazonuna çevirmək üçün", "UART sürətini dəyişmək üçün", "Sensorun temperaturunu birbaşa tapmaq üçün", "GPIO-nu analoq giriş etmək üçün"], "answer": "ADC xam kodunu PWM diapazonuna çevirmək üçün", "explanation": "Bu xətti xəritələmə iki fərqli rəqəm aralığını uyğunlaşdırır; sensorun fiziki vahid kalibrləməsini əvəz etmir."},
            {"id": "arduino_arduino_analog_pwm_3", "prompt": "PWM siqnalını DAC çıxışından nə fərqləndirir?", "options": ["PWM həmişə sabit analoq gərginlikdir", "PWM rəqəmsal impulslarla orta təsir yaradır, DAC analoq səviyyə verə bilər", "DAC yalnız HIGH/LOW pinidir", "Aralarında heç bir fərq yoxdur"], "answer": "PWM rəqəmsal impulslarla orta təsir yaradır, DAC analoq səviyyə verə bilər", "explanation": "PWM duty cycle ilə impulsları dəyişir; sabit analoq gərginlik üçün ayrıca DAC və ya filtr tələb oluna bilər."},
            {"id": "arduino_arduino_analog_pwm_4", "prompt": "UNO-da LED parlaqlığını analogWrite() ilə dəyişmək üçün hansı pin xüsusiyyəti lazımdır?", "options": ["Pin yalnız INPUT olmalıdır", "Hər pin mütləq PWM dəstəkləyir", "Seçilən pin lövhədə PWM çıxışını dəstəkləməlidir", "ADC reference 3,3 V olmalıdır"], "answer": "Seçilən pin lövhədə PWM çıxışını dəstəkləməlidir", "explanation": "PWM pinləri lövhə və mikrokontrollerə görə dəyişir; UNO nümunəsində D9 PWM qabiliyyətli çıxışdır."},
            {"id": "arduino_arduino_analog_pwm_5", "prompt": "Period 1 ms, HIGH vaxtı 250 µs olduqda duty cycle nə qədərdir?", "options": ["4%", "25%", "50%", "75%"], "answer": "25%", "explanation": "Duty cycle = 250 / 1000 × 100 = 25%; UNO-nun 0–255 aralığında bu təxminən 64-dür."},
            {"id": "arduino_arduino_analog_pwm_6", "prompt": "LED PWM çıxışına qoşularkən hansı qoruma vacibdir?", "options": ["LED-i rezistorsuz GPIO-ya qoşmaq", "Ardıcıl cərəyan məhdudlaşdıran rezistor istifadə etmək", "ADC pininə 5 V vermək", "GND naqilini çıxarmaq"], "answer": "Ardıcıl cərəyan məhdudlaşdıran rezistor istifadə etmək", "explanation": "Ardıcıl rezistor LED və GPIO cərəyanını məhdudlaşdırır; PWM özü cərəyanı təhlükəsiz həddə saxlamır."},
        ],
        "tr": [
            {"id": "arduino_arduino_analog_pwm_1", "prompt": "PWM çıkışının HIGH kaldığı sürenin periyoda oranına ne denir?", "options": ["ADC referansı", "Duty cycle", "Kuantalama", "GPIO adresi"], "answer": "Duty cycle", "explanation": "Duty cycle, sinyalin periyot boyunca HIGH kaldığı yüzdeyi gösterir ve LED’in ortalama aldığı enerjiyi etkiler."},
            {"id": "arduino_arduino_analog_pwm_2", "prompt": "UNO’da analogRead() 0–1023, analogWrite() 0–255 aralığındaysa eşleme neden gerekir?", "options": ["ADC ham kodunu PWM aralığına dönüştürmek için", "UART hızını değiştirmek için", "Sensör sıcaklığını doğrudan bulmak için", "GPIO’yu analog giriş yapmak için"], "answer": "ADC ham kodunu PWM aralığına dönüştürmek için", "explanation": "Doğrusal eşleme iki farklı sayısal aralığı uyarlar; sensörün fiziksel birim kalibrasyonunun yerini tutmaz."},
            {"id": "arduino_arduino_analog_pwm_3", "prompt": "PWM sinyalini DAC çıkışından ayıran özellik nedir?", "options": ["PWM her zaman sabit analog gerilimdir", "PWM dijital darbelerle ortalama etki oluşturur, DAC analog seviye verebilir", "DAC yalnızca HIGH/LOW pinidir", "Aralarında fark yoktur"], "answer": "PWM dijital darbelerle ortalama etki oluşturur, DAC analog seviye verebilir", "explanation": "PWM duty cycle ile darbeleri değiştirir; sabit analog gerilim için ayrı DAC veya filtre gerekebilir."},
            {"id": "arduino_arduino_analog_pwm_4", "prompt": "UNO’da analogWrite() ile LED parlaklığını değiştirmek için pinin hangi özelliği gerekir?", "options": ["Pin yalnızca INPUT olmalı", "Her pin kesinlikle PWM destekler", "Seçilen pin kartta PWM çıkışını desteklemeli", "ADC referansı 3,3 V olmalı"], "answer": "Seçilen pin kartta PWM çıkışını desteklemeli", "explanation": "PWM pinleri karta ve MCU’ya göre değişir; UNO örneğindeki D9 PWM destekleyen bir çıkıştır."},
            {"id": "arduino_arduino_analog_pwm_5", "prompt": "Periyot 1 ms ve HIGH süresi 250 µs ise duty cycle kaçtır?", "options": ["4%", "25%", "50%", "75%"], "answer": "25%", "explanation": "Duty cycle = 250 / 1000 × 100 = 25%; UNO’nun 0–255 aralığında bu yaklaşık 64 eder."},
            {"id": "arduino_arduino_analog_pwm_6", "prompt": "Bir LED PWM çıkışına bağlanırken hangi koruma gerekir?", "options": ["LED’i GPIO’ya dirençsiz bağlamak", "Seri akım sınırlama direnci kullanmak", "ADC pinine 5 V uygulamak", "GND kablosunu çıkarmak"], "answer": "Seri akım sınırlama direnci kullanmak", "explanation": "Seri direnç LED ve GPIO akımını sınırlar; PWM tek başına akımı güvenli tutmaz."},
        ],
        "en": [
            {"id": "arduino_arduino_analog_pwm_1", "prompt": "What is the ratio of a PWM signal's HIGH time to its period called?", "options": ["ADC reference", "Duty cycle", "Quantization", "GPIO address"], "answer": "Duty cycle", "explanation": "Duty cycle is the percentage of each period spent HIGH and affects the average energy delivered to the LED."},
            {"id": "arduino_arduino_analog_pwm_2", "prompt": "Why map a UNO's analogRead() range of 0–1023 to analogWrite() range of 0–255?", "options": ["To scale the raw ADC code into the PWM range", "To change the UART speed", "To calculate sensor temperature directly", "To turn a GPIO into an analog input"], "answer": "To scale the raw ADC code into the PWM range", "explanation": "The linear mapping aligns two numeric ranges; it does not replace calibration into a physical sensor unit."},
            {"id": "arduino_arduino_analog_pwm_3", "prompt": "How does PWM differ from a DAC output?", "options": ["PWM is always a steady analog voltage", "PWM creates an average effect with digital pulses, while a DAC can provide an analog level", "A DAC is only a HIGH/LOW pin", "There is no difference"], "answer": "PWM creates an average effect with digital pulses, while a DAC can provide an analog level", "explanation": "PWM varies pulses by duty cycle; a steady analog voltage may require a DAC or a suitable filter."},
            {"id": "arduino_arduino_analog_pwm_4", "prompt": "What pin property is required to dim an LED with analogWrite() on a UNO?", "options": ["The pin must be INPUT only", "Every pin is guaranteed to support PWM", "The selected pin must support PWM on the board", "The ADC reference must be 3.3 V"], "answer": "The selected pin must support PWM on the board", "explanation": "PWM-capable pins vary by board and MCU; D9 supports PWM in the UNO example."},
            {"id": "arduino_arduino_analog_pwm_5", "prompt": "What is the duty cycle when a 1 ms period has a HIGH time of 250 µs?", "options": ["4%", "25%", "50%", "75%"], "answer": "25%", "explanation": "Duty cycle = 250 / 1000 × 100 = 25%; this is about 64 on the UNO's 0–255 scale."},
            {"id": "arduino_arduino_analog_pwm_6", "prompt": "What protection is required when connecting an LED to a PWM output?", "options": ["Connect the LED directly to GPIO without a resistor", "Use a series current-limiting resistor", "Apply 5 V to an ADC pin", "Remove the ground wire"], "answer": "Use a series current-limiting resistor", "explanation": "A series resistor limits LED and GPIO current; PWM does not make the current safe by itself."},
        ],
        "ru": [
            {"id": "arduino_arduino_analog_pwm_1", "prompt": "Как называется отношение времени HIGH сигнала PWM к его периоду?", "options": ["Опорное напряжение ADC", "Duty cycle", "Квантование", "Адрес GPIO"], "answer": "Duty cycle", "explanation": "Duty cycle — процент периода, в течение которого сигнал HIGH; он влияет на среднюю энергию LED."},
            {"id": "arduino_arduino_analog_pwm_2", "prompt": "Зачем сопоставлять диапазон analogRead() UNO 0–1023 с диапазоном analogWrite() 0–255?", "options": ["Чтобы масштабировать сырой код ADC в диапазон PWM", "Чтобы изменить скорость UART", "Чтобы сразу вычислить температуру датчика", "Чтобы превратить GPIO во вход ADC"], "answer": "Чтобы масштабировать сырой код ADC в диапазон PWM", "explanation": "Линейное сопоставление связывает две числовые шкалы, но не заменяет калибровку физической величины датчика."},
            {"id": "arduino_arduino_analog_pwm_3", "prompt": "Чем PWM отличается от выхода DAC?", "options": ["PWM всегда выдаёт постоянное аналоговое напряжение", "PWM создаёт средний эффект цифровыми импульсами, DAC может выдавать аналоговый уровень", "DAC — это только вывод HIGH/LOW", "Различий нет"], "answer": "PWM создаёт средний эффект цифровыми импульсами, DAC может выдавать аналоговый уровень", "explanation": "PWM меняет импульсы через duty cycle; для постоянного аналогового уровня может понадобиться DAC или фильтр."},
            {"id": "arduino_arduino_analog_pwm_4", "prompt": "Какое свойство вывода нужно для регулировки LED через analogWrite() на UNO?", "options": ["Вывод должен быть только INPUT", "Любой вывод гарантированно поддерживает PWM", "Выбранный вывод должен поддерживать PWM на плате", "Опора ADC должна быть 3,3 В"], "answer": "Выбранный вывод должен поддерживать PWM на плате", "explanation": "Выводы PWM зависят от платы и MCU; в примере UNO вывод D9 поддерживает PWM."},
            {"id": "arduino_arduino_analog_pwm_5", "prompt": "Каков duty cycle при периоде 1 мс и времени HIGH 250 мкс?", "options": ["4%", "25%", "50%", "75%"], "answer": "25%", "explanation": "Duty cycle = 250 / 1000 × 100 = 25%; это примерно 64 по шкале UNO 0–255."},
            {"id": "arduino_arduino_analog_pwm_6", "prompt": "Какая защита нужна при подключении LED к выходу PWM?", "options": ["Подключить LED к GPIO без резистора", "Использовать последовательный токоограничивающий резистор", "Подать 5 В на вход ADC", "Отсоединить землю"], "answer": "Использовать последовательный токоограничивающий резистор", "explanation": "Последовательный резистор ограничивает ток LED и GPIO; PWM сам по себе не делает ток безопасным."},
        ],
    },
}

HEADINGS = {
    "az": ("Səhnə", "Zehni model", "Mərhələ 1: xam dəyəri oxu", "Mərhələ 2: gərginliyə çevir", "Sərhəd halı", "Özün yoxla", "Yayğın səhv", "Yadda saxla", "İlk dəfə keçən termin və əmrlər"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1: ham değeri oku", "Aşama 2: gerilime çevir", "Sınır durumu", "Sen dene", "Yaygın hata", "Uygulanabilir kurallar", "İlk kez geçen terim ve komutlar"),
    "en": ("Scene", "Mental model", "Stage 1: read the raw code", "Stage 2: convert to voltage", "Edge case", "Try it", "Common mistake", "Rules to keep", "Key terms and commands first introduced in this lesson"),
    "ru": ("Ситуация", "Ментальная модель", "Этап 1: считай сырой код", "Этап 2: переведи в напряжение", "Граничный случай", "Попробуй", "Частая ошибка", "Практические правила", "Впервые встречающиеся термины и команды"),
}
STAGE_HEADINGS = {
    "arduino_analog_read_adc": {
        "az": ("Mərhələ 1: xam dəyəri oxu", "Mərhələ 2: gərginliyə çevir"),
        "tr": ("Aşama 1: ham değeri oku", "Aşama 2: gerilime çevir"),
        "en": ("Stage 1: read the raw code", "Stage 2: convert to voltage"),
        "ru": ("Этап 1: считай сырой код", "Этап 2: переведи в напряжение"),
    },
    "arduino_arduino_analog_pwm": {
        "az": ("Mərhələ 1: diapazonları uyğunlaşdır", "Mərhələ 2: PWM çıxışını yoxla"),
        "tr": ("Aşama 1: aralıkları eşleştir", "Aşama 2: PWM çıkışını denetle"),
        "en": ("Stage 1: map the ranges", "Stage 2: bound the output"),
        "ru": ("Этап 1: сопоставь диапазоны", "Этап 2: ограничь выход"),
    },
}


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


def rewrite():
    for stem, translations in TOPICS.items():
        for locale in LOCALES:
            content = translations[locale]
            topic_path = ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json"
            topic = json.loads(topic_path.read_text(encoding="utf-8"))
            scene, model, _, _, edge, activity, warning, rules_heading, terms_heading = HEADINGS[locale]
            stage1, stage2 = STAGE_HEADINGS[stem][locale]
            topic["title"] = content["title"]
            topic["sources"] = [
                "https://docs.arduino.cc/language-reference/en/functions/analog-io/analogRead/",
                "https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html",
            ] if stem == "arduino_analog_read_adc" else [
                "https://docs.arduino.cc/language-reference/en/functions/analog-io/analogRead/",
                "https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/",
            ]
            topic["firstUseTerms"] = (
                ["embedded-adc", "embedded-adc-resolution", "embedded-reference-voltage"]
                if stem == "arduino_analog_read_adc"
                else ["embedded-pwm", "embedded-duty-cycle", "embedded-dac"]
            )
            topic["estimatedMinutes"] = 16
            topic["visual_description"] = content["diagram"]
            topic["spans"] = [
                {"type": "text", "text": f"{scene}: {content['title']}\n", "bold": True},
                {"type": "text", "text": content["scene"] + "\n\n"},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": f"{stem}_model_{locale}", "caption": content["diagram"], "alt": content["diagram"]},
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
            topic_path.write_text(json.dumps(topic, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            sync_index_title(locale, stem, content["title"])
            add_terms(locale, content["terms"])

            quiz_path = ROOT / "courses" / "embedded" / locale / "tests" / f"embedded_test_{stem}_{locale}.json"
            quiz = json.loads(quiz_path.read_text(encoding="utf-8"))
            quiz["title"] = content["title"]
            if stem == "arduino_analog_read_adc":
                base_questions = quiz.get("questions", [])
                if len(base_questions) != 4:
                    raise ValueError(f"Expected four existing quiz questions for {stem}/{locale}")
                quiz["questions"] = base_questions
            else:
                quiz["questions"] = []
            for question in QUIZ_ADDITIONS[stem][locale]:
                question["topicId"] = f"embedded_{stem}_{locale}"
                question["type"] = "multiple_choice"
                quiz.setdefault("questions", []).append(question)
            quiz_path.write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rewrite()
