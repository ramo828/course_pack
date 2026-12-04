import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("az", "tr", "en", "ru")
GFG = "https://www.geeksforgeeks.org/cpp/c-plus-plus/"
CUDA = "https://www.geeksforgeeks.org/cpp/cuda-tutorial/"
CUDA_GUIDE = "https://docs.nvidia.com/cuda/cuda-programming-guide/index.html"
CPP_REF = "https://en.cppreference.com/w/cpp/language"


def loc(az, tr, en, ru):
    return dict(zip(LANGS, (az, tr, en, ru)))


# New C++ and CUDA terms missing from the global glossary. Existing global entries
# are reused and get their first-use lesson corrected below.
NEW = {
    "cpp-main": (loc("main funksiyası", "main işlevi", "main function", "функция main"),
                 loc("Proqramın icrasının başladığı xüsusi funksiyadır.", "Programın çalışmasının başladığı özel işlevdir.", "The special function where program execution begins.", "Специальная функция, с которой начинается выполнение программы."),
                 "int main() { return 0; }", "first_program"),
    "cpp-int": (loc("int tam ədəd tipi", "int tam sayı türü", "int integer type", "целочисленный тип int"),
                loc("Müsbət və mənfi tam ədədləri saxlayır.", "Pozitif ve negatif tam sayıları tutar.", "Stores signed whole numbers.", "Хранит знаковые целые числа."),
                "int count = 4;", "first_program"),
    "cpp-cout": (loc("std::cout çıxış axını", "std::cout çıktı akışı", "std::cout output stream", "поток вывода std::cout"),
                 loc("Proqram mətnini standart çıxışa yazır.", "Program metnini standart çıktıya yazar.", "Writes program output to the standard output stream.", "Выводит данные программы в стандартный поток вывода."),
                 "std::cout << \"Hi\";", "first_program"),
    "cpp-stream-insertion": (loc("Axına yazma operatoru <<", "Akışa ekleme işleci <<", "stream insertion operator <<", "оператор вставки в поток <<"),
                              loc("Dəyəri çıxış axınına göndərir.", "Bir değeri çıktı akışına gönderir.", "Sends a value to an output stream.", "Передаёт значение в поток вывода."),
                              "std::cout << value;", "first_program"),
    "cpp-double": (loc("double kəsr tipi", "double ondalıklı tür", "double floating-point type", "тип с плавающей точкой double"),
                   loc("Kəsrli ədədləri ikiqat dəqiqliklə saxlayır.", "Ondalıklı değerleri çift duyarlılıkla saklar.", "Stores floating-point values with double precision.", "Хранит числа с плавающей точкой двойной точности."),
                   "double price = 3.5;", "types_basics"),
    "cpp-bool": (loc("bool məntiqi tipi", "bool mantıksal tür", "bool type", "логический тип bool"),
                 loc("Yalnız `true` və ya `false` dəyəri saxlayır.", "Yalnızca `true` veya `false` değerini tutar.", "Stores either `true` or `false`.", "Хранит значение `true` или `false`."),
                 "bool ready = true;", "types_basics"),
    "cpp-string": (loc("std::string", "std::string", "std::string", "std::string"),
                   loc("Sahibliyi özündə olan, ölçüsü dəyişən mətn tipidir.", "Kendi belleğini yöneten, boyutu değişebilen metin türüdür.", "An owning, resizable text type from the C++ standard library.", "Владеющий данными изменяемый текстовый тип стандартной библиотеки C++."),
                   'std::string name = "Ada";', "types_basics"),
    "cpp-cin": (loc("std::cin giriş axını", "std::cin girdi akışı", "std::cin input stream", "поток ввода std::cin"),
                loc("Standart girişdən, adətən klaviaturadan, məlumat oxuyur.", "Standart girdiden, genellikle klavyeden, veri okur.", "Reads from standard input, usually the keyboard.", "Считывает данные из стандартного ввода, обычно с клавиатуры."),
                "std::cin >> count;", "user_input"),
    "cpp-stream-extraction": (loc("Axından oxuma operatoru >>", "Akıştan çıkarma işleci >>", "stream extraction operator >>", "оператор извлечения из потока >>"),
                               loc("Axından növbəti boşluğa qədər dəyər oxuyur.", "Akıştan sonraki boşluğa kadar bir değer okur.", "Reads the next whitespace-delimited value from a stream.", "Считывает из потока следующее значение до пробела."),
                               "std::cin >> value;", "user_input"),
    "cpp-ws": (loc("std::ws boşluq manipulyatoru", "std::ws boşluk düzenleyicisi", "std::ws whitespace manipulator", "манипулятор пробелов std::ws"),
               loc("Axının əvvəlindəki boşluqları udur; qarışıq `>>` və `getline` girişində faydalıdır.", "Akışın başındaki boşlukları tüketir; `>>` ve `getline` birlikte kullanıldığında yararlıdır.", "Consumes leading whitespace, which helps when mixing `>>` and `getline`.", "Удаляет начальные пробелы потока; полезен при совместном использовании `>>` и `getline`."),
               "std::getline(std::cin >> std::ws, name);", "user_input"),
    "cpp-if": (loc("if və else şərtləri", "if ve else koşulları", "if and else statements", "условия if и else"),
               loc("Şərtin nəticəsinə görə hansı kod blokunun işləyəcəyini seçir.", "Koşulun sonucuna göre hangi kod bloğunun çalışacağını seçer.", "Choose which block runs based on a condition.", "Выбирают выполняемый блок кода в зависимости от условия."),
               "if (score >= 50) { passed = true; }", "control_flow"),
    "cpp-loop": (loc("for/while dövrü", "for/while döngüsü", "for/while loop", "цикл for/while"),
                 loc("Eyni əməliyyatı şərt və ya sayğac əsasında təkrarlayır.", "Bir işlemi koşula veya sayaca göre yineler.", "Repeats work based on a condition or counter.", "Повторяет действия по условию или счётчику."),
                 "for (int i = 0; i < count; ++i) { sum += i; }", "control_flow"),
    "cpp-inline": (loc("inline funksiya", "inline işlev", "inline function", "функция inline"),
                   loc("Kiçik funksiya tərifinin header-da bir neçə translation unit-də görünməsinə imkan verir; kompilyatora çağırışı inline etməyi məcbur etmir.", "Küçük işlev tanımının header’da birden fazla çeviri biriminde bulunmasına izin verir; derleyiciyi çağrıyı inline yapmaya zorlamaz.", "Allows a small function definition to appear in a header included by multiple translation units; it does not force the compiler to inline a call.", "Позволяет определению функции находиться в заголовке, включённом в несколько единиц трансляции; не заставляет компилятор подставлять тело при вызове."),
                   "inline int twice(int n) { return 2 * n; }", "functions_basics"),
    "cpp-default-argument": (loc("standart arqument", "varsayılan bağımsız değişken", "default argument", "аргумент по умолчанию"),
                              loc("Çağıran arqument verməyəndə parametr üçün əvvəlcədən təyin edilmiş dəyərdən istifadə edir.", "Çağıran değer vermediğinde parametre için önceden belirlenmiş değeri kullanır.", "Supplies a parameter value when the caller omits that argument.", "Подставляет значение параметра, если вызывающий код его не передал."),
                              "int area(int side, int scale = 1);", "functions_basics"),
    "cpp-lambda-capture-list": (loc("lambda capture siyahısı", "lambda yakalama listesi", "lambda capture list", "список захвата lambda"),
                                 loc("Lambda-nın xarici dəyişənlərdən hansını və dəyər/reference ilə alacağını göstərir.", "Lambda’nın dış değişkenlerden hangilerini ve değer/başvuru ile alacağını belirtir.", "Specifies which surrounding variables a lambda uses and whether it captures them by value or reference.", "Указывает, какие внешние переменные использует lambda и захватывает ли их по значению или по ссылке."),
                                 "[factor](int n) { return factor * n; }", "lambdas"),
    "cpp-std-array": (loc("std::array", "std::array", "std::array", "std::array"),
                      loc("Ölçüsü compile time-da sabit olan ardıcıl konteynerdir.", "Boyutu derleme zamanında sabit olan sıralı bir kapsayıcıdır.", "A contiguous container whose size is fixed at compile time.", "Последовательный контейнер с размером, фиксированным на этапе компиляции."),
                      "std::array<int, 3> values{1, 2, 3};", "arrays_structures"),
    "cpp-struct": (loc("struct", "struct", "struct", "struct"),
                   loc("Əlaqəli sahələri bir istifadəçi tipi altında birləşdirir; üzvləri standart olaraq public olur.", "İlişkili alanları kullanıcı tanımlı bir türde birleştirir; üyeleri varsayılan olarak public olur.", "Groups related fields into a user-defined type; its members are public by default.", "Объединяет связанные поля в пользовательский тип; его члены по умолчанию открыты."),
                   "struct Point { int x; int y; };", "arrays_structures"),
    "cpp-constructor": (loc("konstruktor", "yapıcı", "constructor", "конструктор"),
                        loc("Yeni obyekt yaradılarkən onun başlanğıc vəziyyətini qurur.", "Yeni nesne oluşturulurken başlangıç durumunu kurar.", "Establishes an object's initial state when it is created.", "Задаёт начальное состояние объекта при его создании."),
                        "Counter(int value) : value_(value) {}", "classes"),
    "cpp-access-specifier": (loc("giriş səviyyəsi", "erişim belirteci", "access specifier", "спецификатор доступа"),
                             loc("Sinif üzvünün haradan istifadə edilə biləcəyini müəyyən edir (`public`, `private`, `protected`).", "Sınıf üyesine nereden erişilebileceğini belirler (`public`, `private`, `protected`).", "Controls where a class member can be accessed (`public`, `private`, `protected`).", "Определяет доступность члена класса (`public`, `private`, `protected`)."),
                             "class Box { public: int size; };", "classes"),
    "cpp-override": (loc("override", "override", "override", "override"),
                     loc("Törəmə sinifdə virtual baza funksiyasını əvəz etdiyini bildirir; imza səhvdirsə kompilyator xəbərdarlıq edir.", "Türetilmiş sınıfta sanal temel işlevin geçersiz kılındığını bildirir; imza yanlışsa derleyici hata verir.", "Marks a derived-class function as overriding a virtual base function; the compiler diagnoses a signature mismatch.", "Помечает переопределение виртуальной функции базового класса; компилятор выявит несовпадение сигнатуры."),
                     "int area() const override;", "inheritance"),
    "cpp-final": (loc("final", "final", "final", "final"),
                  loc("Sinifdən törəməni və ya virtual funksiyanı daha sonra əvəz etməyi qadağan edir.", "Sınıftan türetmeyi veya sanal işlevi yeniden geçersiz kılmayı engeller.", "Prevents further derivation from a class or further overriding of a virtual function.", "Запрещает дальнейшее наследование класса или переопределение виртуальной функции."),
                  "class Leaf final : public Node {};", "inheritance"),
    "cpp-raii": (loc("RAII", "RAII", "RAII", "RAII"),
                 loc("Resursun əldə edilməsini və buraxılmasını sahib obyektin ömrünə bağlayan yanaşmadır.", "Kaynağın edinilmesini ve bırakılmasını sahibi olan nesnenin yaşam süresine bağlayan yaklaşımdır.", "A technique that ties resource acquisition and release to the lifetime of an owning object.", "Подход, связывающий получение и освобождение ресурса со временем жизни объекта-владельца."),
                 "std::vector<int> values{1, 2, 3};", "raii_basics"),
    "cpp-make-unique": (loc("std::make_unique", "std::make_unique", "std::make_unique", "std::make_unique"),
                        loc("Dinamik obyekt yaradır və onu unikal sahiblik edən `std::unique_ptr` ilə qaytarır.", "Dinamik nesne oluşturur ve onu tekil sahiplik sağlayan `std::unique_ptr` ile döndürür.", "Creates a dynamic object and returns it in a uniquely owning `std::unique_ptr`.", "Создаёт динамический объект и возвращает его в `std::unique_ptr` с единоличным владением."),
                        "auto p = std::make_unique<int>(7);", "raii_basics"),
    "cpp-shared-pointer": (loc("std::shared_ptr", "std::shared_ptr", "std::shared_ptr", "std::shared_ptr"),
                          loc("Bir neçə sahib arasında eyni dinamik obyektin ortaq sahibliyini sayğacla idarə edir; dövrəvi sahiblik sızma yarada bilər.", "Aynı dinamik nesnenin birden çok sahip arasındaki ortak sahipliğini sayaçla yönetir; döngüsel sahiplik sızıntı oluşturabilir.", "Uses a reference count to share ownership of one dynamic object; ownership cycles can leak.", "Счётчик ссылок управляет совместным владением динамическим объектом; циклы владения могут вызвать утечку."),
                          "auto shared = std::make_shared<int>(7);", "raii_basics"),
    "cpp-make-shared": (loc("std::make_shared", "std::make_shared", "std::make_shared", "std::make_shared"),
                        loc("Obyekt və idarəetmə blokunu səmərəli yaradıb `std::shared_ptr` qaytarır.", "Nesneyi ve denetim bloğunu verimli biçimde oluşturup `std::shared_ptr` döndürür.", "Efficiently creates an object and its control block, returning a `std::shared_ptr`.", "Эффективно создаёт объект и блок управления, возвращая `std::shared_ptr`."),
                        "auto p = std::make_shared<int>(7);", "raii_basics"),
    "cpp-lvalue": (loc("lvalue", "lvalue", "lvalue", "lvalue"),
                   loc("Obyektin kimliyini göstərən və ünvanı götürülə bilən ifadə kateqoriyasıdır.", "Nesnenin kimliğini belirten ve adresi alınabilen ifade kategorisidir.", "An expression category that identifies an object and can designate a persistent location.", "Категория выражения, обозначающая объект с устойчивым местом хранения."),
                   "int value = 5; // value is an lvalue", "value_categories"),
    "cpp-rvalue": (loc("rvalue", "rvalue", "rvalue", "rvalue"),
                   loc("Adətən müvəqqəti nəticəni və ya köçürülə bilən dəyəri göstərən ifadə kateqoriyasıdır.", "Genellikle geçici sonucu veya taşınabilir değeri belirten ifade kategorisidir.", "An expression category commonly representing a temporary result or a value that can be moved from.", "Категория выражения, обычно обозначающая временный результат или значение, из которого можно выполнить перемещение."),
                   "makeValue() // temporary result", "value_categories"),
    "cpp-xvalue": (loc("xvalue", "xvalue", "xvalue", "xvalue"),
                   loc("Mövcud obyektin resurslarının köçürülməsinə imkan verən, lakin obyektin kimliyini saxlayan ifadədir.", "Nesne kimliğini korurken kaynaklarının taşınmasına izin veren ifadedir.", "An expression identifying an existing object whose resources may be reused.", "Выражение, обозначающее существующий объект, ресурсы которого можно переиспользовать."),
                   "std::move(value)", "value_categories"),
    "cpp-rule-of-five": (loc("Rule of Five", "Rule of Five", "Rule of Five", "Правило пяти"),
                         loc("Resurs idarə edən sinif üçün destructor, copy/move constructor və copy/move assignment operatorlarının birlikdə nəzərdən keçirilməsi qaydasıdır.", "Kaynak yöneten sınıfta yıkıcı, kopyalama/taşıma yapıcıları ve atama işleçlerinin birlikte ele alınması kuralıdır.", "A guideline to consider the destructor, copy/move constructors, and copy/move assignment operators together for a resource-owning class.", "Правило совместного рассмотрения деструктора, конструкторов копирования/перемещения и операторов присваивания для класса, владеющего ресурсом."),
                         "FileOwner(FileOwner&& other) noexcept;", "rule_of_five"),
    "cpp-class-template": (loc("sinif şablonu", "sınıf şablonu", "class template", "шаблон класса"),
                           loc("Tip parametrlərinə görə eyni sinifin müxtəlif tipli nümunələrini yaradır.", "Tür parametrelerine göre aynı sınıfın farklı türlerde örneklerini oluşturur.", "Defines a family of classes instantiated with different type arguments.", "Описывает семейство классов, создаваемых с разными аргументами типа."),
                           "template<class T> class Box { T value; };", "templates"),
    "cpp-range-for": (loc("range-based for", "range-based for döngüsü", "range-based for loop", "цикл range-based for"),
                      loc("Ardıcıllığın hər elementi üzərində iterator yazmadan dövr edir.", "Bir dizinin her elemanında açık iterator yazmadan dolaşır.", "Iterates over each element in a range without writing an iterator loop.", "Перебирает элементы диапазона без явного цикла с итератором."),
                      "for (const auto& value : values) {}", "containers"),
    "cpp-sort": (loc("std::sort", "std::sort", "std::sort", "std::sort"),
                 loc("Iteratorlarla verilən diapazonu artan qaydada sıralayır; başqa qayda comparator ilə seçilə bilər.", "Iteratorlarla verilen aralığı artan sırada sıralar; farklı sıralama karşılaştırıcıyla seçilebilir.", "Sorts an iterator range in ascending order by default; a comparator can define another order.", "Сортирует диапазон итераторов по возрастанию; другой порядок задаётся компаратором."),
                 "std::sort(values.begin(), values.end());", "containers"),
    "cpp-count-if": (loc("std::count_if", "std::count_if", "std::count_if", "std::count_if"),
                     loc("Verilmiş şərti ödəyən elementlərin sayını qaytarır.", "Verilen koşulu sağlayan elemanların sayısını döndürür.", "Counts the elements in a range that satisfy a predicate.", "Подсчитывает элементы диапазона, удовлетворяющие предикату."),
                     "std::count_if(values.begin(), values.end(), isPositive);", "algorithms"),
    "cpp-ios-app": (loc("std::ios::app", "std::ios::app", "std::ios::app", "std::ios::app"),
                    loc("Faylı sona əlavə etmə rejimində açır; əvvəlki məzmunu silmir.", "Dosyayı sona ekleme kipinde açar; mevcut içeriği silmez.", "Opens a file in append mode without truncating existing contents.", "Открывает файл для добавления в конец, не удаляя прежнее содержимое."),
                    "std::ofstream log(\"run.log\", std::ios::app);", "file_handling"),
    "cpp-data-race": (loc("data race (məlumat yarışı)", "veri yarışı (data race)", "data race", "гонка данных"),
                      loc("Sinxronizasiya olmadan bir neçə thread eyni yaddaş sahəsinə yazdıqda proqram davranışını pozan yarışdır.", "Birden çok thread eşzamanlama olmadan aynı bellek alanına yazdığında oluşur ve tanımsız davranışa yol açabilir.", "Conflicting unsynchronized accesses to the same memory location, with at least one write; in C++ this causes undefined behavior.", "Конфликтующие несинхронизированные обращения к одной области памяти, хотя бы одно из которых — запись; в C++ это вызывает неопределённое поведение."),
                      "two threads write sharedValue", "multithreading"),
    "cpp-constexpr": (loc("constexpr", "constexpr", "constexpr", "constexpr"),
                      loc("İfadə və funksiyanın compile-time sabit ifadədə istifadə oluna bilməsinə imkan verir; icranın mütləq compile-time olmasına zəmanət vermir.", "İfade ve işlevin derleme zamanı sabit ifadede kullanılabilmesini sağlar; değerlendirmenin mutlaka derleme zamanında yapılacağını garanti etmez.", "Allows a variable or function to participate in constant expressions; it does not guarantee every evaluation happens at compile time.", "Позволяет использовать переменную или функцию в константных выражениях, но не гарантирует вычисление каждого вызова на этапе компиляции."),
                      "constexpr int square(int n) { return n * n; }", "constexpr_noexcept"),
    "cpp-decltype": (loc("decltype", "decltype", "decltype", "decltype"),
                     loc("İfadənin elan edilmiş tipini çıxarır; adi `auto`-dan fərqli olaraq bəzi hallarda reference və const xüsusiyyətini saxlayır.", "Bir ifadenin bildirilen türünü çıkarır; normal `auto`dan farklı olarak bazı durumlarda başvuru ve const niteliğini korur.", "Obtains the declared type of an expression and, unlike ordinary `auto`, can preserve reference and const properties.", "Получает объявленный тип выражения и, в отличие от обычного `auto`, может сохранять ссылочность и const-квалификатор."),
                     "decltype(value) copy = value;", "constexpr_noexcept"),
    "cpp-vector-at": (loc("std::vector::at", "std::vector::at", "std::vector::at", "std::vector::at"),
                      loc("İndeksi yoxlayaraq elementə çatır və indeks diapazondan kənardadırsa `std::out_of_range` atır.", "İndeksi denetleyerek elemana erişir; indeks aralık dışındaysa `std::out_of_range` fırlatır.", "Accesses an element with bounds checking and throws `std::out_of_range` for an invalid index.", "Обращается к элементу с проверкой границ и выбрасывает `std::out_of_range` при неверном индексе."),
                      "values.at(index)", "testing_memory_safety"),
    "cpp-object-file": (loc("obyekt faylı", "nesne dosyası", "object file", "объектный файл"),
                        loc("Kompilyasiyanın maşın kodu və relocatable məlumat saxlayan aralıq nəticəsidir.", "Derlemenin makine kodu ve yeniden konumlandırılabilir bilgileri içeren ara çıktısıdır.", "An intermediate compilation output containing machine code and relocatable information.", "Промежуточный результат компиляции с машинным кодом и данными для компоновки."),
                        "g++ -c answer.cpp -o answer.o", "linking"),
    "cpp-linker": (loc("linker (bağlayıcı)", "bağlayıcı (linker)", "linker", "компоновщик (linker)"),
                   loc("Obyekt fayllarını və kitabxanaları birləşdirərək icra olunan fayl yaradır və simvolları həll edir.", "Nesne dosyaları ve kitaplıkları birleştirip çalıştırılabilir dosya üretir ve simgeleri çözer.", "Combines object files and libraries into an executable and resolves symbol references.", "Объединяет объектные файлы и библиотеки в исполняемый файл и разрешает ссылки на символы."),
                   "g++ main.o answer.o -o app", "linking"),
    "cpp-make": (loc("Make", "Make", "Make", "Make"),
                 loc("Makefile qaydalarına əsasən yalnız köhnəlmiş hədəfləri qurur.", "Makefile kurallarına göre yalnızca güncel olmayan hedefleri oluşturur.", "Builds out-of-date targets using rules in a Makefile.", "Собирает устаревшие цели по правилам Makefile."),
                 "make app", "make"),
    "cpp-make-target": (loc("Make hədəfi", "Make hedefi", "Make target", "цель Make"),
                        loc("Make qaydasının yaratdığı və ya yoxladığı nəticədir.", "Make kuralının ürettiği veya denetlediği çıktıdır.", "The result that a Make rule builds or checks.", "Результат, который создаёт или проверяет правило Make."),
                        "app: main.o answer.o", "make"),
    "cpp-cmake": (loc("CMake", "CMake", "CMake", "CMake"),
                  loc("Platformalararası build sistemidir; layihə hədəflərini `CMakeLists.txt`-də təsvir edir.", "Platformlar arası derleme sistemidir; proje hedeflerini `CMakeLists.txt` içinde tanımlar.", "A cross-platform build system that describes project targets in `CMakeLists.txt`.", "Кроссплатформенная система сборки, описывающая цели проекта в `CMakeLists.txt`."),
                  "cmake -S . -B build", "cmake"),
    "cpp-compiler-flag": (loc("kompilyator bayrağı", "derleyici bayrağı", "compiler flag", "флаг компилятора"),
                          loc("Kompilyatora standart, xəbərdarlıqlar, debug və optimallaşdırma kimi seçimlər verir.", "Derleyiciye standart, uyarılar, hata ayıklama ve iyileştirme gibi seçenekler verir.", "Selects compiler options such as language standard, warnings, debugging, or optimization.", "Задаёт компилятору параметры стандарта, предупреждений, отладки или оптимизации."),
                          "g++ -std=c++20 -Wall -Wextra main.cpp", "compiler_flags"),
    "cpp-toolchain": (loc("toolchain (alətlər zənciri)", "araç zinciri (toolchain)", "toolchain", "цепочка инструментов (toolchain)"),
                      loc("Proqramı qurmaq üçün kompilyator, bağlayıcı, build aləti və başlıq/kitabxanalardan ibarət dəstdir.", "Programı derlemek için derleyici, bağlayıcı, derleme aracı ve başlık/kitaplıklardan oluşan settir.", "The compiler, linker, build tools, headers, and libraries used to build a program.", "Набор компилятора, компоновщика, средств сборки, заголовков и библиотек для создания программы."),
                      "clang++ --version", "toolchain_setup"),
    "cuda-platform": (loc("CUDA platforması", "CUDA platformu", "CUDA platform", "платформа CUDA"),
                      loc("NVIDIA GPU-larında paralel hesabı proqramlaşdırmaq və idarə etmək üçün model və alətlər dəstidir.", "NVIDIA GPU’larında paralel hesaplamayı programlamak ve yönetmek için model ve araçlar bütünüdür.", "NVIDIA's model and toolchain for programming and managing parallel work on its GPUs.", "Модель и набор инструментов NVIDIA для программирования параллельных вычислений на GPU."),
                      "CUDA Toolkit", "cuda_intro"),
    "cuda-host": (loc("CUDA host", "CUDA host", "CUDA host", "host CUDA"),
                  loc("CPU və CPU tərəfindəki proqram/yaddaş hissəsidir.", "CPU ve CPU tarafındaki program/bellek bölümüdür.", "The CPU side of a CUDA application, including its code and memory.", "Сторона приложения CUDA на CPU, включая код и память."),
                  "hostValues[]", "cuda_intro"),
    "cuda-device": (loc("CUDA device", "CUDA device", "CUDA device", "device CUDA"),
                    loc("CUDA işini icra edən NVIDIA GPU və onun yaddaşıdır.", "CUDA işini yürüten NVIDIA GPU ve belleğidir.", "The NVIDIA GPU that executes CUDA work and its memory.", "GPU NVIDIA, выполняющий работу CUDA, и его память."),
                    "deviceValues", "cuda_intro"),
    "cuda-kernel": (loc("CUDA kernel-i", "CUDA kernel’i", "CUDA kernel", "ядро CUDA"),
                    loc("GPU-da çoxlu CUDA thread-ləri ilə icra edilən funksiyadır.", "GPU’da çok sayıda CUDA thread’iyle yürütülen işlevdir.", "A function executed by many CUDA threads on a GPU.", "Функция, выполняемая множеством потоков CUDA на GPU."),
                    "__global__ void addOne(...)", "cuda_intro"),
    "cuda-global": (loc("__global__", "__global__", "__global__", "__global__"),
                    loc("Host-dan başladılan və GPU-da işləyən CUDA kernel funksiyasını elan edir.", "Host’tan başlatılan ve GPU’da çalışan CUDA kernel işlevini bildirir.", "Declares a CUDA kernel that is launched from the host and runs on the GPU.", "Объявляет ядро CUDA, запускаемое с host и выполняемое на GPU."),
                    "__global__ void addOne(int* p, int n)", "cuda_basics"),
    "cuda-launch": (loc("kernel launch sintaksisi", "kernel başlatma sözdizimi", "kernel launch syntax", "синтаксис запуска kernel"),
                    loc("`<<<grid, block>>>` GPU-da neçə blok və hər blokda neçə thread işləyəcəyini təyin edir.", "`<<<grid, block>>>` GPU’da kaç blok ve her blokta kaç thread çalışacağını belirler.", "`<<<grid, block>>>` sets the number of GPU blocks and threads per block.", "`<<<grid, block>>>` задаёт число блоков GPU и потоков в каждом блоке."),
                    "kernel<<<grid, block>>>(args);", "cuda_basics"),
    "cuda-threadidx": (loc("threadIdx", "threadIdx", "threadIdx", "threadIdx"),
                       loc("Cari thread-in öz blokundakı indeksini verir.", "Geçerli thread’in kendi bloğundaki indeksini verir.", "Gives a thread's index within its block.", "Задаёт индекс потока внутри блока."),
                       "threadIdx.x", "cuda_basics"),
    "cuda-blockidx": (loc("blockIdx", "blockIdx", "blockIdx", "blockIdx"),
                      loc("Cari blokun grid daxilindəki indeksini verir.", "Geçerli bloğun grid içindeki indeksini verir.", "Gives a block's index within the grid.", "Задаёт индекс блока в сетке."),
                      "blockIdx.x", "cuda_basics"),
    "cuda-blockdim": (loc("blockDim", "blockDim", "blockDim", "blockDim"),
                      loc("Blokun x/y/z oxlarında thread ölçüsünü bildirir.", "Bloğun x/y/z eksenlerindeki thread boyutunu bildirir.", "Reports the block's thread dimensions along x/y/z.", "Задаёт размеры блока потоков по осям x/y/z."),
                      "blockDim.x", "cuda_basics"),
    "cuda-griddim": (loc("gridDim", "gridDim", "gridDim", "gridDim"),
                     loc("Grid-in hər ölçüdəki blok sayını bildirir.", "Grid’in her boyuttaki blok sayısını bildirir.", "Reports the number of blocks in each grid dimension.", "Задаёт число блоков сетки по каждому измерению."),
                     "gridDim.x", "cuda_threads_memory"),
    "cuda-malloc": (loc("cudaMalloc", "cudaMalloc", "cudaMalloc", "cudaMalloc"),
                    loc("GPU device yaddaşında baytlarla ölçülən yer ayırır.", "GPU device belleğinde bayt cinsinden yer ayırır.", "Allocates a requested number of bytes in GPU device memory.", "Выделяет заданное число байтов в памяти GPU device."),
                    "cudaMalloc(reinterpret_cast<void**>(&ptr), bytes)", "cuda_basics"),
    "cuda-memcpy": (loc("cudaMemcpy", "cudaMemcpy", "cudaMemcpy", "cudaMemcpy"),
                    loc("Verilən baytları host və device yaddaşı arasında göstərilən istiqamətdə köçürür.", "Baytları belirtilen yönde host ve device belleği arasında kopyalar.", "Copies a byte range between host and device memory in the specified direction.", "Копирует диапазон байтов между host и device в указанном направлении."),
                    "cudaMemcpy(dst, src, bytes, cudaMemcpyHostToDevice)", "cuda_basics"),
    "cuda-memcpy-h2d": (loc("cudaMemcpyHostToDevice", "cudaMemcpyHostToDevice", "cudaMemcpyHostToDevice", "cudaMemcpyHostToDevice"),
                        loc("`cudaMemcpy` üçün host yaddaşından GPU device yaddaşına köçürmə istiqamətidir.", "`cudaMemcpy` için host belleğinden GPU device belleğine kopyalama yönüdür.", "The `cudaMemcpy` direction for copying from host memory to GPU device memory.", "Направление `cudaMemcpy` для копирования из host-памяти в память GPU device."),
                        "cudaMemcpyHostToDevice", "cuda_basics"),
    "cuda-memcpy-d2h": (loc("cudaMemcpyDeviceToHost", "cudaMemcpyDeviceToHost", "cudaMemcpyDeviceToHost", "cudaMemcpyDeviceToHost"),
                        loc("`cudaMemcpy` üçün GPU device yaddaşından host yaddaşına köçürmə istiqamətidir.", "`cudaMemcpy` için GPU device belleğinden host belleğine kopyalama yönüdür.", "The `cudaMemcpy` direction for copying from GPU device memory to host memory.", "Направление `cudaMemcpy` для копирования из памяти GPU device в host-память."),
                        "cudaMemcpyDeviceToHost", "cuda_basics"),
    "cuda-free": (loc("cudaFree", "cudaFree", "cudaFree", "cudaFree"),
                  loc("Əvvəl `cudaMalloc` ilə ayrılmış device yaddaşını azad edir.", "Daha önce `cudaMalloc` ile ayrılan device belleğini serbest bırakır.", "Releases device memory previously allocated by `cudaMalloc`.", "Освобождает память device, ранее выделенную через `cudaMalloc`."),
                  "cudaFree(devicePtr)", "cuda_basics"),
    "cuda-device-sync": (loc("cudaDeviceSynchronize", "cudaDeviceSynchronize", "cudaDeviceSynchronize", "cudaDeviceSynchronize"),
                         loc("Host-u bloklayaraq əvvəl növbəyə qoyulmuş device işlərinin tamamlanmasını gözləyir və icra xətasını qaytara bilər.", "Host’u bloke eder; önceden sıraya alınmış device işlerinin bitmesini bekler ve yürütme hatası döndürebilir.", "Blocks the host until previously queued device work completes and can report execution errors.", "Блокирует host до завершения поставленной в очередь работы device и может сообщить об ошибке выполнения."),
                         "cudaDeviceSynchronize()", "cuda_basics"),
    "cuda-get-last-error": (loc("cudaGetLastError", "cudaGetLastError", "cudaGetLastError", "cudaGetLastError"),
                            loc("Ən son CUDA launch xətasını alır və thread-local xəta statusunu sıfırlayır.", "En son CUDA başlatma hatasını döndürür ve thread’e özgü hata durumunu sıfırlar.", "Returns the most recent CUDA launch error and resets the calling host thread's error state.", "Возвращает последнюю ошибку запуска CUDA и сбрасывает состояние ошибки вызывающего host-потока."),
                            "cudaGetLastError() == cudaSuccess", "cuda_basics"),
    "cuda-success": (loc("cudaSuccess", "cudaSuccess", "cudaSuccess", "cudaSuccess"),
                    loc("CUDA əməliyyatının uğurla tamamlandığını bildirən status dəyəridir.", "CUDA işleminin başarılı olduğunu belirten durum değeridir.", "The status value indicating that a CUDA operation succeeded.", "Значение статуса, означающее успешное выполнение операции CUDA."),
                    "status == cudaSuccess", "cuda_basics"),
    "cpp-reinterpret-cast": (loc("reinterpret_cast", "reinterpret_cast", "reinterpret_cast", "reinterpret_cast"),
                             loc("Açıq şəkildə əlaqəsiz pointer tipini çevirməyə imkan verir; yalnız API-nin tələb etdiyi uyğun pointer çevirməsində ehtiyatla işlədilir.", "İlişkisiz pointer türünü açıkça dönüştürür; yalnız API’nin gerektirdiği uyumlu dönüşümde dikkatle kullanılmalıdır.", "Performs an explicit low-level pointer conversion; use it carefully when an API requires a compatible pointer type.", "Выполняет явное низкоуровневое преобразование указателя; используйте осторожно, когда API требует совместимый тип указателя."),
                             "reinterpret_cast<void**>(&devicePtr)", "cuda_basics"),
    "cuda-shared-qualifier": (loc("__shared__", "__shared__", "__shared__", "__shared__"),
                              loc("Eyni blokdakı thread-lərin paylaşdığı sürətli, ömrü blokla məhdud yaddaşı elan edir.", "Aynı bloktaki thread’lerin paylaştığı, ömrü blokla sınırlı hızlı belleği bildirir.", "Declares fast memory shared by threads in one block and limited to that block's lifetime.", "Объявляет быструю память, общую для потоков блока и существующую в пределах его выполнения."),
                              "__shared__ int tile[256];", "cuda_threads_memory"),
    "cuda-syncthreads": (loc("__syncthreads()", "__syncthreads()", "__syncthreads()", "__syncthreads()"),
                         loc("Cari blokun bütün thread-lərini baryerdə gözlədir; grid üzrə baryer deyil.", "Geçerli bloktaki tüm thread’leri bariyerde bekletir; grid genelinde bir bariyer değildir.", "Waits for all threads in the current block; it is not a grid-wide barrier.", "Ожидает все потоки текущего блока; это не барьер для всей сетки."),
                         "__syncthreads();", "cuda_threads_memory"),
    "cuda-host-qualifier": (loc("__host__", "__host__", "__host__", "__host__"),
                            loc("Funksiyanın CPU tərəfdən çağırıla bilən versiyasını işarələyir.", "İşlevin CPU tarafından çağrılabilen sürümünü işaretler.", "Marks a function version callable from host code.", "Помечает вариант функции, вызываемый из кода host."),
                            "__host__ __device__ int index2D(...)", "cuda_threads_memory"),
    "cuda-device-qualifier": (loc("__device__", "__device__", "__device__", "__device__"),
                              loc("Funksiyanın GPU device kodundan çağırıla bilən versiyasını işarələyir.", "İşlevin GPU device kodundan çağrılabilen sürümünü işaretler.", "Marks a function version callable from GPU device code.", "Помечает вариант функции, вызываемый из кода GPU device."),
                              "__device__ int helper(...)", "cuda_threads_memory"),
    "cuda-warp": (loc("warp", "warp", "warp", "warp"),
                  loc("GPU-da adətən eyni təlimatı birlikdə icra edib planlanan 32 thread qrupudur.", "GPU’da genellikle birlikte planlanan ve aynı yönergeyi yürüten 32 thread grubudur.", "A group of usually 32 GPU threads scheduled together to execute instructions.", "Группа обычно из 32 потоков GPU, планируемых вместе для выполнения инструкций."),
                  "32 threads per warp (NVIDIA)", "cuda_performance"),
    "cuda-coalescing": (loc("coalesced yaddaş müraciəti", "birleştirilmiş bellek erişimi", "coalesced memory access", "объединённый доступ к памяти"),
                        loc("Eyni warp-dakı thread-lərin yaxın ünvanlara müraciətlərinin az sayda yaddaş tranzaksiyasında birləşməsidir.", "Aynı warp’taki thread’lerin yakın adreslere erişiminin daha az bellek işleminde birleştirilmesidir.", "Combines nearby memory accesses from threads in a warp into fewer memory transactions.", "Объединение обращений соседних потоков warp к близким адресам в меньшее число транзакций памяти."),
                        "lane 0→data[0], lane 1→data[1]", "cuda_performance"),
    "cuda-occupancy": (loc("occupancy", "occupancy", "occupancy", "occupancy"),
                       loc("Multiprocessor-da aktiv warp-ların mümkün maksimum warp-lara nisbətidir; daha yüksək dəyər həmişə daha sürətli nəticə vermir.", "Multiprocessor’daki etkin warp’ların olası en yüksek warp sayısına oranıdır; yüksek değer her zaman daha hızlı sonuç vermez.", "The ratio of active warps to the maximum supported on a multiprocessor; higher is not automatically faster.", "Отношение активных warp к максимально поддерживаемому числу на multiprocessor; большее значение не всегда означает ускорение."),
                       "registers + shared memory limit active blocks", "cuda_performance"),
    "cuda-event": (loc("CUDA event", "CUDA event", "CUDA event", "событие CUDA"),
                   loc("GPU zaman xəttində nöqtə qeyd edib kernel vaxtını ölçməyə imkan verən CUDA obyektidir.", "GPU zaman çizelgesinde nokta işaretleyerek kernel süresini ölçen CUDA nesnesidir.", "A CUDA object that marks points on the GPU timeline for measuring device work.", "Объект CUDA, отмечающий точки временной шкалы GPU для измерения работы устройства."),
                   "cudaEventRecord(start);", "cuda_performance"),
    "cuda-atomic-add": (loc("atomicAdd", "atomicAdd", "atomicAdd", "atomicAdd"),
                        loc("Dəyəri bölünməz atomik addımla artırır və uyğun ortaq yazı yarışının qarşısını alır.", "Değeri bölünmez bir işlemle artırarak uygun ortak yazma yarışını önler.", "Atomically increments a value, preventing a lost-update race for that operation.", "Атомарно увеличивает значение, предотвращая потерю обновления в этой операции."),
                        "atomicAdd(&bins[bin], 1U);", "cuda_sync_libraries"),
    "cuda-stream": (loc("CUDA stream", "CUDA stream", "CUDA stream", "поток CUDA"),
                    loc("Əməliyyatların ardıcıllığını qoruyan CUDA növbəsidir; eyni stream-də köçürmə və kernel sırası saxlanır.", "İşlem sırasını koruyan CUDA kuyruğudur; aynı stream’de kopyalama ve kernel sırası korunur.", "An ordered CUDA work queue; copies and kernels in one stream retain their order.", "Упорядоченная очередь CUDA; копии и ядра в одном stream сохраняют порядок."),
                    "cudaStream_t stream{};", "cuda_sync_libraries"),
    "cuda-memcpy-async": (loc("cudaMemcpyAsync", "cudaMemcpyAsync", "cudaMemcpyAsync", "cudaMemcpyAsync"),
                          loc("Axınla əlaqəli yaddaş köçürməsini host-u dərhal gözlətmədən növbəyə qoyur; üst-üstə düşmə buffer və hardware şərtlərindən asılıdır.", "Akışla ilişkili bellek kopyasını host’u hemen bekletmeden sıraya alır; örtüşme tampon ve donanım koşullarına bağlıdır.", "Queues a stream-associated memory copy without immediately blocking the host; overlap depends on buffers and hardware.", "Ставит связанную с stream копию памяти в очередь без немедленной блокировки host; перекрытие зависит от буферов и оборудования."),
                          "cudaMemcpyAsync(dst, src, bytes, kind, stream)", "cuda_sync_libraries"),
    "cuda-stream-sync": (loc("cudaStreamSynchronize", "cudaStreamSynchronize", "cudaStreamSynchronize", "cudaStreamSynchronize"),
                         loc("Host-u göstərilən stream-dəki əvvəlki işlər tamamlanana qədər gözlədir.", "Host’u belirtilen stream’deki önceki işler tamamlanana kadar bekletir.", "Blocks the host until earlier work in the specified stream completes.", "Блокирует host до завершения предыдущей работы указанного stream."),
                         "cudaStreamSynchronize(stream)", "cuda_sync_libraries"),
    "cuda-library": (loc("CUDA optimallaşdırılmış kitabxanası", "CUDA iyileştirilmiş kitaplığı", "CUDA-optimized library", "оптимизированная библиотека CUDA"),
                     loc("cuBLAS, cuFFT və Thrust kimi yoxlanmış, hardware üçün optimallaşdırılmış hazır əməliyyatlar təqdim edir.", "cuBLAS, cuFFT ve Thrust gibi doğrulanmış, donanıma göre iyileştirilmiş hazır işlemler sağlar.", "Provides tested, hardware-tuned operations such as cuBLAS, cuFFT, and Thrust.", "Предоставляет проверенные, оптимизированные под оборудование операции, например cuBLAS, cuFFT и Thrust."),
                     "cublasSgemm(...)", "cuda_sync_libraries"),
}

# Terms already present in glossary.json are assigned to their first use. These
# lists are applied in index order; an ID must never occur in two lessons.
FIRST = {
    "history": ["cpp-language"],
    "first_program": ["include-directive", "cpp-main", "cpp-int", "cpp-cout", "cpp-stream-insertion"],
    "types_basics": ["cpp-double", "cpp-bool", "cpp-string", "cpp-auto-keyword", "const-qualifier"],
    "user_input": ["cpp-cin", "cpp-stream-extraction", "cpp-getline", "cpp-ws"],
    "control_flow": ["cpp-if", "cpp-loop"],
    "functions_basics": ["cpp-function-overload", "cpp-inline", "cpp-default-argument", "reference-cpp"],
    "lambdas": ["cpp-lambda-expression", "cpp-lambda-capture-list"],
    "arrays_structures": ["cpp-std-array", "cpp-struct"],
    "strings": ["cpp-string-view"],
    "references_pointers": ["pointer", "pointer-dereference", "address-of-operator", "null-pointer"],
    "classes": ["cpp-class", "cpp-constructor", "cpp-explicit-keyword", "cpp-access-specifier"],
    "inheritance": ["cpp-virtual-dispatch", "cpp-override", "cpp-final"],
    "raii_basics": ["cpp-raii", "cpp-vector", "cpp-unique-pointer", "cpp-make-unique", "cpp-shared-pointer", "cpp-make-shared"],
    "ownership_transfer": ["move"],
    "value_categories": ["cpp-value-category", "cpp-lvalue", "cpp-rvalue", "cpp-xvalue"],
    "rule_of_five": ["cpp-rule-of-five", "cpp-noexcept"],
    "templates": ["cpp-function-template", "cpp-class-template", "cpp-typename"],
    "containers": ["cpp-standard-container", "cpp-range-for", "cpp-sort"],
    "algorithms": ["cpp-standard-algorithm", "cpp-count-if"],
    "exceptions": ["cpp-try", "cpp-throw", "cpp-catch", "cpp-stack-unwinding"],
    "file_handling": ["cpp-ofstream", "cpp-ifstream", "cpp-ios-app"],
    "multithreading": ["cpp-thread", "cpp-thread-join", "cpp-data-race"],
    "constexpr_noexcept": ["cpp-constexpr", "cpp-decltype"],
    "testing_memory_safety": ["cpp-vector-at"],
    "linking": ["cpp-object-file", "cpp-linker"],
    "make": ["cpp-make", "cpp-make-target"],
    "cmake": ["cpp-cmake"],
    "compiler_flags": ["cpp-compiler-flag"],
    "toolchain_setup": ["cpp-toolchain"],
    "cuda_intro": ["cuda-platform", "cuda-host", "cuda-device", "cuda-kernel"],
    "cuda_basics": ["cuda-global", "cuda-launch", "cuda-threadidx", "cuda-blockidx", "cuda-blockdim", "cuda-malloc", "cuda-memcpy", "cuda-memcpy-h2d", "cuda-memcpy-d2h", "cuda-free", "cuda-device-sync", "cuda-get-last-error", "cuda-success", "cpp-reinterpret-cast"],
    "cuda_threads_memory": ["cuda-griddim", "cuda-shared-qualifier", "cuda-syncthreads", "cuda-host-qualifier", "cuda-device-qualifier"],
    "cuda_performance": ["cuda-warp", "cuda-coalescing", "cuda-occupancy", "cuda-event"],
    "cuda_sync_libraries": ["cuda-atomic-add", "cuda-stream", "cuda-memcpy-async", "cuda-stream-sync", "cuda-library"],
}

NEW_STEMS = set(NEW)


def name_for(global_term, language):
    return global_term["term"][language]


def definition_for(global_term, language):
    return global_term["general"][language]


def header(language):
    return {
        "az": ("Bu dərsdə ilk dəfə rast gəlinən vacib komutlar / terminlər",
               "Bu dərsdə əvvəlki dərslərdə açıqlanmış terminlərdən başqa yeni vacib komut və termin yoxdur."),
        "tr": ("Bu derste ilk kez geçen önemli komutlar / terimler",
               "Bu derste önceki derslerde açıklananların dışında yeni önemli bir komut veya terim yoktur."),
        "en": ("Important commands / terms introduced for the first time in this lesson",
               "No new important commands or terms are introduced here beyond those explained in earlier lessons."),
        "ru": ("Новые важные команды и термины этого урока",
               "В этом уроке нет новых важных команд и терминов, кроме объяснённых ранее."),
    }[language]


def render_item(language, term, definition, title, example):
    why = {
        "az": f"Bu dərsdə bu anlayış “{title}” nümunəsində istifadə olunur.",
        "tr": f"Bu derste bu kavram “{title}” örneğinde kullanılır.",
        "en": f"This lesson uses the concept in its “{title}” example.",
        "ru": f"В этом уроке понятие используется в примере «{title}».",
    }[language]
    example_label = {"az": "Nümunə", "tr": "Örnek", "en": "Example", "ru": "Пример"}[language]
    return f"- `{term}` — {definition} {why} {example_label}: `{example}`"


def make_global_term(term_id, names, definitions, example, stem, kind="concept"):
    return {
        "id": term_id,
        "term": names,
        "general": definitions,
        "usages": [],
        "sources": [CUDA_GUIDE, CUDA] if stem.startswith("cuda_") else [CPP_REF, GFG],
        "_example": example,
        "_stem": stem,
        "_kind": kind,
    }


def update():
    glossary_path = ROOT / "glossary.json"
    glossary = json.loads(glossary_path.read_text(encoding="utf-8"))
    global_terms = {term["id"]: term for term in glossary["terms"]}
    # Add missing terms. Preserve the existing multi-language source records.
    for term_id, (names, definitions, example, stem) in NEW.items():
        if term_id not in global_terms:
            global_terms[term_id] = make_global_term(term_id, names, definitions, example, stem)

    topic_by_stem = {}
    title_by_locale = {}
    topic_files = {}
    entries_by_locale = {}
    for language in LANGS:
        index_path = ROOT / f"courses/cpp/{language}/index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))
        entries_by_locale[language] = []
        for category in index["categories"]:
            for entry in category["topics"]:
                path = ROOT / entry["file"]
                topic = json.loads(path.read_text(encoding="utf-8"))
                stem = path.stem
                topic_by_stem.setdefault(stem, {})[language] = topic
                title_by_locale.setdefault(stem, {})[language] = topic["title"]
                topic_files.setdefault(stem, {})[language] = entry["file"]
                entries_by_locale[language].append((stem, path, topic))

    assigned = set()
    for stem, _, _ in entries_by_locale["en"]:
        ids = FIRST.get(stem, [])
        overlap = assigned.intersection(ids)
        if overlap:
            raise ValueError(f"Term explained more than once: {sorted(overlap)} in {stem}")
        assigned.update(ids)

    for language in LANGS:
        for stem, path, topic in entries_by_locale[language]:
                ids = FIRST.get(stem, []) if stem in FIRST else []

                term_lines = []
                for term_id in ids:
                    if term_id not in global_terms:
                        raise ValueError(f"Missing global glossary term {term_id}")
                    global_term = global_terms[term_id]
                    example = NEW.get(term_id, (None, None, None, None))[2]
                    if example is None:
                        example = {
                            "include-directive": "#include <iostream>",
                            "cpp-language": "C++20",
                            "const-qualifier": "const int answer = 42;",
                            "cpp-function-overload": "int area(int); double area(double);",
                            "reference-cpp": "void increment(int& value);",
                            "cpp-lambda-expression": "[](int x) { return x * 2; }",
                            "cpp-string-view": "std::string_view view = text;",
                            "pointer": "int* pointer = &value;",
                            "pointer-dereference": "*pointer = 8;",
                            "address-of-operator": "int* pointer = &value;",
                            "null-pointer": "int* pointer = nullptr;",
                            "cpp-class": "class Counter { public: int value; };",
                            "cpp-explicit-keyword": "explicit Counter(int value);",
                            "cpp-virtual-dispatch": "virtual int area() const;",
                            "cpp-vector": "std::vector<int> values{1, 2, 3};",
                            "cpp-unique-pointer": "auto p = std::make_unique<int>(7);",
                            "move": "auto target = std::move(source);",
                            "cpp-value-category": "value is an lvalue; 3 is a prvalue",
                            "cpp-rule-of-five": "FileOwner(FileOwner&& other) noexcept;",
                            "cpp-function-template": "template<class T> T maxOf(T a, T b);",
                            "cpp-typename": "template<typename T> T identity(T value);",
                            "cpp-standard-container": "std::vector<int> values;",
                            "cpp-standard-algorithm": "std::sort(values.begin(), values.end());",
                            "cpp-try": "try { run(); }",
                            "cpp-throw": "throw std::runtime_error(\"invalid\");",
                            "cpp-catch": "catch (const std::exception& error) {}",
                            "cpp-stack-unwinding": "local objects are destroyed while leaving scopes",
                            "cpp-ofstream": "std::ofstream out(\"data.txt\");",
                            "cpp-ifstream": "std::ifstream in(\"data.txt\");",
                            "cpp-thread": "std::thread worker(task);",
                            "cpp-thread-join": "worker.join();",
                        }.get(term_id, f"`{global_term['term']['en']}`")
                    why_by_locale = {}
                    for lang in LANGS:
                        title = title_by_locale[stem][lang]
                        why_by_locale[lang] = {
                            "az": f"Bu dərsdə bu anlayış “{title}” nümunəsində istifadə olunur.",
                            "tr": f"Bu derste bu kavram “{title}” örneğinde kullanılır.",
                            "en": f"This lesson uses the concept in its “{title}” example.",
                            "ru": f"В этом уроке понятие используется в примере «{title}».",
                        }[lang]
                    term_lines.append((term_id, example, why_by_locale))

                heading, empty = header(language)
                term_section = []
                topic["firstUseTerms"] = ids
                topic["spans"] = [s for s in topic.get("spans", [])
                                  if not (s.get("type") == "text" and
                                          s.get("text", "").startswith(header(language)[0]))]
                term_section.append({"type": "text", "text": heading + "\n", "bold": True})
                if not term_lines:
                    term_section.append({"type": "text", "text": empty})
                else:
                    for term_id, example, why_by_locale in term_lines:
                        global_term = global_terms[term_id]
                        line = render_item(language, name_for(global_term, language),
                                           definition_for(global_term, language),
                                           title_by_locale[stem][language], example)
                        term_section.append({"type": "text", "text": line + "\n"})
                        # Connect the global glossary entry to its first lesson use.
                        usages = global_term.setdefault("usages", [])
                        english_file = topic_files[stem]["en"]
                        english_topic = topic_by_stem[stem]["en"]
                        usage = next((u for u in usages if u.get("courseId") == "cpp"), None)
                        if usage is None:
                            usage = {"courseId": "cpp", "topicId": english_topic["id"],
                                     "lessonTitle": {}, "context": {}, "file": english_file}
                            usages.append(usage)
                        usage.update({"courseId": "cpp", "topicId": english_topic["id"],
                                      "lessonTitle": title_by_locale[stem],
                                      "context": why_by_locale, "file": english_file})
                        sources = set(global_term.get("sources", []))
                        sources.update([CUDA_GUIDE, CUDA] if stem.startswith("cuda_") else [CPP_REF, GFG])
                        global_term["sources"] = sorted(sources)

                # Explanatory material requested for the advanced C++ roadmap.
                if stem == "functions_basics":
                    additions = {
                        "az": ("`inline` kiçik funksiya tərifinin header-da bir neçə mənbə faylından görünməsinə imkan verir. Bu, kompilyatora çağırışı mütləq inline etməyi əmr etmir; əsasən header-da ODR baxımından təhlükəsiz tərif üçündür.\n",
                               "inline int twice(int value) { return 2 * value; }\n"),
                        "tr": ("`inline`, küçük işlev tanımının birden fazla kaynak dosyasından eklenen header’da bulunmasına izin verir. Derleyiciyi çağrıyı mutlaka inline yapmaya zorlamaz; header tanımlarında ODR kurallarına uymaya yardımcı olur.\n",
                               "inline int twice(int value) { return 2 * value; }\n"),
                        "en": ("`inline` allows a function definition in a header included by multiple source files. It does not force call-site substitution; it permits the matching definitions under the One Definition Rule.\n",
                               "inline int twice(int value) { return 2 * value; }\n"),
                        "ru": ("`inline` позволяет определению функции находиться в заголовке, включённом в несколько исходных файлов. Оно не заставляет подставлять тело при вызове, а разрешает согласованные определения по правилу одного определения.\n",
                               "inline int twice(int value) { return 2 * value; }\n"),
                    }[language]
                    if not any("inline" in s.get("text", "") for s in topic["spans"]):
                        topic["spans"].extend([{"type": "text", "text": additions[0]},
                                               {"type": "code", "language": "cpp", "code": additions[1], "showCopyButton": True}])
                elif stem == "templates":
                    additions = {
                        "az": "Funksiya şablonundan əlavə, sinif şablonu da tip parametrini sinifin üzvlərinə tətbiq edir. Bu, müxtəlif tiplər üçün eyni qutu tipini yazmağa imkan verir.\n",
                        "tr": "İşlev şablonuna ek olarak sınıf şablonu da tür parametresini sınıf üyelerine uygular. Böylece farklı türler için aynı kutu türü oluşturulur.\n",
                        "en": "A class template applies a type parameter to a class's members, allowing the same box type to work with different value types.\n",
                        "ru": "Шаблон класса применяет параметр типа к членам класса и позволяет использовать один тип-контейнер с разными типами данных.\n",
                    }[language]
                    code = "template<class T>\nclass Box {\npublic:\n    explicit Box(T value) : value_(value) {}\n    const T& get() const { return value_; }\nprivate:\n    T value_;\n};\n"
                    if not any("class template" in s.get("text", "").lower() or "sinif şablonu" in s.get("text", "").lower() for s in topic["spans"]):
                        topic["spans"].extend([{"type": "text", "text": additions},
                                               {"type": "code", "language": "cpp", "code": code, "showCopyButton": True}])
                elif stem == "raii_basics":
                    additions = {
                        "az": "`std::unique_ptr` bir sahibə, `std::shared_ptr` isə istinad sayğacı ilə bir neçə sahibə imkan verir. Bir neçə sahib həqiqətən lazım deyilsə, sadə və daha proqnozlaşdırılan `unique_ptr` seç.\n",
                        "tr": "`std::unique_ptr` tek sahip, `std::shared_ptr` ise başvuru sayacıyla birden çok sahip sağlar. Birden çok sahiplik gerçekten gerekmiyorsa daha basit `unique_ptr` seç.\n",
                        "en": "`std::unique_ptr` has one owner; `std::shared_ptr` uses a reference count for shared ownership. Prefer the simpler unique owner unless multiple owners are genuinely needed.\n",
                        "ru": "`std::unique_ptr` имеет одного владельца, а `std::shared_ptr` использует счётчик ссылок для совместного владения. Выбирайте единоличное владение, если несколько владельцев действительно не нужны.\n",
                    }[language]
                    code = "#include <memory>\n\nauto unique = std::make_unique<int>(7);\nauto shared = std::make_shared<int>(7);\nauto anotherOwner = shared;\n"
                    if not any("std::shared_ptr" in s.get("text", "") for s in topic["spans"]):
                        topic["spans"].extend([{"type": "text", "text": additions},
                                               {"type": "code", "language": "cpp", "code": code, "showCopyButton": True}])
                elif stem == "constexpr_noexcept":
                    additions = {
                        "az": "`decltype(expr)` ifadənin elan edilmiş tipini çıxarır; `decltype(auto)` qaytarılan ifadənin reference xüsusiyyətini də qoruya bilər. Bunu `auto` ilə qarışdırma.\n",
                        "tr": "`decltype(expr)` ifadenin bildirilen türünü çıkarır; `decltype(auto)` döndürülen ifadenin başvuru niteliğini de koruyabilir. `auto` ile aynı değildir.\n",
                        "en": "`decltype(expr)` obtains an expression's declared type; `decltype(auto)` can preserve the returned expression's reference category. It is not interchangeable with plain `auto`.\n",
                        "ru": "`decltype(expr)` получает объявленный тип выражения; `decltype(auto)` может сохранить ссылочную категорию возвращаемого выражения. Это не то же самое, что обычный `auto`.\n",
                    }[language]
                    code = "const int value = 7;\ndecltype(value) copy = value;\n"
                    if not any("decltype" in s.get("text", "") for s in topic["spans"]):
                        topic["spans"].extend([{"type": "text", "text": additions},
                                               {"type": "code", "language": "cpp", "code": code, "showCopyButton": True}])

                topic["spans"].extend(term_section)
                path.write_text(json.dumps(topic, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Put all registered C++ terms in the four per-course dictionaries.
    cpp_global = [t for t in global_terms.values() if any(u.get("courseId") == "cpp" for u in t.get("usages", []))]
    for language in LANGS:
        path = ROOT / f"courses/cpp/{language}/dictionary.json"
        dictionary = json.loads(path.read_text(encoding="utf-8"))
        entries = dictionary["sections"][0]["entries"]
        by_name = {item["term"].casefold(): item for item in entries}
        for term in cpp_global:
            name = term["term"][language]
            example = term.get("_example") or {
                "cpp-auto-keyword": "const auto count = 3;",
                "cpp-explicit-keyword": "explicit Counter(int value);",
                "cpp-unique-pointer": "auto p = std::make_unique<int>(7);",
                "cpp-noexcept": "void cleanup() noexcept;",
                "cpp-value-category": "std::move(value)",
                "cpp-vector": "std::vector<int> values{1, 2};",
                "cpp-thread": "std::thread worker(task);",
                "cpp-thread-join": "worker.join();",
                "cpp-ofstream": "std::ofstream out(\"data.txt\");",
                "cpp-ifstream": "std::ifstream in(\"data.txt\");",
                "cpp-getline": "std::getline(std::cin, line);",
                "cpp-function-template": "template<class T> T maximum(T a, T b);",
                "cpp-standard-container": "std::vector<int> values;",
                "cpp-standard-algorithm": "std::sort(values.begin(), values.end());",
                "cpp-function-overload": "int area(int); double area(double);",
                "cpp-typename": "template<typename T> T identity(T value);",
                "cpp-class": "class Counter { public: int value; };",
                "cpp-string-view": "std::string_view view = text;",
            }.get(term["id"], term["term"]["en"])
            item = {
                "term": name,
                "kind": "tool" if term["id"] in {"cpp-make", "cpp-cmake", "cpp-linker", "cpp-compiler-flag", "cpp-toolchain", "cuda-platform", "cuda-event", "cuda-library"} else "concept",
                "short": term["general"][language],
                "detail": term["general"][language],
                "example": example,
                "output": {
                    "az": "Nümunə termin istifadəsini göstərir.",
                    "tr": "Örnek, terimin kullanımını gösterir.",
                    "en": "The example shows the term in use.",
                    "ru": "Пример показывает использование термина.",
                }[language],
            }
            if name.casefold() in by_name:
                by_name[name.casefold()].update(item)
            else:
                entries.append(item)
                by_name[name.casefold()] = item
        path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Drop private generation fields and persist a sorted, duplicate-free glossary.
    final_terms = []
    for term in global_terms.values():
        term.pop("_example", None)
        term.pop("_stem", None)
        term.pop("_kind", None)
        final_terms.append(term)
    glossary["terms"] = final_terms
    glossary_path.write_text(json.dumps(glossary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    update()
