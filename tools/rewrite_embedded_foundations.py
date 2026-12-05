import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("en", "az", "tr", "ru")

LESSONS = {
    "electronics_circuit_symbols": {
        "en": {
            "scene": "You are given a schematic for a small indicator and need to decide whether the LED and resistor are connected in one current path. Reading the drawing as a map of electrical nodes prevents wiring a plausible-looking but open circuit.",
            "model": "A schematic represents electrical connections, not the physical positions of parts. A junction dot means wires share a node; an unmarked crossing usually does not. Component labels such as R1 identify parts, while their values are written separately.",
            "step1": "First identify the supply, ground, resistor, and LED. The diode bar marks the cathode; the LED arrows point outward to show emitted light. A resistor has no polarity.",
            "step2": "Trace one continuous path from supply through the current-limiting resistor and LED back to ground. If the path breaks at a non-junction crossing, the circuit is open and current cannot flow.",
            "edge": "A symbol alone does not specify a part's voltage, current, or power rating. Check the schematic's value labels and the component datasheet before powering a real circuit.",
            "activity": "In the text diagram, identify which crossing is connected and which component limits LED current. What would happen if the resistor were placed on a separate, unjoined branch?",
            "rules": ["Follow nets, not the visual placement of symbols.", "A junction dot indicates an electrical connection.", "Check polarity on diodes and electrolytic capacitors.", "Use the value label and datasheet, not the symbol, for ratings."],
            "diagram": "Supply → R1 → LED anode; LED cathode → GND. A separate crossing without a junction dot is not connected.",
            "terms": [
                ("Schematic junction", "A marked point where schematic wires are electrically connected.", "A crossing without a junction dot is normally a separate net.", "R1 •── LED"),
                ("Reference designator", "A short label that uniquely identifies a component in a schematic.", "R1 names a resistor; its value such as 330 Ω is a separate property.", "R1"),
                ("Polarity", "The required orientation of a component with distinct positive and negative terminals.", "The LED anode and cathode must be oriented in the intended current path.", "anode → cathode"),
            ],
        },
        "az": {
            "scene": "Kiçik indikatorun sxemi verilib; LED və rezistorun eyni cərəyan yolunda qoşulduğunu müəyyən etməlisən. Şəkli elektrik düyünlərinin xəritəsi kimi oxumaq zahirən düzgün, amma açıq dövrə yaradan qoşulmanın qarşısını alır.",
            "model": "Sxem hissələrin fiziki yerini yox, elektrik əlaqələrini göstərir. Birləşmə nöqtəsi naqillərin eyni düyünə qoşulduğunu bildirir; nöqtəsiz kəsişmə adətən birləşmə deyil. R1 kimi işarə hissəni adlandırır, qiymət isə ayrıca göstərilir.",
            "step1": "Əvvəl qida mənbəyini, torpağı, rezistoru və LED-i tap. Diod simvolundakı xətt katodu, LED-in xaricə yönələn oxları isə işıq yayılmasını göstərir. Rezistorun qütbü yoxdur.",
            "step2": "Qidadan cərəyanı məhdudlaşdıran rezistora, oradan LED-ə və torpağa qədər fasiləsiz yol çək. Nöqtəsiz kəsişmədə yol ayrılırsa dövrə açıqdır və cərəyan axmır.",
            "edge": "Simvol hissənin gərginlik, cərəyan və güc həddini göstərmir. Real dövrəni qoşmazdan əvvəl sxemdəki qiyməti və datasheet-i yoxla.",
            "activity": "Mətn sxemində hansı kəsişmənin birləşdiyini və LED cərəyanını hansı hissənin məhdudlaşdırdığını tap. Rezistor birləşməsiz ayrıca qola qoyulsa nə baş verər?",
            "rules": ["Simvolların yerinə yox, elektrik əlaqələrinə bax.", "Birləşmə nöqtəsi naqillərin eyni elektrik düyünündə olduğunu göstərir.", "Diod və elektrolit kondensatorun qütbünü yoxla.", "Hədlər üçün simvola yox, qiymətə və datasheet-ə bax."],
            "diagram": "Qida → R1 → LED anodı; LED katodu → GND. Nöqtəsiz ayrıca kəsişmə birləşmə deyil.",
            "terms": [
                ("Sxem birləşmə nöqtəsi", "Sxemdə naqillərin elektrikcə birləşdiyi işarələnmiş nöqtə.", "Nöqtəsiz kəsişən naqillər adətən ayrı elektrik xətləri sayılır.", "R1 •── LED"),
                ("İstinad işarəsi", "Sxemdə hissəni fərqləndirən qısa identifikator.", "R1 rezistoru adlandırır; 330 Ω qiyməti ayrıca göstərilir.", "R1"),
                ("Qütblülük", "Müsbət və mənfi ucları olan hissənin tələb olunan istiqaməti.", "LED anod və katodu nəzərdə tutulan cərəyan yoluna uyğun yerləşdirilməlidir.", "anod → katod"),
            ],
        },
        "tr": {
            "scene": "Küçük bir gösterge devresinin şeması veriliyor; LED ile direncin aynı akım yolunda olup olmadığını bulman gerekiyor. Çizimi elektrik düğümlerinin haritası olarak okumak, açık devreye yol açan yanlış bağlantıyı önler.",
            "model": "Şema parçaların fiziksel konumunu değil, elektrik bağlantılarını gösterir. Birleşim noktası tellerin aynı düğümde olduğunu belirtir; noktasız kesişme genellikle bağlantı değildir. R1 gibi referans etiketi parçayı adlandırır, değer ayrı yazılır.",
            "step1": "Önce beslemeyi, toprağı, direnci ve LED’i bul. Diyot simgesindeki çizgi katodu, LED’den dışarı bakan oklar yayılan ışığı gösterir. Direncin kutbu yoktur.",
            "step2": "Beslemeden akım sınırlama direncine, LED’e ve toprağa kadar kesintisiz bir yol izle. Noktasız bir kesişmede yol kopuyorsa devre açıktır ve akım akmaz.",
            "edge": "Sembol parçanın gerilim, akım veya güç sınırını belirtmez. Gerçek devreye güç vermeden önce şemadaki değerleri ve veri sayfasını denetle.",
            "activity": "Metin diyagramında hangi kesişimin bağlı olduğunu ve LED akımını hangi parçanın sınırladığını bul. Direnç bağlantısız ayrı bir kola konsa ne olur?",
            "rules": ["Sembollerin yerini değil, elektrik bağlantılarını izle.", "Birleşim noktası tellerin aynı düğümde olduğunu gösterir.", "Diyot ve elektrolitik kondansatör kutbunu denetle.", "Değer ve sınırlar için sembol yerine veri sayfasına bak."],
            "diagram": "Besleme → R1 → LED anodu; LED katodu → GND. Noktasız kesişen ayrı teller bağlı değildir.",
            "terms": [
                ("Şema birleşim noktası", "Şemada tellerin elektriksel olarak bağlandığını gösteren işaretli nokta.", "Noktasız kesişen teller genellikle ayrı düğümlerdir.", "R1 •── LED"),
                ("Referans etiketi", "Şemada bir parçayı ayırt eden kısa tanımlayıcı.", "R1 direnci adlandırır; 330 Ω değeri ayrıca verilir.", "R1"),
                ("Kutupluluk", "Pozitif ve negatif uçları olan parçanın gereken yönü.", "LED anodu ve katodu amaçlanan akım yoluna göre yönlendirilir.", "anot → katot"),
            ],
        },
        "ru": {
            "scene": "Дана схема небольшого индикатора; нужно определить, включены ли LED и резистор в один путь тока. Чтение схемы как карты электрических узлов помогает не собрать внешне правдоподобную, но разомкнутую цепь.",
            "model": "Схема показывает электрические соединения, а не физическое расположение деталей. Точка соединения означает общий узел; пересечение без точки обычно не соединяет провода. Обозначение R1 называет компонент, а его номинал указывается отдельно.",
            "step1": "Сначала найди источник питания, землю, резистор и LED. Черта в символе диода обозначает катод, стрелки LED наружу показывают излучение света. У резистора нет полярности.",
            "step2": "Проследи непрерывный путь от питания через токоограничивающий резистор и LED к земле. Если путь разрывается на пересечении без точки, цепь разомкнута и ток не течёт.",
            "edge": "Символ не задаёт допустимые напряжение, ток и мощность компонента. Перед включением реальной схемы проверь номиналы и datasheet.",
            "activity": "Найди в текстовой схеме соединённое пересечение и компонент, ограничивающий ток LED. Что произойдёт, если резистор окажется в отдельной, не соединённой ветви?",
            "rules": ["Следи за электрическими сетями, а не за расположением символов.", "Точка обозначает соединение проводов в одном узле.", "Проверяй полярность диодов и электролитических конденсаторов.", "Для номиналов и пределов сверяйся с маркировкой и datasheet."],
            "diagram": "Питание → R1 → анод LED; катод LED → GND. Пересечение без точки не соединяет отдельные провода.",
            "terms": [
                ("Узел схемы", "Отмеченная точка электрического соединения проводов на схеме.", "Пересечение без точки обычно обозначает разные цепи.", "R1 •── LED"),
                ("Позиционное обозначение", "Краткая метка, уникально называющая компонент на схеме.", "R1 обозначает резистор; номинал 330 Ω задаётся отдельно.", "R1"),
                ("Полярность", "Требуемая ориентация компонента с различными положительным и отрицательным выводами.", "Анод и катод LED должны соответствовать направлению тока.", "анод → катод"),
            ],
        },
    },
    "electronics_component_guide": {
        "en": {
            "scene": "A low-voltage prototype must sense light and switch a small indicator load. Choosing a component by its symbol alone is not enough: its job, wiring, and ratings determine whether the circuit is safe.",
            "model": "Sensors turn a physical quantity into an electrical change; a photoresistor changes resistance with light and a thermistor with temperature. A relay is a controlled switch, while a fuse opens a circuit when current is too high. An inductor stores energy in a magnetic field.",
            "step1": "Choose the sensing part for the input: a photoresistor or potentiometer can form a divider whose midpoint goes to an analog input. The ADC measures voltage at that node, not resistance directly.",
            "step2": "Choose the output part for the load. A relay module or transistor driver switches a load; the microcontroller pin provides only a control signal. Check the module's voltage and current ratings before wiring.",
            "edge": "Never bypass a fuse or drive a motor or relay coil directly from a GPIO pin. Use a correctly rated driver and follow the board/module datasheet; keep beginner experiments at safe low voltage.",
            "activity": "A photoresistor reading changes when the lamp is covered. Which part senses the light, and which part would switch a separate low-voltage lamp? Explain why the sensor itself does not power that lamp.",
            "rules": ["Separate sensing from driving a load.", "Use a divider when measuring a resistance with an ADC.", "Check voltage, current, and power ratings.", "Keep protective parts such as fuses in the circuit."],
            "diagram": "Light → photoresistor divider → ADC input; controller output → rated driver/relay → separate low-voltage load.",
            "terms": [
                ("Photoresistor", "A resistor whose resistance changes with incident light.", "It can form a divider so an ADC can observe a light-dependent voltage.", "photoresistor + fixed resistor → ADC"),
                ("Thermistor", "A temperature-sensitive resistor, commonly NTC or PTC.", "Temperature changes its resistance; a divider converts that change to voltage.", "NTC + resistor → ADC"),
                ("Relay", "An electrically controlled switch that isolates a control signal from switched contacts.", "The coil/contact ratings and driver circuit must match the load.", "GPIO → relay driver → low-voltage load"),
                ("Fuse", "A sacrificial overcurrent protection device that opens when its rating is exceeded.", "It must be correctly rated and must never be replaced with a wire.", "supply → fuse → load"),
            ],
        },
        "az": {
            "scene": "Aşağı gərginlikli prototip işığı ölçməli və kiçik indikator yükünü idarə etməlidir. Hissəni yalnız simvoluna görə seçmək olmaz: funksiyası, qoşulması və hədləri təhlükəsizliyi müəyyən edir.",
            "model": "Sensor fiziki kəmiyyəti elektrik dəyişməsinə çevirir: fotorezistor işıqla, termistor temperaturla müqavimətini dəyişir. Rele idarə olunan açardır, qoruyucu isə cərəyan həddi aşanda dövrəni açır. İnduktor enerjini maqnit sahəsində saxlayır.",
            "step1": "Giriş üçün sensor seç: fotorezistor və ya potensiometr bölücü yarada bilər; orta nöqtəni analoq girişə qoş. ADC həmin nöqtədə gərginliyi ölçür, müqaviməti birbaşa ölçmür.",
            "step2": "Yükə uyğun çıxış hissəsi seç. Rele modulu və ya tranzistor sürücüsü yükü açıb-bağlayır; mikrokontroller pini yalnız idarəetmə siqnalı verir. Qoşmazdan əvvəl gərginlik və cərəyan hədlərini yoxla.",
            "edge": "Qoruyucunu naqillə əvəz etmə; motoru və ya rele sarğacını GPIO pinindən birbaşa qidalandırma. Hədlərə uyğun sürücü seç, lövhə datasheet-inə əməl et və təcrübələri təhlükəsiz aşağı gərginlikdə apar.",
            "activity": "Lampa örtüləndə fotorezistorun oxunuşu dəyişir. İşığı hansı hissə hiss edir, ayrıca aşağı gərginlikli lampanı hansı hissə açıb-bağlayar? Sensorun lampanı niyə qidalandırmadığını izah et.",
            "rules": ["Sensorla yük sürücüsünü ayrı düşün.", "ADC ilə müqavimət ölçmək üçün gərginlik bölücüsü qur.", "Gərginlik, cərəyan və güc hədlərini yoxla.", "Qoruyucu kimi hissələri dövrədə saxla."],
            "diagram": "İşıq → fotorezistor bölücüsü → ADC; idarəetmə çıxışı → uyğun sürücü/rele → ayrıca aşağı gərginlikli yük.",
            "terms": [
                ("Fotorezistor", "Üzərinə düşən işığa görə müqaviməti dəyişən rezistor.", "Bölücü ilə ADC-nin ölçə biləcəyi işıqdan asılı gərginlik yaradır.", "fotorezistor + sabit rezistor → ADC"),
                ("Termistor", "Temperatura həssas, adətən NTC və ya PTC rezistor.", "Temperatur müqaviməti dəyişir; bölücü bu dəyişikliyi gərginliyə çevirir.", "NTC + rezistor → ADC"),
                ("Rele", "İdarəetmə siqnalını açılıb-bağlanan kontaktlardan ayıran elektrik açarı.", "Sarğac, kontakt və sürücü hədləri yükə uyğun olmalıdır.", "GPIO → rele sürücüsü → aşağı gərginlikli yük"),
                ("Qoruyucu", "Cərəyan həddi aşdıqda dövrəni açan birdəfəlik artıq-cərəyan mühafizəsi.", "Düzgün hədd seçilməli, heç vaxt naqillə əvəz edilməməlidir.", "mənbə → qoruyucu → yük"),
            ],
        },
        "tr": {
            "scene": "Düşük gerilimli bir prototip ışığı algılayıp küçük bir gösterge yükünü anahtarlamalı. Parçayı yalnız sembolüne bakarak seçmek yetmez; görevi, bağlantısı ve sınırları güvenliği belirler.",
            "model": "Sensör fiziksel bir büyüklüğü elektriksel değişime dönüştürür: foto direnç ışıkla, termistör sıcaklıkla direncini değiştirir. Röle kontrollü bir anahtardır; sigorta aşırı akımda devreyi açar. Endüktör enerjiyi manyetik alanda depolar.",
            "step1": "Giriş için sensörü seç: foto direnç veya potansiyometre bir gerilim bölücü oluşturabilir; orta noktayı analog girişe bağla. ADC o düğümdeki gerilimi ölçer, direnci doğrudan ölçmez.",
            "step2": "Yüke uygun çıkış parçasını seç. Röle modülü veya transistör sürücüsü yükü anahtarlar; mikrodenetleyici pini yalnızca kontrol sinyali verir. Bağlamadan önce gerilim ve akım sınırlarını denetle.",
            "edge": "Sigortayı telle köprüleme; motoru veya röle bobinini GPIO pininden doğrudan sürme. Uygun sınıfta sürücü kullan, kart veri sayfasına uy ve denemeleri güvenli düşük gerilimde tut.",
            "activity": "Lamba örtülünce foto direnç okuması değişiyor. Işığı hangi parça algılar, ayrı bir düşük gerilimli lambayı hangisi anahtarlar? Sensörün lambaya neden güç vermediğini açıkla.",
            "rules": ["Algılamayı yük sürmeden ayır.", "ADC ile direnç ölçmek için gerilim bölücü kur.", "Gerilim, akım ve güç sınırlarını denetle.", "Sigorta gibi koruma parçalarını devrede tut."],
            "diagram": "Işık → foto direnç bölücüsü → ADC; kontrol çıkışı → uygun sürücü/röle → ayrı düşük gerilimli yük.",
            "terms": [
                ("Foto direnç", "Üzerine düşen ışığa göre direnci değişen direnç.", "Bir bölücüyle ADC’nin okuyabileceği ışığa bağlı gerilim üretir.", "foto direnç + sabit direnç → ADC"),
                ("Termistör", "Sıcaklığa duyarlı, yaygın olarak NTC veya PTC direnç.", "Sıcaklık direnci değiştirir; bölücü bunu gerilime dönüştürür.", "NTC + direnç → ADC"),
                ("Röle", "Kontrol sinyalini anahtarlanan kontaklardan ayıran elektrik kontrollü anahtar.", "Bobin, kontak ve sürücü değerleri yüke uygun olmalıdır.", "GPIO → röle sürücüsü → düşük gerilimli yük"),
                ("Sigorta", "Akım sınırı aşıldığında devreyi açan aşırı akım koruma elemanı.", "Doğru değerde seçilmeli ve asla telle değiştirilmemelidir.", "kaynak → sigorta → yük"),
            ],
        },
        "ru": {
            "scene": "Низковольтный прототип должен измерять освещённость и переключать небольшую сигнальную нагрузку. Выбрать компонент только по символу недостаточно: важны его функция, подключение и номиналы.",
            "model": "Датчик преобразует физическую величину в электрическое изменение: фоторезистор меняет сопротивление от света, термистор — от температуры. Реле — управляемый переключатель, предохранитель размыкает цепь при чрезмерном токе. Индуктивность хранит энергию в магнитном поле.",
            "step1": "Выбери датчик для входа: фоторезистор или потенциометр образует делитель, среднюю точку которого подключают к аналоговому входу. ADC измеряет напряжение в узле, а не сопротивление напрямую.",
            "step2": "Выбери выходной компонент под нагрузку. Модуль реле или транзисторный драйвер переключает нагрузку; вывод микроконтроллера выдаёт только управляющий сигнал. До подключения проверь номиналы напряжения и тока.",
            "edge": "Не замыкай предохранитель проводом и не подключай двигатель или катушку реле напрямую к GPIO. Используй рассчитанный драйвер, следуй datasheet платы и проводи опыты при безопасном низком напряжении.",
            "activity": "При затемнении показание фоторезистора меняется. Какой компонент измеряет свет, а какой может переключить отдельную низковольтную лампу? Почему датчик не питает эту лампу?",
            "rules": ["Разделяй измерение и управление нагрузкой.", "Для измерения сопротивления через ADC используй делитель напряжения.", "Проверяй пределы напряжения, тока и мощности.", "Не исключай защитные детали, например предохранитель."],
            "diagram": "Свет → делитель с фоторезистором → ADC; выход управления → подходящий драйвер/реле → отдельная низковольтная нагрузка.",
            "terms": [
                ("Фоторезистор", "Резистор, сопротивление которого меняется под действием света.", "В делителе он создаёт напряжение, зависящее от освещённости, для входа ADC.", "фоторезистор + резистор → ADC"),
                ("Термистор", "Резистор, чувствительный к температуре; распространены NTC и PTC.", "Изменение сопротивления преобразуется делителем в напряжение.", "NTC + резистор → ADC"),
                ("Реле", "Электрически управляемый переключатель, отделяющий управляющий сигнал от контактов нагрузки.", "Номиналы катушки, контактов и драйвера должны подходить нагрузке.", "GPIO → драйвер реле → низковольтная нагрузка"),
                ("Предохранитель", "Защитный элемент, размыкающий цепь при превышении допустимого тока.", "Номинал должен соответствовать цепи; заменять его проводом нельзя.", "источник → предохранитель → нагрузка"),
            ],
        },
    },
    "electronics_formulas_practice": {
        "en": {
            "scene": "A 5 V board must drive a red LED and read a sensor through a divider. Unit conversion and power checks matter as much as the algebra: a mathematically correct value can still exceed a component's rating.",
            "model": "Ohm's law relates voltage, current, and resistance: V=IR. Power is P=VI. A divider splits input voltage in proportion to its resistors, but a connected load can change the output because the divider has finite resistance.",
            "step1": "Convert before calculating: 3 mA is 0.003 A. With 12 V across 6 Ω, Ohm's law gives 2 A; the power is 12×2=24 W. This example also warns that real parts need adequate power ratings.",
            "step2": "For a 5 V LED with a 2 V forward drop and a 9 mA target, R=(5−2)/0.009≈333 Ω; choose a standard 330 Ω part. Its dissipation is about I²R=0.027 W, below a typical 0.25 W resistor rating with margin.",
            "edge": "The divider equation assumes the output is lightly loaded. An ADC input or attached circuit draws current; use the board's input limits and include the load when accuracy matters.",
            "activity": "For a 3.3 V supply, 2.0 V LED drop, and 5 mA target, estimate the series resistance and resistor power. Which standard value gives a safe current?",
            "rules": ["Convert mA to A and kΩ to Ω before substitution.", "Subtract the LED forward voltage before calculating its series resistor.", "Check resistor power, not only resistance.", "Account for loading and tolerances in a divider."],
            "diagram": "5 V → series resistor → LED → GND; divider output is the midpoint between its two resistors.",
            "terms": [
                ("Ohm's law", "The relationship V=IR between voltage, current, and resistance.", "It estimates the current through a series resistor from the voltage across it.", "I = V / R"),
                ("Voltage divider", "Two or more series resistors that create a fraction of the input voltage at their junction.", "The output changes if a load draws significant current from the midpoint.", "Vout = Vin × Rbottom / (Rtop + Rbottom)"),
                ("Power rating", "The maximum power a component can dissipate under its specified conditions.", "The LED resistor must dissipate less than its rating with suitable margin.", "P = I²R"),
            ],
        },
        "az": {
            "scene": "5 V-luq lövhə qırmızı LED-i yandırmalı və sensoru bölücü ilə oxumalıdır. Vahidləri çevirmək və gücü yoxlamaq cəbr qədər vacibdir: düzgün hesablanan qiymət də hissənin həddini aşa bilər.",
            "model": "Om qanunu gərginlik, cərəyan və müqaviməti V=IR ilə əlaqələndirir. Güc P=VI-dir. Bölücü giriş gərginliyini rezistorlara görə paylayır, amma qoşulmuş yükün cərəyanı çıxış qiymətini dəyişə bilər.",
            "step1": "Hesablamadan əvvəl vahidləri çevir: 3 mA = 0.003 A. 6 Ω üzərində 12 V olduqda cərəyan 2 A, güc isə 24 W-dır. Nümunə real hissənin güc həddini yoxlamağın vacibliyini göstərir.",
            "step2": "5 V mənbə, 2 V LED düşümü və 9 mA məqsədi üçün R=(5−2)/0.009≈333 Ω; standart 330 Ω seç. Sərf olunan güc təxminən I²R=0.027 W-dır, tipik 0.25 W rezistor həddindən xeyli aşağıdır.",
            "edge": "Bölücü düsturu çıxış yüngül yüklənəndə doğrudur. ADC və qoşulmuş dövrə cərəyan çəkir; dəqiqlik vacibdirsə yükü və giriş hədlərini hesabla.",
            "activity": "3.3 V mənbə, 2.0 V LED düşümü və 5 mA məqsədi üçün müqaviməti və gücü təxmin et. Hansı standart qiymət cərəyanı təhlükəsiz saxlayar?",
            "rules": ["Əvəz etməzdən əvvəl mA-nı A-ya, kΩ-u Ω-a çevir.", "LED rezistorunda əvvəl irəli gərginliyi çıx.", "Yalnız müqaviməti yox, rezistor gücünü də yoxla.", "Bölücüdə yük və toleransı nəzərə al."],
            "diagram": "5 V → ardıcıl rezistor → LED → GND; bölücünün çıxışı iki rezistorun orta nöqtəsidir.",
            "terms": [
                ("Om qanunu", "Gərginlik, cərəyan və müqavimət arasındakı V=IR əlaqəsi.", "Ardıcıl rezistordakı gərginlikdən cərəyanı hesablamağa kömək edir.", "I = V / R"),
                ("Gərginlik bölücüsü", "Ardıcıl rezistorların birləşmə nöqtəsində girişin bir hissəsini yaradan dövrə.", "Orta nöqtədən böyük yük cərəyanı çıxarsa çıxış dəyişir.", "Vout = Vin × Rbottom / (Rtop + Rbottom)"),
                ("Güc həddi", "Hissənin göstərilən şərtlərdə təhlükəsiz ayıra biləcəyi ən böyük güc.", "LED rezistorunun gücü uyğun ehtiyatla həddən aşağı qalmalıdır.", "P = I²R"),
            ],
        },
        "tr": {
            "scene": "5 V’luk bir kart kırmızı LED’i sürmeli ve sensörü bölücü üzerinden okumalı. Birimleri dönüştürmek ve gücü denetlemek cebir kadar önemlidir; doğru hesaplanan değer bile parçanın sınırını aşabilir.",
            "model": "Ohm yasası gerilim, akım ve direnci V=IR ile ilişkilendirir. Güç P=VI’dir. Gerilim bölücü girişin bir kısmını verir, ancak bağlı yük orta noktadan akım çekerse çıkış değişir.",
            "step1": "Hesaplamadan önce birimleri dönüştür: 3 mA = 0.003 A. 6 Ω üzerinde 12 V varsa akım 2 A, güç 24 W olur. Bu örnek gerçek parçanın güç sınırının da denetlenmesi gerektiğini gösterir.",
            "step2": "5 V kaynak, 2 V LED düşümü ve 9 mA hedef için R=(5−2)/0.009≈333 Ω; standart 330 Ω seç. Güç yaklaşık I²R=0.027 W’tır ve tipik 0.25 W sınırının altındadır.",
            "edge": "Bölücü formülü çıkış hafif yüklüyken geçerlidir. ADC veya bağlı devre akım çeker; doğruluk önemliyse yükü ve giriş sınırlarını hesaba kat.",
            "activity": "3.3 V kaynak, 2.0 V LED düşümü ve 5 mA hedef için direnç ve gücü tahmin et. Hangi standart değer akımı güvenli tutar?",
            "rules": ["Hesaptan önce mA’yı A’ya, kΩ’u Ω’a çevir.", "LED direncini hesaplarken ileri gerilimi çıkar.", "Yalnızca direnci değil, direnç gücünü de denetle.", "Bölücüde yükü ve toleransı hesaba kat."],
            "diagram": "5 V → seri direnç → LED → GND; bölücü çıkışı iki direncin birleşim noktasıdır.",
            "terms": [
                ("Ohm yasası", "Gerilim, akım ve direnç arasındaki V=IR ilişkisi.", "Seri direnç üzerindeki gerilimden akımı hesaplatır.", "I = V / R"),
                ("Gerilim bölücü", "Seri dirençlerin birleşiminde giriş geriliminin bir bölümünü oluşturan devre.", "Orta noktadan yük akımı çekilirse çıkış değişebilir.", "Vout = Vin × Rbottom / (Rtop + Rbottom)"),
                ("Güç sınırı", "Bir parçanın belirtilen koşullarda güvenle dağıtabileceği en yüksek güç.", "LED direnci uygun payla bu sınırın altında kalmalıdır.", "P = I²R"),
            ],
        },
        "ru": {
            "scene": "Плата на 5 В должна питать красный LED и считывать датчик через делитель. Перевод единиц и проверка мощности не менее важны, чем алгебра: рассчитанное значение всё равно может превысить предел компонента.",
            "model": "Закон Ома связывает напряжение, ток и сопротивление: V=IR. Мощность равна P=VI. Делитель создаёт долю входного напряжения, но подключённая нагрузка может изменить выход, поскольку сопротивление делителя конечно.",
            "step1": "Сначала переведи единицы: 3 мА = 0,003 А. При 12 В на 6 Ω ток равен 2 А, мощность — 24 Вт. Это также показывает необходимость учитывать допустимую мощность реальной детали.",
            "step2": "Для источника 5 В, падения на LED 2 В и тока 9 мА получаем R=(5−2)/0.009≈333 Ω; выбери стандартный резистор 330 Ω. Мощность около I²R=0,027 Вт, что ниже типичного предела 0,25 Вт с запасом.",
            "edge": "Формула делителя предполагает слабую нагрузку. Вход ADC и подключённая схема потребляют ток; при требованиях к точности учитывай нагрузку и пределы входа.",
            "activity": "Для источника 3,3 В, падения LED 2,0 В и цели 5 мА оцени сопротивление и мощность. Какой стандартный номинал сохранит безопасный ток?",
            "rules": ["До подстановки переводи мА в А и кΩ в Ω.", "При расчёте резистора LED сначала вычитай прямое падение напряжения.", "Проверяй не только сопротивление, но и мощность резистора.", "Учитывай нагрузку и допуск делителя."],
            "diagram": "5 В → последовательный резистор → LED → GND; выход делителя — средняя точка двух резисторов.",
            "terms": [
                ("Закон Ома", "Связь напряжения, тока и сопротивления V=IR.", "Помогает оценить ток через последовательный резистор.", "I = V / R"),
                ("Делитель напряжения", "Последовательные резисторы, создающие долю входного напряжения в точке соединения.", "Нагрузка, потребляющая ток из средней точки, меняет выход.", "Vout = Vin × Rbottom / (Rtop + Rbottom)"),
                ("Допустимая мощность", "Максимальная мощность, которую компонент может рассеивать в заданных условиях.", "Мощность резистора LED должна быть ниже предела с запасом.", "P = I²R"),
            ],
        },
    },
    "electronics_resistors": {
        "en": {
            "scene": "You need a resistor for a status LED and must also identify a loose four-band part from a kit. Decode the value first, then check current and power before connecting it.",
            "model": "A series resistor limits current because the LED and resistor share the supply voltage. The resistor's color bands encode nominal resistance and tolerance; tolerance means the actual part can differ within a specified range.",
            "step1": "Read yellow-violet-red-gold as 47 × 100 = 4.7 kΩ with ±5% tolerance. That code identifies the part, but does not tell whether it is suitable for the LED circuit.",
            "step2": "For a 5 V supply and a 2 V LED at about 9 mA, choose roughly 330 Ω. Wire GPIO → resistor → LED → GND, then use a current-limited board pin and verify the LED polarity before powering.",
            "edge": "Never connect an LED directly across a GPIO output. Check the board's per-pin and total-current limits; the resistor's wattage must also exceed its calculated dissipation with margin.",
            "activity": "A 330 Ω resistor is measured at its worst-case +5% value. Does the LED current rise or fall compared with nominal 330 Ω? Explain using I=V/R.",
            "rules": ["Read the tolerance band at the correct end of the resistor.", "Use the LED forward drop when calculating series resistance.", "Check both pin-current and resistor-power limits.", "A resistor limits current; it does not regulate a precise voltage by itself."],
            "diagram": "GPIO → 330 Ω resistor → LED anode; LED cathode → GND. The resistor is in series with the LED.",
            "terms": [
                ("Four-band resistor code", "A marking system where two bands are digits, one is a multiplier, and one is tolerance.", "Yellow-violet-red-gold represents 4.7 kΩ ±5%.", "47 × 100 Ω ±5%"),
                ("Resistor tolerance", "The allowed difference between a resistor's actual value and its nominal value.", "A +5% 330 Ω resistor may be as high as 346.5 Ω.", "330 Ω ±5%"),
                ("Current-limiting resistor", "A series resistor that reduces current through a component such as an LED.", "It protects the LED and GPIO by using the supply and LED voltage difference.", "R = (Vsupply − VLED) / I"),
            ],
        },
        "az": {
            "scene": "Status LED-i üçün rezistor seçməli və dəstdəki dörd zolaqlı hissəni tanımalısan. Əvvəl qiyməti oxu, sonra qoşmazdan qabaq cərəyanı və gücü yoxla.",
            "model": "Ardıcıl rezistor LED ilə qida gərginliyini bölüşür və cərəyanı məhdudlaşdırır. Rəng zolaqları nominal müqaviməti və toleransı kodlayır; tolerans faktiki qiymətin icazə verilən fərqini göstərir.",
            "step1": "Sarı-bənövşəyi-qırmızı-qızılı 47 × 100 = 4.7 kΩ, ±5% kimi oxu. Bu kod hissəni müəyyən edir, amma LED dövrəsi üçün uyğunluğunu təkbaşına göstərmir.",
            "step2": "5 V qida və təxminən 9 mA cərəyanlı 2 V LED üçün 330 Ω seç. GPIO → rezistor → LED → GND ardıcıllığını qur; lövhənin cərəyan hədlərini və LED qütbünü yoxla.",
            "edge": "LED-i GPIO çıxışına rezistorsuz birbaşa qoşma. Pinin ayrı və ümumi cərəyan həddini yoxla; rezistorun güc həddi hesablanmış sərfdən ehtiyatla böyük olmalıdır.",
            "activity": "330 Ω rezistor +5% toleransla ölçülür. Nominal 330 Ω-a nisbətən LED cərəyanı artar, yoxsa azalar? I=V/R ilə izah et.",
            "rules": ["Tolerans zolağını rezistorun düzgün ucundan oxu.", "Ardıcıl müqaviməti hesablayarkən LED düşümünü nəzərə al.", "Həm pin cərəyanını, həm rezistor gücünü yoxla.", "Rezistor cərəyanı məhdudlaşdırır; təkbaşına dəqiq gərginlik tənzimləmir."],
            "diagram": "GPIO → 330 Ω rezistor → LED anodı; LED katodu → GND. Rezistor LED ilə ardıcıl qoşulub.",
            "terms": [
                ("Dörd zolaqlı rezistor kodu", "İki zolağın rəqəm, birinin vurğu, sonuncunun tolerans olduğu işarələmə.", "Sarı-bənövşəyi-qırmızı-qızılı 4.7 kΩ ±5% deməkdir.", "47 × 100 Ω ±5%"),
                ("Rezistor toleransı", "Rezistorun faktiki qiymətinin nominal qiymətdən icazə verilən fərqi.", "+5% 330 Ω rezistor 346.5 Ω-a qədər ola bilər.", "330 Ω ±5%"),
                ("Cərəyan məhdudlaşdıran rezistor", "LED kimi hissədən keçən cərəyanı azaldan ardıcıl rezistor.", "Qida ilə LED gərginliyi fərqindən istifadə edib LED və GPIO-nu qoruyur.", "R = (Vqida − VLED) / I"),
            ],
        },
        "tr": {
            "scene": "Bir durum LED’i için direnç seçmeli ve kitteki dört bantlı parçayı tanımalısın. Önce değeri çöz, sonra bağlamadan önce akımı ve gücü denetle.",
            "model": "Seri direnç, LED ile besleme gerilimini paylaşarak akımı sınırlar. Renk bantları nominal direnci ve toleransı kodlar; tolerans gerçek parçanın izin verilen sapmasını belirtir.",
            "step1": "Sarı-mor-kırmızı-altın bantları 47 × 100 = 4.7 kΩ, ±%5 olarak oku. Kod parçayı tanımlar, ancak LED devresine uygun olduğunu tek başına söylemez.",
            "step2": "5 V kaynak ve yaklaşık 9 mA akımlı 2 V LED için 330 Ω civarı seç. GPIO → direnç → LED → GND bağlantısını kur; pin akımı sınırını ve LED kutbunu denetle.",
            "edge": "LED’i GPIO çıkışına doğrudan, dirençsiz bağlama. Pin başına ve toplam akım sınırlarını denetle; direnç gücü hesaplanan kayıptan yeterli payla yüksek olmalı.",
            "activity": "330 Ω direnç en kötü durumda +%5 ölçülüyor. Nominal 330 Ω’a göre LED akımı artar mı azalır mı? I=V/R ile açıkla.",
            "rules": ["Tolerans bandını direncin doğru ucundan oku.", "Seri direnci hesaplarken LED ileri gerilimini çıkar.", "Hem pin akımını hem direnç gücünü denetle.", "Direnç akımı sınırlar; tek başına hassas gerilim düzenlemez."],
            "diagram": "GPIO → 330 Ω direnç → LED anodu; LED katodu → GND. Direnç LED ile seri bağlıdır.",
            "terms": [
                ("Dört bantlı direnç kodu", "İki bandın rakam, birinin çarpan, sonuncunun tolerans olduğu işaretleme.", "Sarı-mor-kırmızı-altın 4.7 kΩ ±%5 değerini gösterir.", "47 × 100 Ω ±%5"),
                ("Direnç toleransı", "Gerçek direnç değeriyle nominal değeri arasındaki izin verilen fark.", "+%5 toleranslı 330 Ω direnç 346.5 Ω’a kadar çıkabilir.", "330 Ω ±%5"),
                ("Akım sınırlama direnci", "LED gibi bir bileşenden geçen akımı azaltan seri direnç.", "Besleme ile LED gerilimi farkını kullanarak LED’i ve GPIO’yu korur.", "R = (Vkaynak − VLED) / I"),
            ],
        },
        "ru": {
            "scene": "Нужно выбрать резистор для индикаторного LED и определить четырёхполосную деталь из набора. Сначала расшифруй номинал, затем проверь ток и мощность перед подключением.",
            "model": "Последовательный резистор ограничивает ток, поскольку делит напряжение питания с LED. Цветные полосы кодируют номинальное сопротивление и допуск — допустимое отклонение реальной детали.",
            "step1": "Жёлтый-фиолетовый-красный-золотой означает 47 × 100 = 4,7 кΩ с допуском ±5%. Код определяет номинал, но сам по себе не подтверждает пригодность для цепи LED.",
            "step2": "Для питания 5 В и LED с падением 2 В при токе около 9 мА выбери примерно 330 Ω. Соедини GPIO → резистор → анод LED, катод → GND; проверь предел тока вывода и полярность.",
            "edge": "Не подключай LED напрямую к GPIO без резистора. Учитывай предел тока вывода и всего контроллера; допустимая мощность резистора должна иметь запас относительно расчётной.",
            "activity": "Резистор 330 Ω имеет отклонение +5%. Ток LED увеличится или уменьшится относительно номинальных 330 Ω? Объясни через I=V/R.",
            "rules": ["Читай полосу допуска с правильного конца резистора.", "При расчёте последовательного резистора вычитай прямое падение LED.", "Проверяй предел тока вывода и мощность резистора.", "Резистор ограничивает ток, но сам по себе не стабилизирует точное напряжение."],
            "diagram": "GPIO → резистор 330 Ω → анод LED; катод LED → GND. Резистор включён последовательно с LED.",
            "terms": [
                ("Четырёхполосный код резистора", "Маркировка: две полосы задают цифры, третья — множитель, четвёртая — допуск.", "Жёлтый-фиолетовый-красный-золотой означает 4,7 кΩ ±5%.", "47 × 100 Ω ±5%"),
                ("Допуск резистора", "Допустимое отклонение реального сопротивления от номинального.", "Резистор 330 Ω с допуском +5% может иметь 346,5 Ω.", "330 Ω ±5%"),
                ("Токоограничивающий резистор", "Последовательный резистор, снижающий ток через компонент, например LED.", "Он защищает LED и GPIO за счёт разницы питания и прямого напряжения LED.", "R = (Vпитания − VLED) / I"),
            ],
        },
    },
}

TERM_IDS = {
    "electronics_circuit_symbols": (
        "embedded-schematic-junction",
        "embedded-reference-designator",
        "embedded-component-polarity",
    ),
    "electronics_component_guide": (
        "embedded-photoresistor",
        "embedded-thermistor",
        "embedded-relay",
        "embedded-fuse",
    ),
    "electronics_formulas_practice": (
        "embedded-ohms-law",
        "embedded-voltage-divider",
        "embedded-power-rating",
    ),
    "electronics_resistors": (
        "embedded-four-band-resistor-code",
        "embedded-resistor-tolerance",
        "embedded-current-limiting-resistor",
    ),
}


def heading(value):
    return {"type": "text", "text": value + "\n", "bold": True}


def story_images(data):
    return [
        span for span in data.get("spans", [])
        if span.get("type") == "image" and "course_story" in span.get("path", "")
    ]


def update_glossary(locale, terms):
    path = ROOT / "courses" / "embedded" / locale / "dictionary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [item for section in data.get("sections", []) for item in section.get("entries", [])]
    known = {item.get("term", "").casefold() for item in entries}
    section = next((item for item in data.get("sections", []) if item.get("id") == "course-glossary"), data["sections"][0])
    for term, short, detail, example in terms:
        if term.casefold() not in known:
            section.setdefault("entries", []).append({
                "term": term, "kind": "technical term", "short": short,
                "detail": detail, "example": example,
            })
            known.add(term.casefold())
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


for stem, locales in LESSONS.items():
    for locale, content in locales.items():
        path = ROOT / "courses" / "embedded" / locale / "topics" / f"{stem}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        diagram = {
            "type": "diagram",
            "id": stem + "_mental_model_" + locale,
            "caption": content["diagram"],
            "alt": content["diagram"],
        }
        data["spans"] = [
            heading({
                "electronics_circuit_symbols": {"en": "Scene: trace an indicator circuit", "az": "Səhnə: indikator dövrəsini izlə", "tr": "Sahne: gösterge devresini izle", "ru": "Ситуация: проследи цепь индикатора"},
                "electronics_component_guide": {"en": "Scene: sense light, switch a load", "az": "Səhnə: işığı ölç, yükü idarə et", "tr": "Sahne: ışığı algıla, yükü anahtarla", "ru": "Ситуация: измерь свет, переключи нагрузку"},
                "electronics_formulas_practice": {"en": "Scene: calculate a safe LED and sensor circuit", "az": "Səhnə: təhlükəsiz LED və sensor dövrəsini hesabla", "tr": "Sahne: güvenli LED ve sensör devresini hesapla", "ru": "Ситуация: рассчитай безопасную цепь LED и датчика"},
                "electronics_resistors": {"en": "Scene: identify and size a resistor", "az": "Səhnə: rezistoru tanı və hesabla", "tr": "Sahne: direnci tanı ve hesapla", "ru": "Ситуация: определи номинал резистора"},
            }[stem][locale]),
            {"type": "text", "text": content["scene"] + "\n\n"},
            {"type": "detail", "title": {"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], "text": content["model"]},
            heading({
                "electronics_circuit_symbols": {"en": "Stage 1: identify the parts", "az": "Mərhələ 1: hissələri tanı", "tr": "Aşama 1: parçaları tanı", "ru": "Этап 1: определи компоненты"},
                "electronics_component_guide": {"en": "Stage 1: choose the sensor", "az": "Mərhələ 1: sensoru seç", "tr": "Aşama 1: sensörü seç", "ru": "Этап 1: выбери датчик"},
                "electronics_formulas_practice": {"en": "Stage 1: convert units and calculate", "az": "Mərhələ 1: vahidləri çevir və hesabla", "tr": "Aşama 1: birimleri dönüştür ve hesapla", "ru": "Этап 1: переведи единицы и рассчитай"},
                "electronics_resistors": {"en": "Stage 1: decode the color bands", "az": "Mərhələ 1: rəng zolaqlarını oxu", "tr": "Aşama 1: renk bantlarını çöz", "ru": "Этап 1: расшифруй цветовые полосы"},
            }[stem][locale]),
            {"type": "text", "text": content["step1"] + "\n\n"},
            heading({
                "electronics_circuit_symbols": {"en": "Stage 2: follow the connection", "az": "Mərhələ 2: əlaqəni izlə", "tr": "Aşama 2: bağlantıyı izle", "ru": "Этап 2: проследи соединение"},
                "electronics_component_guide": {"en": "Stage 2: switch the separate load", "az": "Mərhələ 2: ayrıca yükü idarə et", "tr": "Aşama 2: ayrı yükü anahtarla", "ru": "Этап 2: переключи отдельную нагрузку"},
                "electronics_formulas_practice": {"en": "Stage 2: check the real component", "az": "Mərhələ 2: real hissəni yoxla", "tr": "Aşama 2: gerçek parçayı denetle", "ru": "Этап 2: проверь реальный компонент"},
                "electronics_resistors": {"en": "Stage 2: calculate and wire the LED", "az": "Mərhələ 2: hesabla və LED-i qoş", "tr": "Aşama 2: hesapla ve LED’i bağla", "ru": "Этап 2: рассчитай и подключи LED"},
            }[stem][locale]),
            {"type": "text", "text": content["step2"] + "\n\n"},
            {"type": "code", "language": "text", "code": content["diagram"], "showCopyButton": False},
            {"type": "detail", "title": {"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], "text": content["edge"]},
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common mistake", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            diagram,
            heading({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"},
            *story_images(data),
            heading({"en": "Key terms and commands first introduced in this lesson", "az": "İlk dəfə keçən termin və əmrlər", "tr": "İlk kez geçen terim ve komutlar", "ru": "Впервые встречающиеся термины и команды"}[locale]),
            {"type": "text", "text": "\n".join(term + " — " + short for term, short, _, _ in content["terms"]) + "\n"},
        ]
        data["firstUseTerms"] = list(TERM_IDS[stem])
        data["estimatedMinutes"] = 14
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        update_glossary(locale, content["terms"])

print("Rewrote four localized embedded-electronics foundation lessons.")
