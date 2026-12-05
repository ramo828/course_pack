import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")

CONTENT = {
    "c": {
        "types_basics": {
            "en": {
                "scene": "A sensor report stores a whole sample count, a fractional voltage, and one status letter. Choosing a C type determines which values fit and how operations interpret them.",
                "model": "A type is the contract for an object's value and operations. `int` represents whole numbers, `double` represents a floating-point value, and `char` represents a character-sized integer value. `printf` reads variadic arguments using the conversion specifier, so a mismatch can produce an incorrect result or undefined behavior.",
                "why": "Assigning 21.7 to `int` converts it to 21; the fractional part is discarded. The format `%d` is correct for that integer, but it does not restore the lost fraction.",
                "fixed": "Keep the voltage in `double`, the sample count in `int`, and the status in `char`. Use `%f`, `%d`, and `%c` respectively; `%.1f` controls displayed precision, not the stored value.",
                "edge": "The range of an integer type is finite, and signed overflow is undefined behavior. Use `<limits.h>` when a program needs the actual limits; do not assume every target has the same `int` width.",
                "activity": "Change the voltage to 21.75 and predict what `%.1f` prints. Is that rounding applied to the stored value or only to its display?",
                "rules": ["Choose a type from the range and precision the data needs.", "Match each `printf` conversion to the promoted argument type.", "Use single quotes for a character literal.", "Check limits before arithmetic can overflow."],
                "diagram": "Sensor values → choose a representation → format specifier interprets the value for output.",
            },
            "az": {
                "scene": "Sensor hesabatında tam nümunə sayı, kəsrli gərginlik və bir status hərfi saxlanılır. C-də tip seçimi hansı qiymətlərin yerləşdiyini və əməliyyatların onları necə şərh etdiyini müəyyən edir.",
                "model": "Tip obyektin qiyməti və əməliyyatları üçün müqavilədir. `int` tam ədədləri, `double` kəsrli üzən nöqtə qiymətini, `char` isə simvol ölçülü tam qiyməti təmsil edir. `printf` dəyişən sayda arqumenti format göstəricisinə görə oxuyur; uyğunsuzluq yanlış nəticəyə və ya müəyyən edilməmiş davranışa səbəb ola bilər.",
                "why": "21.7-ni `int`-ə mənimsətmək onu 21-ə çevirir və kəsr hissəni atır. `%d` tam ədəd üçün uyğundur, amma itirilən kəsri bərpa etmir.",
                "fixed": "Gərginliyi `double`, nümunə sayını `int`, statusu `char` kimi saxla. Uyğun olaraq `%f`, `%d`, `%c` işlət; `%.1f` yaddaşdakı qiyməti yox, ekranda göstərilən dəqiqliyi idarə edir.",
                "edge": "Tam ədəd tiplərinin həddi sonludur; işarəli daşma müəyyən edilməmiş davranışdır. Lazım olan hədləri `<limits.h>` ilə yoxla və bütün platformalarda `int` ölçüsünün eyni olduğunu fərz etmə.",
                "activity": "Gərginliyi 21.75 et və `%.1f` nəticəsini təxmin et. Yuvarlaqlaşdırma saxlanmış qiymətə, yoxsa yalnız ekrana çıxışa tətbiq olunur?",
                "rules": ["Tipi lazım olan diapazon və dəqiqliyə görə seç.", "`printf` formatını arqumentin çevrilmiş tipi ilə uyğunlaşdır.", "Simvol literalı üçün tək dırnaq işlət.", "Daşma ehtimalından əvvəl hədləri yoxla."],
                "diagram": "Sensor qiyməti → uyğun təmsil seçimi → format göstəricisi ilə çıxış.",
            },
            "tr": {
                "scene": "Bir sensör raporu tam örnek sayısı, kesirli gerilim ve tek bir durum harfi saklıyor. C’de tür seçimi hangi değerlerin sığacağını ve işlemlerin onları nasıl yorumlayacağını belirler.",
                "model": "Tür, nesnenin değeri ve işlemleri için bir sözleşmedir. `int` tam sayıları, `double` kayan noktalı değerleri, `char` ise karakter boyutundaki tamsayı değeri temsil eder. `printf` değişken sayıda argümanı biçim belirtecine göre okur; uyuşmazlık yanlış sonuç veya tanımsız davranış doğurabilir.",
                "why": "21.7 değerini `int`’e atamak onu 21’e dönüştürür ve kesir bölümünü atar. `%d` bu tamsayı için uygundur, ancak kaybolan kesri geri getirmez.",
                "fixed": "Gerilimi `double`, örnek sayısını `int`, durumu `char` olarak tut. Sırasıyla `%f`, `%d`, `%c` kullan; `%.1f` saklanan değeri değil, ekranda gösterilen hassasiyeti belirler.",
                "edge": "Tamsayı türlerinin aralığı sınırlıdır; işaretli taşma tanımsız davranıştır. Gerekli sınırları `<limits.h>` ile denetle ve her hedefte `int` genişliğinin aynı olduğunu varsayma.",
                "activity": "Gerilimi 21.75 yapıp `%.1f` çıktısını tahmin et. Yuvarlama saklanan değere mi, yalnızca gösterime mi uygulanıyor?",
                "rules": ["Türü gereken aralık ve hassasiyete göre seç.", "`printf` belirtecini argümanın yükseltilmiş türüyle eşleştir.", "Karakter sabiti için tek tırnak kullan.", "Taşma olasılığından önce sınırları denetle."],
                "diagram": "Sensör değeri → uygun temsil → biçim belirteci ile çıktı.",
            },
            "ru": {
                "scene": "В отчёте датчика нужно хранить целое число измерений, дробное напряжение и одну букву состояния. Тип C определяет диапазон значений и то, как операции их интерпретируют.",
                "model": "Тип задаёт контракт значения и операций объекта. `int` представляет целые числа, `double` — число с плавающей точкой, а `char` — целочисленное значение размером с символ. `printf` читает переменное число аргументов согласно спецификатору формата; несоответствие может дать неверный результат или неопределённое поведение.",
                "why": "При присваивании 21.7 переменной `int` значение преобразуется в 21, дробная часть отбрасывается. `%d` подходит целому числу, но не восстанавливает потерянную дробь.",
                "fixed": "Храни напряжение в `double`, число измерений в `int`, статус в `char`. Используй `%f`, `%d`, `%c`; `%.1f` задаёт точность вывода, а не сохранённого значения.",
                "edge": "Диапазон целочисленного типа конечен, а переполнение знакового числа — неопределённое поведение. Проверяй пределы через `<limits.h>` и не считай ширину `int` одинаковой на всех платформах.",
                "activity": "Замени напряжение на 21.75 и предскажи вывод `%.1f`. Округление изменяет сохранённое значение или только его отображение?",
                "rules": ["Выбирай тип по требуемому диапазону и точности.", "Сверяй спецификатор `printf` с типом аргумента после продвижения.", "Для символьного литерала используй одинарные кавычки.", "Проверяй пределы до возможного переполнения."],
                "diagram": "Значение датчика → выбор представления → вывод через спецификатор формата.",
            },
        },
        "const_restrict": {
            "en": {
                "scene": "A vector routine reads two sensor arrays and writes a result array. The function can promise read-only access and state a no-alias contract, but the caller must keep that contract.",
                "model": "`const` limits writes through one access path; another non-const pointer may still refer to the same object. `restrict` is a caller promise about access to modified objects during a block execution. It is not a runtime check and does not guarantee faster code.",
                "why": "The read-only function accepts a `const float *`, so its body cannot assign through that pointer. This does not prove that no other alias can modify the array.",
                "fixed": "The second function uses `restrict` for separate input and output regions. The call satisfies the promise because `left`, `right`, and `output` are distinct arrays.",
                "edge": "If the output overlaps an input in a way that violates the restrict association, behavior is undefined. Never add `restrict` as a guess; prove the caller's data layout first.",
                "activity": "What changes if `output` points into `left`? Identify which promise is violated before deciding whether the call is valid.",
                "rules": ["Use `const` to block writes through a pointer.", "`const` does not make every alias read-only.", "Use `restrict` only when the caller can guarantee the access contract.", "Treat `restrict` as a correctness promise, not a speed switch."],
                "diagram": "Two non-overlapping input regions → read through const/restrict pointers → write a separate restrict output region.",
            },
            "az": {
                "scene": "Vektor funksiyası iki sensor massivini oxuyub nəticəni üçüncü massivə yazır. Funksiya oxu girişinə söz verə və alias olmaması müqaviləsi qoya bilər, amma çağıran tərəf bu şərti qorumalıdır.",
                "model": "`const` bir giriş yolu ilə yazmağı məhdudlaşdırır; başqa dəyişən pointer yenə həmin obyektə baxa bilər. `restrict` blok icrası zamanı dəyişdirilən obyektlərə giriş barədə çağıranın verdiyi müqavilədir. O, icra vaxtı yoxlama və ya sürət zəmanəti deyil.",
                "why": "Oxu funksiyası `const float *` qəbul edir; buna görə funksiya gövdəsi həmin pointer vasitəsilə yazmır. Bu, başqa aliasın massivi dəyişə bilmədiyini sübut etmir.",
                "fixed": "İkinci funksiya ayrı giriş və çıxış sahələri üçün `restrict` işlədər. `left`, `right` və `output` ayrı massivlər olduğu üçün çağırış müqaviləyə uyğundur.",
                "edge": "Çıxış restrict əlaqəsini pozacaq şəkildə girişlə üst-üstə düşərsə, davranış müəyyən edilməmiş olur. Çağıranın yaddaş düzülüşünü yoxlamadan `restrict` əlavə etmə.",
                "activity": "`output` `left` massivinin içini göstərsə nə dəyişər? Çağırışın düzgün olub-olmadığını müəyyən etməzdən əvvəl hansı müqavilənin pozulduğunu tap.",
                "rules": ["Pointer vasitəsilə yazmanı qadağan etmək üçün `const` işlət.", "`const` bütün aliasları dəyişməz etmir.", "`restrict` yalnız çağıran tərəf giriş müqaviləsini təmin edə biləndə işlət.", "`restrict`-i sürət düyməsi yox, düzgünlük öhdəliyi say."],
                "diagram": "Üst-üstə düşməyən iki giriş sahəsi → const/restrict ilə oxu → ayrıca restrict çıxış sahəsinə yaz.",
            },
            "tr": {
                "scene": "Bir vektör işlevi iki sensör dizisini okur ve sonucu üçüncü diziye yazar. İşlev salt okunur erişim sözü verebilir ve örtüşmeme sözleşmesi koyabilir; ancak çağıran bu sözleşmeyi korumalıdır.",
                "model": "`const`, tek bir erişim yolundan yazmayı engeller; başka bir değiştirilebilir işaretçi yine aynı nesneyi gösterebilir. `restrict`, blok yürütülürken değiştirilen nesnelere erişim hakkında çağıranın verdiği sözleşmedir. Çalışma zamanı denetimi veya hız garantisi değildir.",
                "why": "Salt okunur işlev `const float *` alır; gövde bu işaretçi üzerinden yazamaz. Bu, başka bir aliasın diziyi değiştiremeyeceğini kanıtlamaz.",
                "fixed": "İkinci işlev, ayrı girdi ve çıktı bölgeleri için `restrict` kullanır. `left`, `right` ve `output` ayrı diziler olduğundan çağrı sözleşmeye uyar.",
                "edge": "Çıktı, restrict ilişkisini bozacak biçimde bir girdiyle örtüşürse davranış tanımsızdır. Çağıranın bellek düzenini kanıtlamadan `restrict` ekleme.",
                "activity": "`output`, `left` dizisinin içine işaret ederse ne değişir? Çağrının geçerli olup olmadığına karar vermeden önce hangi sözleşmenin bozulduğunu bul.",
                "rules": ["Bir erişim yolundan yazmayı engellemek için `const` kullan.", "`const` tüm aliasları değiştirilemez yapmaz.", "`restrict`’i yalnızca çağıran erişim sözleşmesini garanti edebiliyorsa kullan.", "`restrict`’i hız anahtarı değil, doğruluk sözü olarak gör."],
                "diagram": "Örtüşmeyen iki girdi bölgesi → const/restrict ile oku → ayrı restrict çıktı bölgesine yaz.",
            },
            "ru": {
                "scene": "Функция сложения векторов читает два массива датчиков и записывает результат в третий. Функция может обещать чтение без записи и задать контракт отсутствия перекрытия, но вызывающий код обязан его соблюдать.",
                "model": "`const` запрещает запись через один путь доступа; другой изменяемый указатель всё ещё может указывать на тот же объект. `restrict` — контракт вызывающего кода о доступе к изменяемым объектам в течение блока. Это не проверка во время выполнения и не гарантия ускорения.",
                "why": "Функция чтения принимает `const float *`, поэтому её тело не может записывать через этот указатель. Это не доказывает, что другой alias не изменит массив.",
                "fixed": "Во второй функции `restrict` задаёт отдельные области входных и выходных данных. Вызов соблюдает контракт, потому что `left`, `right` и `output` — разные массивы.",
                "edge": "Если выход перекрывает вход так, что нарушается контракт restrict, поведение неопределено. Не добавляй `restrict`, пока не проверено размещение данных у вызывающего кода.",
                "activity": "Что изменится, если `output` указывает внутрь `left`? Определи нарушенное обещание, прежде чем решать, допустим ли вызов.",
                "rules": ["Используй `const`, чтобы запретить запись через указатель.", "`const` не делает все alias неизменяемыми.", "Применяй `restrict`, только если вызывающий код гарантирует контракт.", "Считай `restrict` обещанием корректности, а не переключателем скорости."],
                "diagram": "Две неперекрывающиеся области входа → чтение через const/restrict → запись в отдельную область restrict.",
            },
        },
        "behavior_categories": {
            "en": {
                "scene": "A library behaves differently on two machines, and a test passes only with one compiler. Before blaming the platform, classify what the C standard actually guarantees.",
                "model": "Undefined behavior has no requirements imposed by the standard. Implementation-defined behavior is a permitted choice that the implementation must document. Unspecified behavior allows several outcomes without requiring the implementation to document which one it chooses.",
                "why": "Adding one to `INT_MAX` can overflow a signed `int`, which is undefined. The function call below is safe for 41, but changing its input to `INT_MAX` is not a portable test.",
                "fixed": "Check the limits before adding. The second program reports failure rather than performing signed overflow; it keeps behavior within the standard's guarantees.",
                "edge": "Whether plain `char` is signed is implementation-defined. The order of evaluating independent function arguments is unspecified. Do not confuse either with undefined behavior, and never rely on a result after undefined behavior.",
                "activity": "If two argument functions each print a different letter, must C print them in a fixed order? Classify the rule and explain why.",
                "rules": ["Undefined means no reliable result is promised.", "Implementation-defined choices must be documented by the implementation.", "Unspecified choices need not be documented.", "Split side-effecting expressions when order matters."],
                "diagram": "Standard guarantee → none (undefined) | documented implementation choice | permitted undocumented choice.",
            },
            "az": {
                "scene": "Kitabxana iki kompüterdə fərqli işləyir və test yalnız bir kompilyatorda keçir. Platformanı günahlandırmazdan əvvəl C standartının nəyi zəmanət etdiyini təsnif et.",
                "model": "Müəyyən edilməmiş davranışda standart nəticə üçün tələb qoymur. İcra mühitinin müəyyən etdiyi davranış icazəli seçimdir və implementasiya bu seçimi sənədləşdirməlidir. Müəyyən edilməmiş seçim bir neçə nəticəyə icazə verir, amma seçimin sənədləşdirilməsini tələb etmir.",
                "why": "`INT_MAX`-a bir əlavə etmək işarəli `int` daşmasına səbəb ola bilər və bu, müəyyən edilməmiş davranışdır. Aşağıdakı funksiya 41 üçün təhlükəsizdir; giriş `INT_MAX` olarsa, bu artıq daşınan test deyil.",
                "fixed": "Toplamadan əvvəl hədləri yoxla. İkinci proqram işarəli daşma yaratmaq əvəzinə uğursuzluq bildirir və standartın zəmanət verdiyi sahədə qalır.",
                "edge": "Sadə `char` tipinin işarəli olub-olmaması icra mühitinin müəyyən etdiyi davranışdır. Müstəqil funksiya arqumentlərinin qiymətləndirilmə sırası isə müəyyən edilməyib. Bunları müəyyən edilməmiş davranışla qarışdırma.",
                "activity": "İki arqument funksiyasının hər biri ayrı hərf çap edirsə, C hərflərin sabit sırada çıxmasını tələb edirmi? Qaydanı təsnif et və səbəbini izah et.",
                "rules": ["Müəyyən edilməmiş davranış etibarlı nəticə vəd etmir.", "İcra mühitinin müəyyən etdiyi seçim sənədləşdirilməlidir.", "Müəyyən edilməmiş seçim sənədləşdirilməyə bilər.", "Sıra vacibdirsə yan təsirli ifadələri ayır."],
                "diagram": "Standart zəmanəti → yoxdur (undefined) | sənədləşdirilmiş implementasiya seçimi | sənədləşdirilməyən icazəli seçim.",
            },
            "tr": {
                "scene": "Bir kütüphane iki makinede farklı davranıyor ve test yalnızca tek derleyicide geçiyor. Platformayı suçlamadan önce C standardının neyi garanti ettiğini sınıflandır.",
                "model": "Tanımsız davranışta standart hiçbir sonuç şartı koymaz. Uygulama tanımlı davranış, uygulamanın seçmesine izin verilen ve belgelemesi gereken seçenektir. Belirtilmemiş davranış birkaç sonuca izin verir, ancak seçimin belgelenmesini istemez.",
                "why": "`INT_MAX` değerine bir eklemek işaretli `int` taşmasına yol açabilir; bu tanımsız davranıştır. Aşağıdaki çağrı 41 için güvenlidir; girdiyi `INT_MAX` yapmak taşınabilir bir test değildir.",
                "fixed": "Toplamadan önce sınırları denetle. İkinci program işaretli taşma yapmak yerine başarısızlık bildirir ve standardın garantileri içinde kalır.",
                "edge": "Düz `char` türünün işaretli olup olmadığı uygulama tanımlıdır. Bağımsız işlev argümanlarının değerlendirilme sırası ise belirtilmemiştir. Bunları tanımsız davranışla karıştırma.",
                "activity": "İki argüman işlevi farklı harfler yazdırıyorsa C bunların sabit sırada çıkmasını şart koşar mı? Kuralı sınıflandırıp nedenini açıkla.",
                "rules": ["Tanımsız davranış güvenilir sonuç vaat etmez.", "Uygulama tanımlı seçim belgelenmelidir.", "Belirtilmemiş seçim belgelenmek zorunda değildir.", "Sıra önemliyse yan etkili ifadeleri ayır."],
                "diagram": "Standart garantisi → yok (tanımsız) | belgelenmiş uygulama seçimi | belgelenmesi gerekmeyen izinli seçim.",
            },
            "ru": {
                "scene": "Библиотека ведёт себя по-разному на двух машинах, а тест проходит только с одним компилятором. Прежде чем винить платформу, классифицируй гарантии стандарта C.",
                "model": "При неопределённом поведении стандарт не предъявляет требований к результату. Поведение, определяемое реализацией, допускает выбор, который реализация обязана документировать. Неуточнённое поведение допускает несколько вариантов, но не требует документировать выбранный.",
                "why": "Прибавление единицы к `INT_MAX` может переполнить знаковый `int`, что является неопределённым поведением. Вызов ниже безопасен для 41, но ввод `INT_MAX` уже не является переносимым тестом.",
                "fixed": "Проверяй пределы до сложения. Вторая программа сообщает об ошибке вместо знакового переполнения и остаётся в рамках гарантий стандарта.",
                "edge": "Знаковость обычного `char` определяется реализацией. Порядок вычисления независимых аргументов функции не уточнён. Не путай эти случаи с неопределённым поведением.",
                "activity": "Если две функции-аргумента печатают разные буквы, обязан ли C выводить их в фиксированном порядке? Классифицируй правило и объясни почему.",
                "rules": ["Неопределённое поведение не обещает надёжного результата.", "Выбор реализации должен быть документирован.", "Неуточнённый выбор можно не документировать.", "Разделяй выражения с побочными эффектами, если важен порядок."],
                "diagram": "Гарантия стандарта → отсутствует (undefined) | документируемый выбор реализации | разрешённый недокументируемый выбор.",
            },
        },
        "compiler_flags": {
            "en": {
                "scene": "A tiny C program works locally, but a release build hides a bug and is hard to debug. Separate compiler diagnostics from optimization and keep Debug and Release settings intentional.",
                "model": "A compiler flag changes a build decision: `-std` selects the language version, warning flags ask for diagnostics, `-g` keeps debug information, and `-O` selects optimization. These flags affect compilation, not the C source's meaning by themselves.",
                "why": "Start with a strict, easy-to-debug build. Warnings expose suspicious code; `-O0 -g` keeps the generated program easier to inspect while stepping through it.",
                "fixed": "A release build can use `-O2` after tests pass. MSVC uses different option spellings; do not copy GCC/Clang flags into a Visual Studio command.",
                "edge": "Optimization is not a correctness fix and can make debugging less direct. In CMake, `CMAKE_BUILD_TYPE` applies to single-configuration generators such as Makefiles/Ninja; multi-configuration generators select Debug or Release at build time.",
                "activity": "Remove `-Wall` from the debug command and introduce an unused variable. Which build makes the warning easiest to notice? Then explain why `-O2` does not replace tests.",
                "rules": ["Select the intended C standard explicitly.", "Keep useful warnings enabled during development.", "Use debug symbols for a Debug build.", "Optimize a tested Release build and keep its settings separate."],
                "diagram": "Source + standard + warnings + debug/optimization choices → compiler → Debug or Release executable.",
            },
            "az": {
                "scene": "Kiçik C proqramı sənin kompüterində işləyir, amma buraxılış yığımı xətanı gizlədir və sazlanması çətindir. Kompilyator xəbərdarlıqlarını optimallaşdırmadan ayır, Debug və Release seçimlərini məqsədli saxla.",
                "model": "Bayraq yığım qərarını dəyişir: `-std` dil versiyasını seçir, xəbərdarlıq bayraqları diaqnostika istəyir, `-g` sazlama məlumatını saxlayır, `-O` isə optimallaşdırma səviyyəsini seçir. Bayraqlar kompilyasiyaya təsir edir, C mənbəyinin mənasını öz-özünə dəyişmir.",
                "why": "Əvvəl ciddi və asan sazlanan yığım et. Xəbərdarlıqlar şübhəli kodu göstərir; `-O0 -g` addım-addım baxışı asanlaşdırır.",
                "fixed": "Testlər keçəndən sonra Release yığımında `-O2` istifadə et. MSVC fərqli seçim yazılışlarından istifadə edir; GCC/Clang bayraqlarını Visual Studio əmrinə köçürmə.",
                "edge": "Optimallaşdırma düzgünlüyü düzəltmir və sazlamanı çətinləşdirə bilər. CMake-də `CMAKE_BUILD_TYPE` Makefiles/Ninja kimi tək-konfiqurasiyalı generatorlar üçündür; çox-konfiqurasiyalı generator Debug/Release-i yığım zamanı seçir.",
                "activity": "Debug əmrindən `-Wall` bayrağını sil və istifadə olunmayan dəyişən əlavə et. Xəbərdarlığı hansı yığımda görmək asandır? Sonra `-O2`-nin niyə testləri əvəz etmədiyini izah et.",
                "rules": ["İstifadə olunan C standartını açıq seç.", "İnkişaf zamanı faydalı xəbərdarlıqları saxla.", "Debug yığımında sazlama məlumatı əlavə et.", "Test edilmiş Release yığımını optimallaşdır və seçimləri ayır."],
                "diagram": "Mənbə + standart + xəbərdarlıqlar + sazlama/optimallaşdırma seçimləri → kompilyator → Debug və ya Release proqramı.",
            },
            "tr": {
                "scene": "Küçük C programı yerelde çalışıyor, ancak Release derlemesi hatayı gizliyor ve hata ayıklamayı zorlaştırıyor. Derleyici tanılamalarını optimizasyondan ayır; Debug ve Release ayarlarını bilinçli seç.",
                "model": "Bir derleyici seçeneği derleme kararını değiştirir: `-std` dil sürümünü seçer, uyarı seçenekleri tanılama ister, `-g` hata ayıklama bilgisini saklar, `-O` optimizasyon düzeyini seçer. Bunlar derlemeyi etkiler; tek başına C kaynağının anlamını değiştirmez.",
                "why": "Önce sıkı ve hata ayıklaması kolay bir derleme yap. Uyarılar şüpheli kodu gösterir; `-O0 -g` adım adım incelemeyi kolaylaştırır.",
                "fixed": "Testler geçtikten sonra Release derlemesinde `-O2` kullan. MSVC farklı seçenek yazımları kullanır; GCC/Clang seçeneklerini Visual Studio komutuna kopyalama.",
                "edge": "Optimizasyon doğruluk hatasını düzeltmez ve hata ayıklamayı zorlaştırabilir. CMake’de `CMAKE_BUILD_TYPE`, Makefiles/Ninja gibi tek yapılandırmalı üreteçlere uygulanır; çok yapılandırmalı üreteç Debug veya Release’i derleme sırasında seçer.",
                "activity": "Debug komutundan `-Wall` seçeneğini kaldırıp kullanılmayan bir değişken ekle. Uyarıyı hangi derlemede fark etmek kolay? `-O2` neden testlerin yerini tutmaz, açıkla.",
                "rules": ["Kullanılan C standardını açıkça seç.", "Geliştirme sırasında yararlı uyarıları açık tut.", "Debug derlemesine hata ayıklama bilgisi ekle.", "Test edilmiş Release derlemesini optimize et ve ayarları ayır."],
                "diagram": "Kaynak + standart + uyarılar + hata ayıklama/optimizasyon seçimleri → derleyici → Debug veya Release çalıştırılabilir dosyası.",
            },
            "ru": {
                "scene": "Небольшая программа C работает локально, но Release-сборка скрывает ошибку и затрудняет отладку. Отделяй диагностику компилятора от оптимизации и осознанно настраивай Debug и Release.",
                "model": "Флаг меняет решение сборки: `-std` выбирает версию языка, флаги предупреждений включают диагностику, `-g` сохраняет отладочные данные, `-O` задаёт оптимизацию. Эти флаги влияют на компиляцию, но сами по себе не меняют смысл исходного кода C.",
                "why": "Начни со строгой сборки, удобной для отладки. Предупреждения показывают подозрительный код; `-O0 -g` упрощает пошаговую проверку.",
                "fixed": "После успешных тестов для Release можно использовать `-O2`. У MSVC другой синтаксис параметров; не копируй флаги GCC/Clang в команду Visual Studio.",
                "edge": "Оптимизация не исправляет ошибки корректности и может усложнить отладку. В CMake `CMAKE_BUILD_TYPE` относится к генераторам одной конфигурации, например Makefiles/Ninja; многоконфигурационный генератор выбирает Debug или Release при сборке.",
                "activity": "Убери `-Wall` из команды Debug и добавь неиспользуемую переменную. В какой сборке предупреждение заметнее? Объясни, почему `-O2` не заменяет тесты.",
                "rules": ["Явно выбирай стандарт C.", "Оставляй полезные предупреждения включёнными при разработке.", "Добавляй отладочные символы в Debug.", "Оптимизируй протестированную Release-сборку и разделяй настройки."],
                "diagram": "Исходный код + стандарт + предупреждения + параметры отладки/оптимизации → компилятор → Debug или Release программа.",
            },
        },
    },
    "rust": {
        "002_rust_basics": {
            "en": {
                "scene": "A device receives four temperature readings and must report their total and count how many meet a threshold. The code should make both the changing state and loop boundary visible.",
                "model": "`let` creates a binding, immutable by default. `mut` opts into reassignment. A range `0..n` includes its start and excludes its end, so it visits exactly `n` indices starting at zero. Rust infers integer types here from how values are used.",
                "stage1": "Indexing makes the boundary rule explicit, but the loop must stop before `readings.len()`; including the endpoint would access one past the array.",
                "fixed": "The second loop iterates over values directly. It still uses `mut` only for the changing counter, while each reading binding stays immutable.",
                "edge": "An empty array is safe: both loops run zero times and the total remains zero. `0..=readings.len()` is not safe for indexing because the inclusive endpoint is out of bounds.",
                "activity": "Predict the total and the number of readings at least 20 before running the examples. Then change one reading and recompute.",
                "rules": ["Bindings are immutable unless declared `mut`.", "Use `0..len` when indexing because the end is excluded.", "Prefer iterating over values when the index is not needed.", "Check empty inputs and boundary conditions."],
                "diagram": "Array length 4 → indices 0, 1, 2, 3 → exclusive end 4 is never indexed.",
            },
            "az": {
                "scene": "Cihaz dörd temperatur ölçümü alır; cəmi hesablamalı və həddi keçənlərin sayını tapmalıdır. Kod dəyişən vəziyyəti və dövr sərhədini aydın göstərməlidir.",
                "model": "`let` standart olaraq dəyişməyən bağlama yaradır. `mut` yenidən mənimsətməyə icazə verir. `0..n` başlanğıcı daxil, son həddi xaric edir; beləliklə sıfırdan başlayan `n` indeks alınır. Rust istifadə yerinə görə tam ədəd tipini çıxarır.",
                "stage1": "İndeksləmə sərhəd qaydasını görünən edir, amma dövr `readings.len()`-dən əvvəl dayanmalıdır; son həddi daxil etmək massivdən kənar oxunuş yaradar.",
                "fixed": "İkinci dövr qiymətləri birbaşa gəzir. Yalnız dəyişən sayğac `mut` olur, hər ölçü bağlaması isə dəyişməz qalır.",
                "edge": "Boş massiv təhlükəsizdir: hər iki dövr sıfır dəfə işləyir və cəm sıfır qalır. `0..=readings.len()` indeksləmədə təhlükəsiz deyil, çünki daxil edilən son hədd massivdən kənardadır.",
                "activity": "Nümunələri işə salmazdan əvvəl cəmi və 20-dən az olmayan ölçülərin sayını təxmin et. Sonra bir ölçünü dəyişib yenidən hesabla.",
                "rules": ["Bağlama `mut` olmadıqca dəyişməzdir.", "İndeksləmədə son hədd xaric olduğuna görə `0..len` işlət.", "İndeks lazım deyilsə qiymətləri birbaşa gəz.", "Boş girişləri və sərhədləri yoxla."],
                "diagram": "Uzunluğu 4 olan massiv → 0, 1, 2, 3 indeksləri → xaric edilən 4 indekslənmir.",
            },
            "tr": {
                "scene": "Bir cihaz dört sıcaklık ölçümü alıyor; toplamı raporlamalı ve eşik değere ulaşanların sayısını bulmalı. Kod, değişen durumu ve döngü sınırını görünür kılmalı.",
                "model": "`let` varsayılan olarak değiştirilemez bir bağlama oluşturur. `mut` yeniden atamaya izin verir. `0..n`, başlangıcı içerir ve bitişi dışlar; sıfırdan başlayan `n` indeks dolaşılır. Rust, kullanıma göre tamsayı türünü çıkarır.",
                "stage1": "İndeksleme sınır kuralını görünür kılar; ancak döngü `readings.len()` değerinden önce durmalıdır. Bitişi dahil etmek dizi dışına erişir.",
                "fixed": "İkinci döngü değerleri doğrudan dolaşır. Yalnızca değişen sayaç `mut` olur; her ölçüm bağlaması değiştirilemez kalır.",
                "edge": "Boş dizi güvenlidir: iki döngü de sıfır kez çalışır ve toplam sıfır kalır. `0..=readings.len()` indekslemede güvenli değildir; dahil edilen son değer sınır dışıdır.",
                "activity": "Örnekleri çalıştırmadan önce toplamı ve 20 veya üzerindeki ölçüm sayısını tahmin et. Sonra bir ölçümü değiştirip yeniden hesapla.",
                "rules": ["Bağlamalar `mut` olmadıkça değiştirilemez.", "Bitiş dışlandığı için indekslemede `0..len` kullan.", "İndeks gerekmiyorsa değerleri doğrudan dolaş.", "Boş girdiyi ve sınırları denetle."],
                "diagram": "Uzunluğu 4 olan dizi → 0, 1, 2, 3 indeksleri → dışlanan 4 indeksi kullanılmaz.",
            },
            "ru": {
                "scene": "Устройство получает четыре измерения температуры: нужно вывести сумму и посчитать значения не ниже порога. Код должен явно показывать изменяемое состояние и границы цикла.",
                "model": "`let` создаёт неизменяемую по умолчанию привязку. `mut` разрешает повторное присваивание. Диапазон `0..n` включает начало, но исключает конец, поэтому перебирает ровно `n` индексов с нуля. Rust выводит целочисленный тип из контекста.",
                "stage1": "Индексация делает границу явной, но цикл должен остановиться до `readings.len()`; включение конечного индекса выйдет за массив.",
                "fixed": "Во втором цикле перебираются сами значения. `mut` нужен только изменяемому счётчику, привязки отдельных измерений остаются неизменяемыми.",
                "edge": "Пустой массив безопасен: оба цикла выполнятся ноль раз, сумма останется нулевой. Диапазон `0..=readings.len()` для индексации опасен: включённый конец находится за границей.",
                "activity": "До запуска предскажи сумму и количество значений не ниже 20. Затем измени одно измерение и пересчитай.",
                "rules": ["Привязки неизменяемы, пока не указано `mut`.", "Для индексации используй `0..len`: конец исключён.", "Если индекс не нужен, перебирай значения напрямую.", "Проверяй пустой ввод и границы."],
                "diagram": "Массив длины 4 → индексы 0, 1, 2, 3 → исключённый индекс 4 не используется.",
            },
        }
    },
}


TERM_DATA = {
    "c": {
        "types_basics": {
            "en": [
                ("C int type", "A signed integer type for whole-number values within an implementation-defined range.", "The lesson stores a whole sample count and warns that signed overflow is not safe.", "int samples = 4;"),
                ("C double type", "A floating-point type commonly used when a calculation needs a fractional value.", "The sensor voltage keeps its fractional part in a double.", "double voltage = 21.75;"),
                ("C char type", "An integer type sized to represent character values.", "The status letter is stored as a character constant.", "char status = 'A';"),
                ("printf format specifier", "A conversion in a printf format string that must match the corresponding argument type.", "The example pairs %d, %f, and %c with int, double, and char values.", 'printf("%d %.1f %c", samples, voltage, status);'),
            ],
            "az": [
                ("C int tipi", "İcra mühitinin müəyyən etdiyi diapazonda tam ədədlər saxlayan işarəli tip.", "Dərsdə nümunə sayı saxlanılır və işarəli daşmanın təhlükəsiz olmadığı göstərilir.", "int samples = 4;"),
                ("C double tipi", "Kəsr hissəli hesablamalar üçün istifadə olunan üzən nöqtəli tip.", "Sensor gərginliyinin kəsr hissəsi double dəyişənində saxlanılır.", "double voltage = 21.75;"),
                ("C char tipi", "Simvol qiymətlərini təmsil edə bilən ölçüdə tam ədəd tipi.", "Status hərfi simvol sabiti kimi saxlanılır.", "char status = 'A';"),
                ("printf format göstəricisi", "printf format sətrində müvafiq arqumentin tipi ilə uyğunlaşmalı olan çevirmə.", "Nümunədə %d, %f və %c uyğun olaraq int, double və char ilə qoşalaşır.", 'printf("%d %.1f %c", samples, voltage, status);'),
            ],
            "tr": [
                ("C int türü", "Uygulamanın belirlediği aralıkta tam sayı değerleri tutan işaretli tür.", "Ders örnek sayısını saklar ve işaretli taşmanın güvenli olmadığını belirtir.", "int samples = 4;"),
                ("C double türü", "Kesirli değer gerektiren hesaplarda kullanılan kayan noktalı tür.", "Sensör geriliminin kesirli bölümü double içinde korunur.", "double voltage = 21.75;"),
                ("C char türü", "Karakter değerlerini temsil edebilecek boyutta bir tamsayı türü.", "Durum harfi karakter sabiti olarak saklanır.", "char status = 'A';"),
                ("printf biçim belirteci", "printf biçim dizesinde karşılık gelen argüman türüyle eşleşmesi gereken dönüşüm.", "Örnek %d, %f ve %c belirteçlerini int, double ve char ile eşleştirir.", 'printf("%d %.1f %c", samples, voltage, status);'),
            ],
            "ru": [
                ("Тип C int", "Знаковый целочисленный тип с диапазоном, определяемым реализацией.", "В уроке он хранит число измерений; переполнение знакового значения небезопасно.", "int samples = 4;"),
                ("Тип C double", "Тип с плавающей точкой для значений, которым нужна дробная часть.", "Дробная часть напряжения датчика сохраняется в double.", "double voltage = 21.75;"),
                ("Тип C char", "Целочисленный тип размером, подходящим для представления символьных значений.", "Буква состояния хранится как символьная константа.", "char status = 'A';"),
                ("Спецификатор printf", "Преобразование в строке формата printf, соответствующее типу аргумента.", "В примере %d, %f и %c соответствуют int, double и char.", 'printf("%d %.1f %c", samples, voltage, status);'),
            ],
        },
    }
}

TERM_DATA["rust"] = {
    "002_rust_basics": {
        "en": [
            ("Binding", "A name associated with a value in a Rust scope.", "The lesson uses bindings for the readings and their running total.", "let readings = [18, 21, 24, 17];"),
            ("Mutability", "Whether a binding permits reassignment or mutation of its value.", "Bindings are immutable unless `mut` is written explicitly.", "let mut total = 0;"),
            ("Range expression", "An iterator-producing expression that describes a sequence of values.", "The exclusive end in `0..len` avoids visiting an invalid final index.", "for index in 0..readings.len()"),
        ],
        "az": [
            ("Bağlama", "Rust əhatəsində bir adı qiymətlə əlaqələndirən elan.", "Dərsdə ölçülər və dəyişən cəm üçün bağlamalar yaradılır.", "let readings = [18, 21, 24, 17];"),
            ("Dəyişkənlik", "Bağlamanın yenidən mənimsətməyə və ya qiyməti dəyişməyə icazə verib-verməməsi.", "Bağlama açıq şəkildə `mut` yazılmayınca dəyişməzdir.", "let mut total = 0;"),
            ("Diapazon ifadəsi", "Qiymətlər ardıcıllığını təsvir edən iterator yaradan ifadə.", "`0..len`-də son həddin xaric olması etibarsız son indeksin işlənməsinin qarşısını alır.", "for index in 0..readings.len()"),
        ],
        "tr": [
            ("Bağlama", "Rust kapsamında bir adı bir değerle ilişkilendiren bildirim.", "Ders, ölçümler ve biriken toplam için bağlamalar kullanır.", "let readings = [18, 21, 24, 17];"),
            ("Değiştirilebilirlik", "Bir bağlamanın yeniden atamaya veya değerini değiştirmeye izin verip vermemesi.", "Bağlamalar açıkça `mut` yazılmadıkça değiştirilemez.", "let mut total = 0;"),
            ("Aralık ifadesi", "Bir değer dizisini tanımlayan ve yineleyici üreten ifade.", "`0..len` bitişi dışladığı için geçersiz son indeksin kullanılmasını önler.", "for index in 0..readings.len()"),
        ],
        "ru": [
            ("Привязка", "Объявление, связывающее имя со значением в области видимости Rust.", "В уроке привязки хранят измерения и текущую сумму.", "let readings = [18, 21, 24, 17];"),
            ("Изменяемость", "Разрешает ли привязка повторное присваивание или изменение значения.", "Привязки неизменяемы, пока явно не указано `mut`.", "let mut total = 0;"),
            ("Выражение диапазона", "Выражение, создающее итератор для последовательности значений.", "Исключённый конец `0..len` не даёт обратиться к последнему индексу за границей.", "for index in 0..readings.len()"),
        ],
    }
}

TERM_DATA["c"].update({
    "const_restrict": {
        "en": [
            ("C const qualifier", "Prevents writes through a particular qualified access path.", "Other non-const aliases may still refer to the same object.", "const float *values"),
            ("C restrict qualifier", "A caller-provided aliasing contract for accesses based on a restricted pointer.", "The caller must avoid conflicting access to modified objects during the relevant block execution.", "float * restrict output"),
        ],
        "az": [
            ("C const kvalifikatoru", "Müəyyən giriş yolu vasitəsilə yazmağı qadağan edir.", "Başqa dəyişən aliaslar yenə eyni obyektə baxa bilər.", "const float *values"),
            ("C restrict kvalifikatoru", "Restrict pointer əsasında girişlər üçün çağıranın verdiyi alias müqaviləsidir.", "Çağıran uyğun blok icrası zamanı dəyişdirilən obyektə ziddiyyətli girişə yol verməməlidir.", "float * restrict output"),
        ],
        "tr": [
            ("C const niteleyicisi", "Belirli bir niteleyicili erişim yolu üzerinden yazmayı engeller.", "Başka değiştirilebilir aliaslar aynı nesneyi göstermeye devam edebilir.", "const float *values"),
            ("C restrict niteleyicisi", "Kısıtlı işaretçiye dayalı erişimler için çağıranın verdiği alias sözleşmesidir.", "Çağıran, ilgili blok yürütülürken değiştirilen nesneye çakışan erişimleri önlemelidir.", "float * restrict output"),
        ],
        "ru": [
            ("Квалификатор C const", "Запрещает запись через определённый путь доступа.", "Другие изменяемые alias всё ещё могут указывать на тот же объект.", "const float *values"),
            ("Квалификатор C restrict", "Контракт вызывающего кода об alias-доступе через ограниченный указатель.", "В соответствующем блоке вызывающий код не должен конфликтно обращаться к изменяемому объекту.", "float * restrict output"),
        ],
    },
    "behavior_categories": {
        "en": [
            ("Undefined behavior", "Behavior for which the C standard imposes no requirements.", "Signed integer overflow is one example; the program cannot rely on its result.", "INT_MAX + 1"),
            ("Implementation-defined behavior", "A permitted implementation choice that the implementation must document.", "The signedness of plain char is an implementation-defined choice.", "CHAR_MIN"),
            ("Unspecified behavior", "One of several permitted outcomes, with no requirement to document which is chosen.", "The evaluation order of independent function arguments is unspecified.", "f() + g()"),
        ],
        "az": [
            ("Müəyyən edilməmiş davranış", "C standartının nəticə üçün heç bir tələb qoymadığı davranış.", "İşarəli tam ədəd daşması nümunədir; proqram nəticəyə güvənə bilməz.", "INT_MAX + 1"),
            ("İcra mühitinin müəyyən etdiyi davranış", "İcazə verilən və implementasiyanın sənədləşdirməli olduğu seçim.", "Sadə char tipinin işarəli olması belə seçimdir.", "CHAR_MIN"),
            ("Müəyyən edilməmiş seçim", "Bir neçə icazəli nəticədən biridir; hansının seçildiyi sənədləşdirilməyə bilər.", "Müstəqil funksiya arqumentlərinin qiymətləndirilmə sırası belədir.", "f() + g()"),
        ],
        "tr": [
            ("Tanımsız davranış", "C standardının sonuç için hiçbir gereklilik koymadığı davranış.", "İşaretli tamsayı taşması örnektir; program sonucuna güvenemez.", "INT_MAX + 1"),
            ("Uygulama tanımlı davranış", "İzin verilen ve uygulamanın belgelemek zorunda olduğu seçim.", "Düz char türünün işaretli olup olmaması buna örnektir.", "CHAR_MIN"),
            ("Belirtilmemiş davranış", "İzin verilen birkaç sonuçtan biri; hangisinin seçildiğinin belgelenmesi gerekmez.", "Bağımsız işlev argümanlarının değerlendirme sırası belirtilmemiştir.", "f() + g()"),
        ],
        "ru": [
            ("Неопределённое поведение", "Поведение, для которого стандарт C не задаёт требований к результату.", "Переполнение знакового целого — пример; программа не может полагаться на результат.", "INT_MAX + 1"),
            ("Поведение, определяемое реализацией", "Допустимый выбор реализации, который она обязана документировать.", "Знаковость обычного char — такой выбор.", "CHAR_MIN"),
            ("Неуточнённое поведение", "Один из нескольких допустимых результатов; документировать выбранный не требуется.", "Порядок вычисления независимых аргументов функции не уточнён.", "f() + g()"),
        ],
    },
    "compiler_flags": {
        "en": [
            ("Compiler flag", "A command-line option that selects a language, diagnostic, debug, or build behavior.", "Different compilers can use different option spellings.", "-std=c17 -Wall"),
            ("Optimization level", "A build setting that controls transformations intended to improve runtime or code size.", "Higher optimization can make debugging less direct; it does not repair incorrect code.", "-O2"),
            ("Debug symbols", "Metadata that helps a debugger map machine instructions back to source code and variables.", "The `-g` option requests debug information from GCC and Clang.", "-g"),
        ],
        "az": [
            ("Kompilyator bayrağı", "Dil, diaqnostika, sazlama və ya yığım davranışını seçən əmr sətri seçimi.", "Müxtəlif kompilyatorlarda seçimlərin yazılışı fərqlənə bilər.", "-std=c17 -Wall"),
            ("Optimallaşdırma səviyyəsi", "İcra sürəti və ya proqram ölçüsünü yaxşılaşdırmağa yönələn çevirmələrin səviyyəsi.", "Yüksək səviyyə sazlamanı çətinləşdirə bilər, amma yanlış kodu düzəltmir.", "-O2"),
            ("Sazlama simvolları", "Sazlayıcıya maşın əmrlərini mənbə kodu və dəyişənlərlə əlaqələndirməyə kömək edən metadata.", "GCC və Clang-da `-g` sazlama məlumatı istəyir.", "-g"),
        ],
        "tr": [
            ("Derleyici seçeneği", "Dil, tanılama, hata ayıklama veya derleme davranışını seçen komut satırı parametresi.", "Farklı derleyicilerde seçenek yazımları değişebilir.", "-std=c17 -Wall"),
            ("Optimizasyon düzeyi", "Çalışma süresini veya kod boyutunu iyileştirmeyi amaçlayan dönüşümlerin düzeyi.", "Yüksek düzey hata ayıklamayı zorlaştırabilir; yanlış kodu düzeltmez.", "-O2"),
            ("Hata ayıklama sembolleri", "Hata ayıklayıcının makine komutlarını kaynak kod ve değişkenlerle ilişkilendirmesine yardım eden üstveri.", "GCC ve Clang’da `-g` hata ayıklama bilgisi ister.", "-g"),
        ],
        "ru": [
            ("Флаг компилятора", "Параметр командной строки, выбирающий язык, диагностику, отладку или поведение сборки.", "У разных компиляторов синтаксис параметров может отличаться.", "-std=c17 -Wall"),
            ("Уровень оптимизации", "Настройка преобразований для повышения скорости выполнения или уменьшения размера кода.", "Высокий уровень может усложнить отладку, но не исправляет неверный код.", "-O2"),
            ("Отладочные символы", "Метаданные, связывающие машинные инструкции с исходным кодом и переменными для отладчика.", "Параметр `-g` запрашивает отладочные данные GCC и Clang.", "-g"),
        ],
    },
})


def t(value, **extra):
    return {"type": "text", "text": value, **extra}


def h(value):
    return t(value + "\n", bold=True)


def d(title, value):
    return {"type": "detail", "title": title, "text": value}


def c(language, source):
    return {"type": "code", "language": language, "code": source, "showCopyButton": language != "text"}


def images(data):
    return [span for span in data.get("spans", []) if span.get("type") == "image"]


def lesson_spans(course, stem, locale, content):
    if course == "c" and stem == "types_basics":
        stages = [
            ("Stage 1: a lossy choice", "Mərhələ 1: məlumatı itirən seçim", "Aşama 1: bilgi kaybı", "Этап 1: потеря данных"),
            ("Stage 2: represent the value you have", "Mərhələ 2: qiyməti uyğun təmsil et", "Aşama 2: değeri doğru temsil et", "Этап 2: выбери подходящее представление"),
        ]
        return [
            h({"en": "Scene: reading a sensor report", "az": "Səhnə: sensor hesabatını oxu", "tr": "Sahne: sensör raporunu oku", "ru": "Ситуация: отчёт датчика"}[locale]),
            t(content["scene"] + "\n\n"),
            d({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], content["model"]),
            h(stages[0][("en", "az", "tr", "ru").index(locale)]),
            c("c", '#include <stdio.h>\n\nint main(void) {\n    int voltage = 21.7;\n    printf("%d\\n", voltage);\n    return 0;\n}'),
            t(content["why"] + "\n\n"),
            h(stages[1][("en", "az", "tr", "ru").index(locale)]),
            c("c", """#include <stdio.h>\n\nint main(void) {\n    int samples = 4;\n    double voltage = 21.7;\n    char status = 'A';\n    printf("%d %.1f %c\\n", samples, voltage, status);\n    return 0;\n}"""),
            d({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], content["edge"]),
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            {"type": "diagram", "id": "c_types_flow_" + locale, "caption": {"en": "Choose a type for the value, then use a matching output conversion.", "az": "Qiymətə uyğun tip seç, sonra uyğun çıxış çevirməsindən istifadə et.", "tr": "Değere uygun türü seç, ardından eşleşen çıktı dönüşümünü kullan.", "ru": "Выбери тип для значения и соответствующее преобразование вывода."}[locale], "alt": "C object type → stored value → printf conversion"},
            h({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            t("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"),
        ]
    if course == "c" and stem == "const_restrict":
        return [
            h({"en": "Scene: a vector routine", "az": "Səhnə: vektor funksiyası", "tr": "Sahne: vektör işlevi", "ru": "Ситуация: обработка векторов"}[locale]),
            t(content["scene"] + "\n\n"),
            d({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], content["model"]),
            h({"en": "Stage 1: a read-only view", "az": "Mərhələ 1: yalnız oxunan baxış", "tr": "Aşama 1: salt okunur görünüm", "ru": "Этап 1: доступ только для чтения"}[locale]),
            c("c", '#include <stddef.h>\n#include <stdio.h>\n\nvoid print_values(const float *values, size_t count) {\n    for (size_t i = 0; i < count; ++i) {\n        printf("%.1f ", values[i]);\n    }\n    putchar(\'\\n\');\n}\n\nint main(void) {\n    const float samples[] = {1.0f, 2.5f, 4.0f};\n    print_values(samples, 3);\n    return 0;\n}'),
            t(content["why"] + "\n\n"),
            h({"en": "Stage 2: state the non-overlap contract", "az": "Mərhələ 2: üst-üstə düşməmə müqaviləsi", "tr": "Aşama 2: örtüşmeme sözleşmesini belirt", "ru": "Этап 2: задай контракт неперекрытия"}[locale]),
            c("c", '#include <stddef.h>\n#include <stdio.h>\n\nvoid add_vectors(size_t count,\n                 const float * restrict left,\n                 const float * restrict right,\n                 float * restrict output) {\n    for (size_t i = 0; i < count; ++i) {\n        output[i] = left[i] + right[i];\n    }\n}\n\nint main(void) {\n    const float left[] = {1.0f, 2.0f};\n    const float right[] = {10.0f, 20.0f};\n    float output[2];\n    add_vectors(2, left, right, output);\n    printf("%.1f %.1f\\n", output[0], output[1]);\n    return 0;\n}'),
            t(content["fixed"] + "\n\n"),
            d({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], content["edge"]),
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            {"type": "diagram", "id": "c_restrict_contract_" + locale, "caption": content["diagram"], "alt": content["diagram"]},
            h({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            t("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"),
        ]
    if course == "c" and stem == "behavior_categories":
        return [
            h({"en": "Scene: a portable library", "az": "Səhnə: daşına bilən kitabxana", "tr": "Sahne: taşınabilir bir kütüphane", "ru": "Ситуация: переносимая библиотека"}[locale]),
            t(content["scene"] + "\n\n"),
            d({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], content["model"]),
            h({"en": "Stage 1: identify the boundary", "az": "Mərhələ 1: sərhədi müəyyən et", "tr": "Aşama 1: sınırı belirle", "ru": "Этап 1: найди границу"}[locale]),
            c("c", '#include <limits.h>\n\nint increment(int value) {\n    /* If value is INT_MAX, signed overflow is undefined. */\n    return value + 1;\n}\n\nint main(void) {\n    return increment(41);\n}'),
            t(content["why"] + "\n\n"),
            h({"en": "Stage 2: check before adding", "az": "Mərhələ 2: toplamadan əvvəl yoxla", "tr": "Aşama 2: toplamadan önce denetle", "ru": "Этап 2: проверь до сложения"}[locale]),
            c("c", '#include <limits.h>\n#include <stdbool.h>\n#include <stddef.h>\n#include <stdio.h>\n\nbool add_ints(int left, int right, int *result) {\n    if (result == NULL) return false;\n    if (right > 0 && left > INT_MAX - right) return false;\n    if (right < 0 && left < INT_MIN - right) return false;\n    *result = left + right;\n    return true;\n}\n\nint main(void) {\n    int result;\n    if (add_ints(20, 22, &result)) printf("%d\\n", result);\n    return 0;\n}'),
            t(content["fixed"] + "\n\n"),
            d({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], content["edge"]),
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            {"type": "diagram", "id": "c_behavior_categories_" + locale, "caption": content["diagram"], "alt": content["diagram"]},
            h({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            t("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"),
        ]
    if course == "c" and stem == "compiler_flags":
        return [
            h({"en": "Scene: debug and release builds", "az": "Səhnə: sazlama və buraxılış yığımları", "tr": "Sahne: hata ayıklama ve sürüm derlemeleri", "ru": "Ситуация: сборки Debug и Release"}[locale]),
            t(content["scene"] + "\n\n"),
            d({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], content["model"]),
            h({"en": "Stage 1: keep diagnostics and debug symbols", "az": "Mərhələ 1: xəbərdarlıq və sazlama məlumatı", "tr": "Aşama 1: tanılama ve hata ayıklama bilgisini koru", "ru": "Этап 1: диагностика и отладочные данные"}[locale]),
            c("bash", "gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g main.c -o app-debug\n./app-debug"),
            t(content["why"] + "\n\n"),
            h({"en": "Stage 2: build a tested release", "az": "Mərhələ 2: sınaqdan keçmiş buraxılış yığımı", "tr": "Aşama 2: test edilmiş sürümü derle", "ru": "Этап 2: собери проверенную Release-версию"}[locale]),
            c("bash", "gcc -std=c17 -Wall -Wextra -Wpedantic -O2 main.c -o app-release\n./app-release\n\n# MSVC uses different option spellings:\ncl /std:c17 /W4 /O2 main.c"),
            t(content["fixed"] + "\n\n"),
            d({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], content["edge"]),
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            {"type": "diagram", "id": "c_build_flags_" + locale, "caption": content["diagram"], "alt": content["diagram"]},
            h({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            t("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"),
        ]
    if course == "rust":
        return [
            h({"en": "Scene: summarize temperature readings", "az": "Səhnə: temperatur ölçülərini ümumiləşdir", "tr": "Sahne: sıcaklık ölçümlerini özetle", "ru": "Ситуация: подсчёт температур"}[locale]),
            t(content["scene"] + "\n\n"),
            d({"en": "Mental model", "az": "Zehni model", "tr": "Zihinsel model", "ru": "Ментальная модель"}[locale], content["model"]),
            h({"en": "Stage 1: make the boundary visible", "az": "Mərhələ 1: sərhədi görünən et", "tr": "Aşama 1: sınırı görünür kıl", "ru": "Этап 1: покажи границу цикла"}[locale]),
            c("rust", 'fn main() {\n    let readings = [18, 21, 24, 17];\n    let mut total = 0;\n    for index in 0..readings.len() {\n        total += readings[index];\n    }\n    println!("{total}");\n}'),
            t(content["stage1"] + "\n\n"),
            h({"en": "Stage 2: iterate over values", "az": "Mərhələ 2: qiymətləri birbaşa gəz", "tr": "Aşama 2: değerleri doğrudan dolaş", "ru": "Этап 2: перебирай значения"}[locale]),
            c("rust", 'fn main() {\n    let readings = [18, 21, 24, 17];\n    let mut warm = 0;\n    for temperature in readings {\n        if temperature >= 20 {\n            warm += 1;\n        }\n    }\n    println!("{warm}");\n}'),
            t(content["fixed"] + "\n\n"),
            d({"en": "Edge case", "az": "Sərhəd halı", "tr": "Sınır durumu", "ru": "Граничный случай"}[locale], content["edge"]),
            {"type": "tip", "title": {"en": "Try it", "az": "Özün yoxla", "tr": "Sen dene", "ru": "Попробуй"}[locale], "text": content["activity"]},
            {"type": "warning", "title": {"en": "Common trap", "az": "Yayğın səhv", "tr": "Yaygın hata", "ru": "Частая ошибка"}[locale], "text": content["edge"]},
            {"type": "diagram", "id": "rust_ranges_" + locale, "caption": content["diagram"], "alt": content["diagram"]},
            h({"en": "Rules to keep", "az": "Yadda saxla", "tr": "Uygulanabilir kurallar", "ru": "Практические правила"}[locale]),
            t("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n"),
        ]
    return []


def update_glossary(course, locale, terms):
    path = ROOT / "courses" / course / locale / "dictionary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [entry for section in data.get("sections", []) for entry in section.get("entries", [])]
    known = {entry.get("term", "").casefold() for entry in entries}
    section = next((item for item in data.get("sections", []) if item.get("id") == "course-glossary"), data["sections"][0])
    for term, short, detail_text, example in terms:
        if term.casefold() not in known:
            section.setdefault("entries", []).append({
                "term": term,
                "kind": "technical term",
                "short": short,
                "detail": detail_text,
                "example": example,
            })
            known.add(term.casefold())
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


for course, lessons in CONTENT.items():
    for stem, translations in lessons.items():
        if not translations:
            continue
        for locale in LOCALES:
            path = ROOT / "courses" / course / locale / "topics" / f"{stem}.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            content = translations[locale]
            old_images = images(data)
            data["spans"] = lesson_spans(course, stem, locale, content) + old_images
            data["estimatedMinutes"] = max(data.get("estimatedMinutes", 10), 12)
            if course == "c":
                first_use = {
                    "types_basics": ["c-int-type", "c-double-type", "c-char-type", "c-printf-format"],
                    "const_restrict": ["c-const-qualifier", "c-restrict-qualifier"],
                    "behavior_categories": ["c-undefined-behavior", "c-implementation-defined", "c-unspecified-behavior"],
                    "compiler_flags": ["c-compiler-flag", "c-optimization-level", "c-debug-symbols"],
                }
                data["firstUseTerms"] = first_use[stem]
                data["spans"].extend([
                    h({"en": "Key terms and commands first introduced in this lesson", "az": "İlk dəfə keçən termin və əmrlər", "tr": "İlk kez geçen terim ve komutlar", "ru": "Впервые встречающиеся термины и команды"}[locale]),
                    t("\n".join(term[0] + " — " + term[1] for term in TERM_DATA["c"][stem][locale]) + "\n"),
                ])
                update_glossary(course, locale, TERM_DATA["c"][stem][locale])
            elif course == "rust":
                data["firstUseTerms"] = ["rust-binding", "rust-mutability", "rust-range"]
                update_glossary(course, locale, TERM_DATA["rust"]["002_rust_basics"][locale])
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print("Rewrote C data types and Rust basics across AZ/TR/EN/RU.")
