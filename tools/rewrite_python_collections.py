import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://docs.python.org/3/tutorial/datastructures.html",
    "https://docs.python.org/3/library/stdtypes.html#mapping-types-dict",
]

CONTENT = {
    "11_11_lists": {
        "az": {
            "title": "Siyahılar",
            "scene": "Sensor qeydlərini ardıcıllıqla emal edib sonradan hesabat üçün saxlamaq lazımdır. Siyahı elementlərin sırasını qoruyur, amma eyni siyahıya iki ad bağlamaq gözlənilməz yan təsir yarada bilər.",
            "model": "Siyahını elementlərə sıra nömrəsi ilə müraciət edilən dəyişən ardıcıllıq kimi düşün. Dəyişən adları obyektin özü deyil, ona istinaddır: `alias = readings` yeni siyahı yaratmır. `copy()` üst səviyyədə yeni siyahı yaradır, lakin iç-içə dəyişən obyektləri paylaşa bilər.",
            "step1": "Mövcud ilk nümunə indeksin sıfırdan başladığını, `append`-in siyahını yerində dəyişdirdiyini, kəsiyin isə yeni siyahı yaratdığını göstərir. Əvvəl nəticəni təxmin et; bunlar eyni əməliyyat deyil.",
            "code1": "colors = ['mavi', 'yaşıl']\ncolors.append('qırmızı')\nprint(colors[0], colors[1:])",
            "out1": "mavi ['yaşıl', 'qırmızı']",
            "step2": "İndi sensor nəticələrinin dəyişdirilən siyahısını başqa ada bağla və ayrıca səthi kopya yarat. `append` yalnız orijinal obyektə bağlı adlarda görünəcək.",
            "code2": "readings = [18, 20]\nalias = readings\nsnapshot = readings.copy()\nalias.append(22)\nprint(readings, snapshot, alias is readings)",
            "out2": "[18, 20, 22] [18, 20] True",
            "edge": "Boş siyahıda `readings[0]` `IndexError` yaradır. Siyahını onun üzərində dövr edərkən silmək elementlərin ötürülməsinə səbəb ola bilər; filtr üçün yeni siyahı qur. İç-içə siyahılarda `copy()` dərin kopya deyil.",
            "activity": "İkinci nümunədə `snapshot.append(99)` əlavə etsən, `readings` dəyişərmi? Sonra `readings = [[18], [20]]` nümunəsində səthi kopyadan sonra iç siyahını dəyiş və paylaşımın niyə qaldığını yoxla.",
            "rules": ["İndeksləmə sıfırdan başlayır; sərhədi yoxla.", "`append` siyahını yerində dəyişir.", "Yeni ad eyni obyekti göstərə bilər.", "`copy()` yalnız üst səviyyəni ayırır.", "Dövr zamanı silmək əvəzinə filtr nəticəsi yarat."],
            "diagram": "readings ─┐\n          ├── eyni siyahı obyekti\nalias ────┘\nsnapshot ─── ayrı üst-səviyyə siyahı",
            "terms_heading": "İlk dəfə işlənən anlayışlar",
            "terms_text": "`Dilim (slice)` — aralıq seçib yeni siyahı yaradır; `readings[1:]`. `Səthi kopya` — xarici siyahını ayırır, iç-içə obyektləri paylaşa bilər; `readings.copy()`.",
        },
        "tr": {
            "title": "Listeler",
            "scene": "Sensör okumalarını sıralı biçimde işleyip rapor için saklamamız gerekiyor. Liste öğe sırasını korur; ancak aynı listeye iki ad bağlamak beklenmedik yan etkilere yol açabilir.",
            "model": "Listeyi, öğelere sıra numarasıyla erişilen değiştirilebilir bir dizi gibi düşün. Değişken adları nesnenin kendisi değil, ona başvurudur: `alias = readings` yeni liste oluşturmaz. `copy()` dış listede yeni nesne üretir, fakat iç içe değiştirilebilir nesneleri paylaşabilir.",
            "step1": "İlk örnek sıfır tabanlı indeksi, `append` işleminin listeyi yerinde değiştirmesini ve dilimin yeni bir liste oluşturmasını gösteriyor. Önce sonucu tahmin et; bunlar aynı işlem değildir.",
            "code1": "colors = ['mavi', 'yaşıl']\ncolors.append('qırmızı')\nprint(colors[0], colors[1:])",
            "out1": "mavi ['yaşıl', 'qırmızı']",
            "step2": "Şimdi sensör okumalarının listesini başka bir ada bağla ve ayrıca yüzeysel bir kopya oluştur. `append` yalnızca özgün nesneye bağlı adlarda görünür.",
            "code2": "readings = [18, 20]\nalias = readings\nsnapshot = readings.copy()\nalias.append(22)\nprint(readings, snapshot, alias is readings)",
            "out2": "[18, 20, 22] [18, 20] True",
            "edge": "Boş listede `readings[0]` `IndexError` üretir. Üzerinde döngü kurarken listeden öğe silmek bazı öğelerin atlanmasına yol açabilir; filtre için yeni liste oluştur. İç içe listelerde `copy()` derin kopya değildir.",
            "activity": "İkinci örnekte `snapshot.append(99)` eklersen `readings` değişir mi? Ardından `readings = [[18], [20]]` için yüzeysel kopyadan sonra iç listeyi değiştir ve paylaşımın sürdüğünü gözle.",
            "rules": ["İndeksleme sıfırdan başlar; sınırları denetle.", "`append` listeyi yerinde değiştirir.", "Yeni bir ad aynı nesneyi gösterebilir.", "`copy()` yalnızca dış listeyi ayırır.", "Döngü sırasında silmek yerine filtre sonucu üret."],
            "diagram": "readings ─┐\n          ├── aynı liste nesnesi\nalias ────┘\nsnapshot ─── ayrı dış liste",
            "terms_heading": "İlk kez geçen kavramlar",
            "terms_text": "`Dilim (slice)` — bir aralık seçip yeni liste üretir; `readings[1:]`. `Yüzeysel kopya` — dış listeyi ayırır, iç nesneleri paylaşabilir; `readings.copy()`.",
        },
        "en": {
            "title": "Lists",
            "scene": "Sensor readings need to stay ordered while a report processes them. A list preserves order, but binding two names to one list can make a change appear in places you did not expect.",
            "model": "Think of a list as a mutable sequence addressed by position. A variable name refers to an object; it is not a box containing a private copy. `alias = readings` creates another reference to the same list. `copy()` makes a new outer list but can still share nested mutable objects.",
            "step1": "The original first example demonstrates zero-based indexing, in-place `append`, and a slice that creates a new list. Predict the result before running it: these operations have different effects.",
            "code1": "colors = ['mavi', 'yaşıl']\ncolors.append('qırmızı')\nprint(colors[0], colors[1:])",
            "out1": "mavi ['yaşıl', 'qırmızı']",
            "step2": "Now give the sensor readings a second name and make a separate shallow copy. Appending through the alias changes the shared object, while the copied outer list stays unchanged.",
            "code2": "readings = [18, 20]\nalias = readings\nsnapshot = readings.copy()\nalias.append(22)\nprint(readings, snapshot, alias is readings)",
            "out2": "[18, 20, 22] [18, 20] True",
            "edge": "On an empty list, `readings[0]` raises `IndexError`. Removing items while iterating can skip later items; build a filtered list instead. For nested lists, `copy()` is shallow: inner lists remain shared.",
            "activity": "Would `snapshot.append(99)` change `readings`? Then try `readings = [[18], [20]]`, make a shallow copy, and mutate an inner list. Explain why the two outer lists still show that change.",
            "rules": ["Indexes start at zero; check bounds.", "`append` mutates the list in place.", "A second name may refer to the same object.", "`copy()` separates only the outer list.", "Build a filtered list instead of deleting during iteration."],
            "diagram": "readings ─┐\n          ├── same list object\nalias ────┘\nsnapshot ─── separate outer list",
            "terms_heading": "Terms first introduced here",
            "terms_text": "`Slice` — selects a range into a new list; `readings[1:]`. `Shallow copy` — copies the outer list but may share nested objects; `readings.copy()`.",
        },
        "ru": {
            "title": "Списки",
            "scene": "Показания датчика нужно обрабатывать по порядку и сохранять для отчёта. Список хранит порядок элементов, но два имени, указывающие на один список, могут вызвать неожиданное побочное изменение.",
            "model": "Представь список как изменяемую последовательность с доступом по позиции. Имя переменной ссылается на объект, а не хранит отдельную копию. `alias = readings` создаёт вторую ссылку на тот же список. `copy()` создаёт новый внешний список, но вложенные изменяемые объекты могут остаться общими.",
            "step1": "Исходный первый пример показывает индексацию с нуля, изменение списка на месте через `append` и срез, создающий новый список. Сначала предскажи результат: у этих операций разные последствия.",
            "code1": "colors = ['mavi', 'yaşıl']\ncolors.append('qırmızı')\nprint(colors[0], colors[1:])",
            "out1": "mavi ['yaşıl', 'qırmızı']",
            "step2": "Теперь свяжи показания датчика со вторым именем и создай отдельную поверхностную копию. Добавление через псевдоним меняет общий объект, а внешняя копия остаётся прежней.",
            "code2": "readings = [18, 20]\nalias = readings\nsnapshot = readings.copy()\nalias.append(22)\nprint(readings, snapshot, alias is readings)",
            "out2": "[18, 20, 22] [18, 20] True",
            "edge": "Для пустого списка `readings[0]` вызывает `IndexError`. Удаление элементов во время перебора может пропустить следующие элементы; вместо этого создай отфильтрованный список. Для вложенных списков `copy()` копирует только внешний уровень.",
            "activity": "Изменятся ли `readings`, если добавить `snapshot.append(99)`? Затем проверь `readings = [[18], [20]]`: создай поверхностную копию и измени вложенный список. Почему изменение видно через оба внешних списка?",
            "rules": ["Индексы начинаются с нуля; проверяй границы.", "`append` изменяет список на месте.", "Другое имя может ссылаться на тот же объект.", "`copy()` отделяет только внешний список.", "Не удаляй элементы при переборе — создай новый список."],
            "diagram": "readings ─┐\n          ├── один и тот же список\nalias ────┘\nsnapshot ─── отдельный внешний список",
            "terms_heading": "Новые термины",
            "terms_text": "`Срез` — выбирает диапазон и создаёт новый список; `readings[1:]`. `Поверхностная копия` — копирует внешний список, но может разделять вложенные объекты; `readings.copy()`.",
        },
    },
    "13_13_dictionaries": {
        "az": {
            "title": "Lüğətlər",
            "scene": "Sensor adlarına görə son göstəricini tapıb hesabatda istifadə etmək istəyirik. Siyahıda mövqeni bilmək lazımdır; lüğət isə sabit açarı dəyərə bağlayır və olmayan açarın ayrıca yoxlanmasını tələb edir.",
            "model": "Lüğəti açardan dəyərə xəritə kimi düşün. Açarlar unikal və hashable olmalıdır; eyni açarı yenidən yazmaq əvvəlki dəyəri əvəz edir. `data[key]` açar olmadıqda `KeyError` verir, `get` isə ehtiyat dəyər qaytara bilər.",
            "step1": "İlk nümunə sahələrə açarla müraciəti və `get`-i göstərir. `person['age'] += 1` mövcud dəyəri yeniləyir; `get` isə adı olmayan sahə üçün xəta vermədən nəticə verir.",
            "code1": "person = {'name': 'Aylin', 'age': 20}\nprint(person.get('name'))\nperson['age'] += 1",
            "out1": "Aylin",
            "step2": "Gündəlik hesabatında əvvəlki sayğacı artır, yeni hadisə üçün isə `get(..., 0)` ilə sıfırdan başla. Beləliklə, olmayan açarı oxumadan təhlükəsiz yeniləmə aparılır.",
            "code2": "counts = {'ok': 2}\ncounts['ok'] += 1\ncounts['warning'] = counts.get('warning', 0) + 1\nprint(counts)",
            "out2": "{'ok': 3, 'warning': 1}",
            "edge": "`counts['missing']` açar yoxdursa `KeyError` yaradır; `get`-in standartı `None` olduğu üçün nəticə dəyəri `None` ola bilirsə ayrıca sentinel seç. Siyahı hashable deyil və lüğət açarı ola bilməz; tuple ola bilər.",
            "activity": "`counts.get('warning', 0)` yerinə `counts['warning']` yazsan, proqram hansı sətirdə dayanacaq? Sonra lüğətə eyni açarı iki dəfə əlavə et və hansı dəyərin qaldığını təxmin et.",
            "rules": ["Siyahı mövqeyə, lüğət isə açara görə seçir.", "Açarlar unikal və hashable olmalıdır.", "Olmaya bilən açarı `get` ilə oxu.", "Təyin etmək olmayan açarı yaradır; artırmaq əvvəl mövcud olmasını tələb edir.", "Eyni açarın son dəyəri əvvəlkini əvəz edir."],
            "diagram": "sensor adı (açar) ──→ son göstərici (dəyər)\n\"temp\" ─────────────→ 21.5\n\"humidity\" ─────────→ 48",
            "terms_heading": "İlk dəfə işlənən anlayışlar",
            "terms_text": "`KeyError` — mövcud olmayan açarın `[]` ilə oxunma xətası; `data['missing']`.",
        },
        "tr": {
            "title": "Sözlükler",
            "scene": "Sensör adına göre son ölçümü bulup raporda kullanmak istiyoruz. Listede konumu bilmek gerekir; sözlük ise sabit bir anahtarı değere bağlar ve bulunmayan anahtarı ayrıca ele almayı gerektirir.",
            "model": "Sözlüğü anahtardan değere eşleme olarak düşün. Anahtarlar benzersiz ve hashable olmalıdır; aynı anahtara yeniden değer atamak önceki değeri değiştirir. `data[key]` anahtar yoksa `KeyError` üretir; `get` varsayılan değer döndürebilir.",
            "step1": "İlk örnek alanlara anahtarla erişimi ve `get` kullanımını gösteriyor. `person['age'] += 1` mevcut değeri günceller; `get` ise bulunmayan alanı hata vermeden okuyabilir.",
            "code1": "person = {'name': 'Aylin', 'age': 20}\nprint(person.get('name'))\nperson['age'] += 1",
            "out1": "Aylin",
            "step2": "Günlük raporunda mevcut sayacı artır, yeni bir olay için `get(..., 0)` ile sıfırdan başla. Böylece olmayan bir anahtarı doğrudan okumadan güvenli güncelleme yaparsın.",
            "code2": "counts = {'ok': 2}\ncounts['ok'] += 1\ncounts['warning'] = counts.get('warning', 0) + 1\nprint(counts)",
            "out2": "{'ok': 3, 'warning': 1}",
            "edge": "`counts['missing']`, anahtar yoksa `KeyError` üretir. `get` varsayılan olarak `None` döndürür; gerçek değer `None` olabiliyorsa farklı bir sentinel kullan. Listeler hashable değildir ve sözlük anahtarı olamaz; demetler olabilir.",
            "activity": "`counts.get('warning', 0)` yerine `counts['warning']` yazarsan program hangi satırda hata verir? Sonra aynı anahtarı iki kez ata ve hangi değerin kalacağını tahmin et.",
            "rules": ["Liste konumla, sözlük anahtarla erişilir.", "Anahtarlar benzersiz ve hashable olmalıdır.", "Bulunmayabilecek anahtarı `get` ile oku.", "Atama yeni anahtar oluşturur; artırma önce var olmasını gerektirir.", "Aynı anahtarın son değeri öncekinin yerini alır."],
            "diagram": "sensör adı (anahtar) ──→ son ölçüm (değer)\n\"temp\" ───────────────→ 21.5\n\"humidity\" ───────────→ 48",
            "terms_heading": "İlk kez geçen kavramlar",
            "terms_text": "`KeyError` — olmayan anahtarı `[]` ile okuma hatası; `data['missing']`.",
        },
        "en": {
            "title": "Dictionaries",
            "scene": "A report needs the latest reading by sensor name. A list requires you to know a position; a dictionary maps a stable key to a value and makes missing-key behavior an explicit choice.",
            "model": "Treat a dictionary as a key-to-value mapping. Keys must be unique and hashable; assigning the same key again replaces its value. `data[key]` raises `KeyError` when the key is absent, while `get` can return a fallback.",
            "step1": "The original first example shows key-based access and `get`. `person['age'] += 1` updates an existing value; `get` reads a possibly absent field without raising an exception.",
            "code1": "person = {'name': 'Aylin', 'age': 20}\nprint(person.get('name'))\nperson['age'] += 1",
            "out1": "Aylin",
            "step2": "For a daily report, increment a counter that exists and use `get(..., 0)` to initialize a new event type. This avoids reading an absent key before updating it.",
            "code2": "counts = {'ok': 2}\ncounts['ok'] += 1\ncounts['warning'] = counts.get('warning', 0) + 1\nprint(counts)",
            "out2": "{'ok': 3, 'warning': 1}",
            "edge": "`counts['missing']` raises `KeyError` if the key is absent. `get` defaults to `None`, so use a distinct sentinel if `None` can be a real value. Lists are unhashable and cannot be keys; tuples can be keys when their contents are hashable.",
            "activity": "Replace `counts.get('warning', 0)` with `counts['warning']`: which line fails, and why? Then assign the same key twice and predict which value remains.",
            "rules": ["Lists select by position; dictionaries select by key.", "Keys must be unique and hashable.", "Use `get` for keys that may be absent.", "Assignment creates a missing key; incrementing requires a current value.", "A later assignment replaces the value for that key."],
            "diagram": "sensor name (key) ──→ latest reading (value)\n\"temp\" ─────────────→ 21.5\n\"humidity\" ─────────→ 48",
            "terms_heading": "Terms first introduced here",
            "terms_text": "`KeyError` — the error from indexing a missing key; `data['missing']`.",
        },
        "ru": {
            "title": "Словари",
            "scene": "Для отчёта нужно найти последнее показание по имени датчика. В списке требуется знать позицию; словарь связывает постоянный ключ со значением, а поведение отсутствующего ключа нужно выбрать явно.",
            "model": "Представь словарь как отображение ключа в значение. Ключи должны быть уникальными и хешируемыми; повторное присваивание тому же ключу заменяет значение. `data[key]` вызывает `KeyError`, если ключа нет; `get` может вернуть запасное значение.",
            "step1": "Первый пример показывает доступ по ключу и `get`. `person['age'] += 1` обновляет существующее значение, а `get` читает поле, которого может не быть, без исключения.",
            "code1": "person = {'name': 'Aylin', 'age': 20}\nprint(person.get('name'))\nperson['age'] += 1",
            "out1": "Aylin",
            "step2": "В ежедневном отчёте увеличь существующий счётчик, а для нового типа события начни с нуля через `get(..., 0)`. Так код не пытается сначала прочитать отсутствующий ключ.",
            "code2": "counts = {'ok': 2}\ncounts['ok'] += 1\ncounts['warning'] = counts.get('warning', 0) + 1\nprint(counts)",
            "out2": "{'ok': 3, 'warning': 1}",
            "edge": "`counts['missing']` вызывает `KeyError`, если ключ отсутствует. По умолчанию `get` возвращает `None`; выбери отдельный маркер, если `None` может быть настоящим значением. Список нехешируем и не может быть ключом; кортеж может, если его элементы хешируемы.",
            "activity": "Замени `counts.get('warning', 0)` на `counts['warning']`: какая строка завершится ошибкой и почему? Затем присвой одному ключу два значения и предскажи, какое останется.",
            "rules": ["Список выбирает по позиции, словарь — по ключу.", "Ключи уникальны и хешируемы.", "Для возможного отсутствующего ключа используй `get`.", "Присваивание создаёт ключ; увеличение требует существующего значения.", "Повторное присваивание заменяет значение ключа."],
            "diagram": "имя датчика (ключ) ──→ последнее показание (значение)\n\"temp\" ───────────────→ 21.5\n\"humidity\" ───────────→ 48",
            "terms_heading": "Новые термины",
            "terms_text": "`KeyError` — ошибка при чтении отсутствующего ключа через `[]`; `data['missing']`.",
        },
    },
    "21_21_list_methods": {
        "az": {
            "title": "Siyahı metodları və sıralama",
            "scene": "Hesabat sensor oxunuşlarını artan temperaturla göstərməlidir, amma ilkin gəlmə ardıcıllığını da saxlamalıdır. Siyahını sıralamaq mümkündür, lakin hansı əməliyyatın orijinalı dəyişdirdiyini bilmək vacibdir.",
            "model": "`sorted(x)` orijinal iterasiyanı saxlayıb sıralanmış yeni siyahı qaytarır; `x.sort()` isə siyahının özünü yerində dəyişdirir. `key` funksiyası hər elementi müqayisə üçün istifadə olunan qiymətə çevirir. Python sıralaması stabildir: bərabər açarlı elementlər əvvəlki sırasını qoruyur.",
            "step1": "Bu mövzunun əvvəlki nümunəsi `append` ilə ölçmə əlavə edir, `sorted` ilə ayrıca sıralanmış görünüş yaradır. İki çapı müqayisə et: hesabat üçün sıra dəyişir, lakin `scores` eyni qalır.",
            "code1": "scores = [8, 3, 5]\nscores.append(10)\nprint(sorted(scores))\nprint(scores)",
            "out1": "[3, 5, 8, 10]\n[8, 3, 5, 10]",
            "step2": "Sensor cütlərində birinci dəyər ad, ikinci isə temperaturdur. `key` yalnız ikinci sahəni müqayisə edir; eyni temperaturda `north` və `west` əvvəlki daxilolma sırasını saxlayır.",
            "code2": "readings = [('north', 21.5), ('south', 19.0), ('west', 21.5)]\nby_temperature = sorted(readings, key=lambda row: row[1])\nprint(by_temperature)\nprint(readings)",
            "out2": "[('south', 19.0), ('north', 21.5), ('west', 21.5)]\n[('north', 21.5), ('south', 19.0), ('west', 21.5)]",
            "edge": "`list.sort()` yeni siyahı qaytarmır; `result = readings.sort()` yazmaq `result`-u `None` edir. Qarışıq və bir-biri ilə müqayisə olunmayan tiplər üçün standart sıralama `TypeError` verə bilər; uyğun `key` seç.",
            "activity": "İkinci nümunədə `key=lambda row: row[0]` yazsan nəticə necə dəyişər? Sonra eyni temperaturu olan iki ölçməni yerlərini dəyişmədən sıralayıb stabilliyi yoxla.",
            "rules": ["Yeni sıralanmış nəticə üçün `sorted` seç.", "Orijinal siyahı dəyişməlidirsə `sort` işlət.", "`sort`-un qaytardığı nəticə `None`-dur.", "Mürəkkəb elementdə müqayisə sahəsini `key` ilə göstər.", "Stabil sıralama bərabər açarlarda ilkin sıranı qoruyur."],
            "diagram": "readings (daxilolma sırası) ──sorted(key=temp)──→ yeni hesabat siyahısı\n       └──────────────────────────────→ dəyişmədən qalır",
            "terms_heading": "İlk dəfə işlənən anlayışlar",
            "terms_text": "`Sıralama açarı (key)` — elementdən müqayisə dəyəri çıxarır; `key=lambda row: row[1]`. `Stabil sıralama` — bərabər açarlı elementlərin əvvəlki sırasını saxlayır.",
        },
        "tr": {
            "title": "Liste metotları ve sıralama",
            "scene": "Rapor sensör ölçümlerini artan sıcaklığa göre göstermeli, ancak ilk geliş sırasını da korumalı. Listeyi sıralayabiliriz; hangi işlemin özgün listeyi değiştirdiğini bilmek önemlidir.",
            "model": "`sorted(x)` özgün yineleyiciyi koruyup sıralanmış yeni bir liste döndürür; `x.sort()` listenin kendisini yerinde değiştirir. `key` fonksiyonu her öğeyi karşılaştırma değerine dönüştürür. Python sıralaması kararlıdır: eşit anahtarlı öğeler önceki sıralarını korur.",
            "step1": "Önceki örnek `append` ile ölçüm ekleyip `sorted` ile ayrı bir sıralı görünüm oluşturuyor. İki çıktıyı karşılaştır: rapor sıralanır, fakat `scores` aynı kalır.",
            "code1": "scores = [8, 3, 5]\nscores.append(10)\nprint(sorted(scores))\nprint(scores)",
            "out1": "[3, 5, 8, 10]\n[8, 3, 5, 10]",
            "step2": "Sensör çiftlerinde ilk değer ad, ikincisi sıcaklıktır. `key` yalnızca ikinci alanı karşılaştırır; eşit sıcaklıktaki `north` ve `west` ilk geliş sırasını korur.",
            "code2": "readings = [('north', 21.5), ('south', 19.0), ('west', 21.5)]\nby_temperature = sorted(readings, key=lambda row: row[1])\nprint(by_temperature)\nprint(readings)",
            "out2": "[('south', 19.0), ('north', 21.5), ('west', 21.5)]\n[('north', 21.5), ('south', 19.0), ('west', 21.5)]",
            "edge": "`list.sort()` yeni bir liste döndürmez; `result = readings.sort()` yazarsan `result` değeri `None` olur. Birbiriyle karşılaştırılamayan türleri sıralamak `TypeError` üretebilir; uygun bir `key` seç.",
            "activity": "İkinci örnekte `key=lambda row: row[0]` kullansan sıralama nasıl değişir? Aynı sıcaklıktaki iki ölçümün sırasını koruyarak kararlı sıralamayı doğrula.",
            "rules": ["Yeni sıralı sonuç için `sorted` kullan.", "Özgün liste değişecekse `sort` kullan.", "`sort` dönüş değeri `None` olur.", "Karmaşık öğelerde karşılaştırma alanını `key` ile belirt.", "Kararlı sıralama eşit anahtarlarda özgün sırayı korur."],
            "diagram": "readings (geliş sırası) ──sorted(key=temp)──→ yeni rapor listesi\n       └──────────────────────────────→ değişmeden kalır",
            "terms_heading": "İlk kez geçen kavramlar",
            "terms_text": "`Sıralama anahtarı (key)` — öğeden karşılaştırma değerini çıkarır; `key=lambda row: row[1]`. `Kararlı sıralama` — eşit anahtarlı öğelerin önceki sırasını korur.",
        },
        "en": {
            "title": "List methods and sorting",
            "scene": "A report should show sensor readings by increasing temperature but preserve their arrival order for another calculation. Sorting is useful only if you know whether it changes the source list.",
            "model": "`sorted(x)` returns a new sorted list and leaves the input alone; `x.sort()` mutates the list in place and returns `None`. A `key` function extracts the value used for comparison. Python's sort is stable: equal keys retain their original relative order.",
            "step1": "The original example appends a reading and uses `sorted` to make a separate view. Compare both prints: the report is ordered, while `scores` keeps its arrival order.",
            "code1": "scores = [8, 3, 5]\nscores.append(10)\nprint(sorted(scores))\nprint(scores)",
            "out1": "[3, 5, 8, 10]\n[8, 3, 5, 10]",
            "step2": "Each sensor tuple stores a name followed by a temperature. The key compares only the second field; the equal-temperature `north` and `west` readings keep their original order.",
            "code2": "readings = [('north', 21.5), ('south', 19.0), ('west', 21.5)]\nby_temperature = sorted(readings, key=lambda row: row[1])\nprint(by_temperature)\nprint(readings)",
            "out2": "[('south', 19.0), ('north', 21.5), ('west', 21.5)]\n[('north', 21.5), ('south', 19.0), ('west', 21.5)]",
            "edge": "`list.sort()` does not return the sorted list; `result = readings.sort()` makes `result` equal to `None`. Sorting incompatible values can raise `TypeError`; provide a `key` that produces comparable values.",
            "activity": "What changes if the second example uses `key=lambda row: row[0]`? Then keep two readings at the same temperature and verify their relative order.",
            "rules": ["Use `sorted` when you need a new ordered result.", "Use `sort` when the original list should change.", "`sort` returns `None`.", "Choose an explicit `key` for structured records.", "Stable sorting preserves the order of equal keys."],
            "diagram": "readings (arrival order) ──sorted(key=temp)──→ new report list\n       └────────────────────────────────→ remains unchanged",
            "terms_heading": "Terms first introduced here",
            "terms_text": "`Sort key` — extracts the comparison value from each item; `key=lambda row: row[1]`. `Stable sort` — preserves the previous order of items with equal keys.",
        },
        "ru": {
            "title": "Методы списков и сортировка",
            "scene": "В отчёте показания датчиков нужно вывести по возрастанию температуры, сохранив порядок поступления для другого расчёта. Важно понимать, меняет ли сортировка исходный список.",
            "model": "`sorted(x)` возвращает новый отсортированный список, не меняя исходный; `x.sort()` изменяет список на месте и возвращает `None`. Функция `key` извлекает значение для сравнения. Сортировка Python стабильна: элементы с равными ключами сохраняют исходный взаимный порядок.",
            "step1": "Исходный пример добавляет показание через `append` и создаёт отдельное представление с помощью `sorted`. Сравни выводы: отчёт упорядочен, а `scores` сохраняет порядок поступления.",
            "code1": "scores = [8, 3, 5]\nscores.append(10)\nprint(sorted(scores))\nprint(scores)",
            "out1": "[3, 5, 8, 10]\n[8, 3, 5, 10]",
            "step2": "В кортеже датчика сначала указано имя, затем температура. Ключ сравнивает только второе поле; показания `north` и `west` с одинаковой температурой сохраняют исходный порядок.",
            "code2": "readings = [('north', 21.5), ('south', 19.0), ('west', 21.5)]\nby_temperature = sorted(readings, key=lambda row: row[1])\nprint(by_temperature)\nprint(readings)",
            "out2": "[('south', 19.0), ('north', 21.5), ('west', 21.5)]\n[('north', 21.5), ('south', 19.0), ('west', 21.5)]",
            "edge": "`list.sort()` не возвращает отсортированный список: после `result = readings.sort()` переменная `result` равна `None`. Несовместимые типы могут вызвать `TypeError`; укажи `key`, возвращающий сравнимые значения.",
            "activity": "Как изменится результат, если во втором примере задать `key=lambda row: row[0]`? Затем проверь, что два показания с одинаковой температурой сохраняют относительный порядок.",
            "rules": ["Используй `sorted`, если нужен новый результат.", "Используй `sort`, если исходный список должен измениться.", "`sort` возвращает `None`.", "Для записей с полями явно укажи `key`.", "Стабильная сортировка сохраняет порядок элементов с равными ключами."],
            "diagram": "readings (порядок поступления) ──sorted(key=temp)──→ новый список отчёта\n       └─────────────────────────────────────→ без изменений",
            "terms_heading": "Новые термины",
            "terms_text": "`Ключ сортировки` — извлекает значение для сравнения; `key=lambda row: row[1]`. `Стабильная сортировка` — сохраняет прежний порядок элементов с равными ключами.",
        },
    },
    "12_12_tuples_sets": {
        "az": {
            "title": "Tuple və set",
            "scene": "Hər ölçmənin enlik və uzunluq koordinatları sabit cüt kimi saxlanmalı, təkrarlanan sensor etiketləri isə bir dəfə görünməlidir. Tuple sabit quruluş üçün, set isə təkrarsızlıq və üzvlük yoxlaması üçün uyğundur.",
            "model": "Tuple mövqeləri olan dəyişməz ardıcıllıqdır; set unikal, hashable elementlər toplusudur və sırası zəmanətli deyil. Dəyişməz tuple özü dəyişmir, amma daxilindəki siyahı kimi dəyişən obyekt yenə dəyişə bilər. Set-də `in` yoxlaması təkrarsız elementlərə əsaslanır.",
            "step1": "İlk nümunədə tuple koordinatları birlikdə saxlayır. Set təkrarlanan `2`-ni bir dəfə saxlayır; çap zamanı `sorted` istifadə edirik, çünki set elementlərinin sırasına güvənmək olmaz.",
            "code1": "point = (3, 4)\nunique = {1, 2, 2, 3}\nprint('Point tuple:', point, 'set contains', sorted(unique))\nprint(sorted({1, 2} & {2, 3}))",
            "out1": "Point tuple: (3, 4) set contains [1, 2, 3]\n[2]",
            "step2": "Sensorların gözlənilən və gələn etiketlərini müqayisə et. Fərq əməliyyatı unudulan etiketi, kəsişmə ümumi etiketi, birləşmə isə bütün unikal etiketləri tapır.",
            "code2": "expected = {'temp', 'humidity'}\nreceived = {'temp', 'humidity', 'pressure'}\nprint(sorted(expected - received))\nprint(sorted(received - expected))\nprint(sorted(expected & received))",
            "out2": "[]\n['pressure']\n['humidity', 'temp']",
            "edge": "Boş tuple `()` yazılır, amma `{}` boş lüğətdir; boş set üçün `set()` çağır. Set-ə siyahı əlavə edilə bilməz, çünki o hashable deyil. Tuple daxilindəki siyahı dəyişə bilər və belə tuple set açarı ola bilməz.",
            "activity": "`expected`-ə `pressure` əlavə etsən, fərq nəticələri necə dəyişər? `point = (3, [4])` yarat və `point[1].append(5)` sətirinin niyə işlədiyini, `point[0] = 9` sətirinin isə niyə xəta verdiyini izah et.",
            "rules": ["Tuple sabit mövqeləri birlikdə saxlayır.", "Tuple dəyişməzdir, amma içindəki dəyişən obyekt dəyişə bilər.", "Set təkrarları silir və sabit sıra vermir.", "Boş set `set()` ilə yaradılır.", "Set əməliyyatları üzvlük, fərq, kəsişmə və birləşməni ifadə edir."],
            "diagram": "expected ─────┐\n              ├── unique labels\nreceived ─────┘  missing / extra / shared",
            "terms_heading": "İlk dəfə işlənən anlayışlar",
            "terms_text": "`Hashable dəyər` — hash-i dəyişmədiyi üçün set üzvü və ya lüğət açarı ola bilir; `\"temp\"`. `Fərq əməliyyatı` — soldakı set-də olub sağdakında olmayanları seçir; `expected - received`.",
        },
        "tr": {
            "title": "Demetler ve kümeler",
            "scene": "Her ölçümün enlem ve boylamını sabit bir çift olarak saklamak, yinelenen sensör etiketlerini ise tekilleştirmek gerekiyor. Demet sabit yapıya, küme ise benzersizliğe ve üyelik denetimine uygundur.",
            "model": "Demet, konumları olan değiştirilemez bir dizidir; küme benzersiz ve hashable öğeler tutar, sırası garanti edilmez. Değiştirilemez bir demetin içindeki liste gibi değiştirilebilir nesne yine de değişebilir. Kümede `in`, benzersiz öğeleri denetler.",
            "step1": "İlk örnekte demet koordinatları birlikte tutar. Küme yinelenen `2` değerini tek kez saklar; kümenin sırasına güvenemeyeceğimiz için çıktıyı `sorted` ile düzenli gösteririz.",
            "code1": "point = (3, 4)\nunique = {1, 2, 2, 3}\nprint('Point tuple:', point, 'set contains', sorted(unique))\nprint(sorted({1, 2} & {2, 3}))",
            "out1": "Point tuple: (3, 4) set contains [1, 2, 3]\n[2]",
            "step2": "Beklenen ve alınan sensör etiketlerini karşılaştır. Küme farkı eksik veya fazladan etiketi, kesişim ortak etiketi, birleşim ise tüm benzersiz etiketleri verir.",
            "code2": "expected = {'temp', 'humidity'}\nreceived = {'temp', 'humidity', 'pressure'}\nprint(sorted(expected - received))\nprint(sorted(received - expected))\nprint(sorted(expected & received))",
            "out2": "[]\n['pressure']\n['humidity', 'temp']",
            "edge": "Boş demet `()` biçimindedir; `{}` boş sözlük oluşturur. Boş küme için `set()` kullan. Liste hashable olmadığı için kümeye eklenemez. Demetin içindeki liste değişebilir; bu nedenle böyle bir demet küme anahtarı olamaz.",
            "activity": "`expected` kümesine `pressure` eklersen farklar nasıl değişir? `point = (3, [4])` oluştur; `point[1].append(5)` neden çalışırken `point[0] = 9` neden hata verir?",
            "rules": ["Demet sabit konumları birlikte tutar.", "Demetin kendisi değişmez; içindeki değişebilir nesne değişebilir.", "Küme tekrarları kaldırır ve sabit sıra sağlamaz.", "Boş küme `set()` ile oluşturulur.", "Küme işlemleri üyelik, fark, kesişim ve birleşimi ifade eder."],
            "diagram": "expected ─────┐\n              ├── benzersiz etiketler\nreceived ─────┘  eksik / fazla / ortak",
            "terms_heading": "İlk kez geçen kavramlar",
            "terms_text": "`Hashable değer` — hash değeri değişmediği için küme öğesi veya sözlük anahtarı olabilir; `\"temp\"`. `Küme farkı` — solda olup sağda bulunmayanları seçer; `expected - received`.",
        },
        "en": {
            "title": "Tuples and sets",
            "scene": "Each sensor reading needs a fixed latitude/longitude pair, while repeated sensor labels should count only once. A tuple suits a fixed record; a set suits uniqueness and membership checks.",
            "model": "A tuple is an immutable sequence of positions; a set stores unique hashable items and promises no iteration order. The tuple's bindings cannot change, but a mutable object inside it can still change. Set membership asks whether a unique item is present.",
            "step1": "The original example groups coordinates in a tuple. The set keeps the repeated `2` once; `sorted` is used for display because a set's iteration order is not a contract.",
            "code1": "point = (3, 4)\nunique = {1, 2, 2, 3}\nprint('Point tuple:', point, 'set contains', sorted(unique))\nprint(sorted({1, 2} & {2, 3}))",
            "out1": "Point tuple: (3, 4) set contains [1, 2, 3]\n[2]",
            "step2": "Compare the expected and received sensor labels. Set difference finds missing or extra labels, intersection finds shared labels, and union gives every unique label.",
            "code2": "expected = {'temp', 'humidity'}\nreceived = {'temp', 'humidity', 'pressure'}\nprint(sorted(expected - received))\nprint(sorted(received - expected))\nprint(sorted(expected & received))",
            "out2": "[]\n['pressure']\n['humidity', 'temp']",
            "edge": "An empty tuple is `()`; `{}` creates an empty dictionary. Use `set()` for an empty set. A list is unhashable and cannot be a set member. A tuple containing a list is not deeply immutable and cannot be used as a set key.",
            "activity": "If `pressure` is added to `expected`, how do the differences change? Try `point = (3, [4])`: why does `point[1].append(5)` work while `point[0] = 9` raises an error?",
            "rules": ["Use tuples to group fixed-position values.", "A tuple is immutable, but a mutable item inside it may change.", "Sets remove duplicates and do not promise an order.", "Create an empty set with `set()`.", "Set operations express membership, difference, intersection, and union."],
            "diagram": "expected ─────┐\n              ├── unique labels\nreceived ─────┘  missing / extra / shared",
            "terms_heading": "Terms first introduced here",
            "terms_text": "`Hashable value` — a value with a stable hash that can be a set member or dictionary key; `\"temp\"`. `Set difference` — selects items in the left set but not the right; `expected - received`.",
        },
        "ru": {
            "title": "Кортежи и множества",
            "scene": "Для каждого показания датчика нужно хранить постоянную пару широты и долготы, а повторяющиеся метки датчиков учитывать один раз. Кортеж подходит для фиксированной записи, множество — для уникальности и проверки членства.",
            "model": "Кортеж — неизменяемая последовательность позиций; множество хранит уникальные хешируемые элементы, но не гарантирует порядок перебора. Состав самого кортежа менять нельзя, однако изменяемый объект внутри него может измениться. Проверка `in` ищет уникальный элемент.",
            "step1": "Первый пример объединяет координаты в кортеже. Множество хранит повторяющуюся `2` один раз; для вывода используем `sorted`, потому что порядок множества не гарантирован.",
            "code1": "point = (3, 4)\nunique = {1, 2, 2, 3}\nprint('Point tuple:', point, 'set contains', sorted(unique))\nprint(sorted({1, 2} & {2, 3}))",
            "out1": "Point tuple: (3, 4) set contains [1, 2, 3]\n[2]",
            "step2": "Сравни ожидаемые и полученные метки датчиков. Разность множеств показывает недостающие или лишние метки, пересечение — общие, объединение — все уникальные.",
            "code2": "expected = {'temp', 'humidity'}\nreceived = {'temp', 'humidity', 'pressure'}\nprint(sorted(expected - received))\nprint(sorted(received - expected))\nprint(sorted(expected & received))",
            "out2": "[]\n['pressure']\n['humidity', 'temp']",
            "edge": "Пустой кортеж записывается как `()`, а `{}` создаёт пустой словарь. Для пустого множества используй `set()`. Список нехешируем и не может быть элементом множества. Кортеж со списком внутри не является глубоко неизменяемым и не подходит как ключ множества.",
            "activity": "Как изменятся разности, если добавить `pressure` в `expected`? Проверь `point = (3, [4])`: почему `point[1].append(5)` работает, а `point[0] = 9` вызывает ошибку?",
            "rules": ["Группируй фиксированные поля в кортеже.", "Кортеж неизменяем, но вложенный изменяемый объект может меняться.", "Множество удаляет дубликаты и не гарантирует порядок.", "Пустое множество создаётся через `set()`.", "Операции множества выражают членство, разность, пересечение и объединение."],
            "diagram": "expected ─────┐\n              ├── уникальные метки\nreceived ─────┘  пропущенные / лишние / общие",
            "terms_heading": "Новые термины",
            "terms_text": "`Хешируемое значение` — значение со стабильным хешем, пригодное для множества или ключа словаря; `\"temp\"`. `Разность множеств` — выбирает элементы левого множества, отсутствующие в правом; `expected - received`.",
        },
    },
}

GLOSSARY = {
    "11_11_lists": {
        "az": [
            ("Dilim (slice)", "Aralığı seçib yeni siyahı yaradır.", "Başlanğıc, son və addım dəyərləri ilə siyahının hissəsinə baxmağa imkan verir.", "readings[1:]"),
            ("Səthi kopya", "Xarici siyahının yeni nüsxəsini yaradır.", "İç-içə dəyişən obyektlər köhnə və yeni siyahı arasında paylaşıla bilər.", "snapshot = readings.copy()"),
        ],
        "tr": [
            ("Dilim (slice)", "Bir aralık seçerek yeni liste oluşturur.", "Başlangıç, bitiş ve adım ile listenin bir bölümünü seçer.", "readings[1:]"),
            ("Yüzeysel kopya", "Dış listenin yeni bir kopyasını oluşturur.", "İç içe değiştirilebilir nesneler eski ve yeni liste arasında paylaşılabilir.", "snapshot = readings.copy()"),
        ],
        "en": [
            ("Slice", "Selects a range and returns a new list.", "Start, stop, and step select part of a sequence without changing the original.", "readings[1:]"),
            ("Shallow copy", "Creates a new outer list.", "Nested mutable objects can still be shared by the old and new lists.", "snapshot = readings.copy()"),
        ],
        "ru": [
            ("Срез", "Выбирает диапазон и возвращает новый список.", "Начало, конец и шаг задают часть последовательности, не меняя исходный список.", "readings[1:]"),
            ("Поверхностная копия", "Создаёт новый внешний список.", "Вложенные изменяемые объекты могут остаться общими для двух списков.", "snapshot = readings.copy()"),
        ],
    },
    "13_13_dictionaries": {
        "az": [
            ("KeyError", "Lüğətdə olmayan açar `[]` ilə oxunanda yaranan xəta.", "Gözlənilən olmayan açar üçün `get` və ya açarın mövcudluğunu yoxla.", "data['missing']"),
        ],
        "tr": [
            ("KeyError", "Sözlükte bulunmayan bir anahtar `[]` ile okununca oluşan hata.", "Olmaması beklenen anahtar için `get` kullan veya varlığını denetle.", "data['missing']"),
        ],
        "en": [
            ("KeyError", "The error raised when indexing a dictionary with a missing key.", "Use `get` or check membership when a key may be absent.", "data['missing']"),
        ],
        "ru": [
            ("KeyError", "Ошибка при чтении отсутствующего ключа словаря через `[]`.", "Используй `get` или проверяй наличие ключа, если он может отсутствовать.", "data['missing']"),
        ],
    },
    "21_21_list_methods": {
        "az": [
            ("Sıralama açarı (key)", "Hər elementdən müqayisə dəyəri çıxarır.", "Qeydləri bütün obyektə görə deyil, seçilmiş sahəyə görə sıralamağa imkan verir.", "sorted(readings, key=lambda row: row[1])"),
            ("Stabil sıralama", "Bərabər açarlı elementlərin ilkin nisbi sırasını qoruyan sıralama.", "Eyni temperaturda daxilolma ardıcıllığı dəyişmədən qalır.", "sorted(readings, key=lambda row: row[1])"),
        ],
        "tr": [
            ("Sıralama anahtarı (key)", "Her öğeden karşılaştırma değerini çıkarır.", "Kayıtları bütün nesne yerine seçilen alana göre sıralamayı sağlar.", "sorted(readings, key=lambda row: row[1])"),
            ("Kararlı sıralama", "Eşit anahtarlı öğelerin ilk göreli sırasını koruyan sıralama.", "Aynı sıcaklıktaki ölçümlerin geliş sırası değişmez.", "sorted(readings, key=lambda row: row[1])"),
        ],
        "en": [
            ("Sort key", "Extracts a comparison value from each item.", "It lets records be ordered by a chosen field rather than by the whole object.", "sorted(readings, key=lambda row: row[1])"),
            ("Stable sort", "A sort that preserves the relative order of items with equal keys.", "Readings at the same temperature keep their arrival order.", "sorted(readings, key=lambda row: row[1])"),
        ],
        "ru": [
            ("Ключ сортировки", "Извлекает значение для сравнения из каждого элемента.", "Позволяет сортировать записи по выбранному полю, а не по объекту целиком.", "sorted(readings, key=lambda row: row[1])"),
            ("Стабильная сортировка", "Сортировка, сохраняющая взаимный порядок элементов с равными ключами.", "Показания с одинаковой температурой остаются в порядке поступления.", "sorted(readings, key=lambda row: row[1])"),
        ],
    },
    "12_12_tuples_sets": {
        "az": [
            ("Hashable dəyər", "Hash-i dəyişməyən və set üzvü və ya lüğət açarı ola bilən dəyər.", "Dəyişməz hash set-in elementi sonradan etibarlı tanımasına imkan verir.", "\"temp\""),
            ("Set fərqi", "Solda olub sağda olmayan elementləri seçir.", "Gözlənilən və alınan sensor etiketlərində fərqli dəyərləri tapır.", "expected - received"),
        ],
        "tr": [
            ("Hashable değer", "Hash değeri değişmeyen ve küme öğesi veya sözlük anahtarı olabilen değer.", "Kararlı hash, kümenin öğeyi daha sonra bulmasını sağlar.", "\"temp\""),
            ("Küme farkı", "Solda bulunup sağda bulunmayan öğeleri seçer.", "Beklenen ve alınan sensör etiketleri arasındaki farkı bulur.", "expected - received"),
        ],
        "en": [
            ("Hashable value", "A value with a stable hash that can be a set member or dictionary key.", "A stable hash lets the collection find the value reliably.", "\"temp\""),
            ("Set difference", "Selects items present in the left set but not the right.", "It finds labels that differ between expected and received readings.", "expected - received"),
        ],
        "ru": [
            ("Хешируемое значение", "Значение со стабильным хешем, пригодное для множества или ключа словаря.", "Стабильный хеш позволяет коллекции надёжно находить элемент.", "\"temp\""),
            ("Разность множеств", "Выбирает элементы левого множества, отсутствующие в правом.", "Помогает найти различия между ожидаемыми и полученными метками.", "expected - received"),
        ],
    },
}


def text(value, **extra):
    return {"type": "text", "text": value, **extra}


def write_lesson(stem, locale, content):
    code_lang = "python"
    spans = [
        {"type": "detail", "title": {"az": "Səhnə", "tr": "Sahne", "en": "Scenario", "ru": "Ситуация"}[locale], "text": content["scene"]},
        {"type": "detail", "title": {"az": "Düşüncə modeli", "tr": "Zihinsel model", "en": "Mental model", "ru": "Модель"}[locale], "text": content["model"]},
        {"type": "diagram", "id": f"vitrine_python_{stem}", "caption": content["diagram"], "alt": content["diagram"]},
        text({"az": "Mərhələ 1 · Əvvəlcə sadə həll\n", "tr": "Aşama 1 · Önce basit çözüm\n", "en": "Step 1 · Start with the direct approach\n", "ru": "Этап 1 · Сначала простой вариант\n"}[locale], bold=True),
        text(content["step1"] + "\n\n"),
        {"type": "code", "language": code_lang, "code": content["code1"], "showCopyButton": True},
        text({"az": "Nəticə\n", "tr": "Sonuç\n", "en": "Result\n", "ru": "Результат\n"}[locale], bold=True),
        {"type": "code", "language": "text", "code": content["out1"], "showCopyButton": False},
        text({"az": "Mərhələ 2 · Ssenarini genişləndir\n", "tr": "Aşama 2 · Senaryoyu geliştir\n", "en": "Step 2 · Refine the solution\n", "ru": "Этап 2 · Развиваем решение\n"}[locale], bold=True),
        text(content["step2"] + "\n\n"),
        {"type": "code", "language": code_lang, "code": content["code2"], "showCopyButton": True},
        text({"az": "Nəticə\n", "tr": "Sonuç\n", "en": "Result\n", "ru": "Результат\n"}[locale], bold=True),
        {"type": "code", "language": "text", "code": content["out2"], "showCopyButton": False},
        {"type": "warning", "title": {"az": "Kənar hal və yayğın səhv", "tr": "Sınır durumu ve yaygın hata", "en": "Edge case and common mistake", "ru": "Крайний случай и частая ошибка"}[locale], "text": content["edge"]},
        {"type": "tip", "title": {"az": "Sən yoxla", "tr": "Şimdi sen dene", "en": "Your turn", "ru": "Попробуй сам"}[locale], "text": content["activity"]},
        text({"az": "Yadda saxla\n", "tr": "Uygulanabilir kurallar\n", "en": "Rules to keep\n", "ru": "Практические правила\n"}[locale], bold=True),
        text("\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n\n"),
        text(content["terms_heading"] + "\n", bold=True),
        text(content["terms_text"] + "\n"),
    ]
    path = ROOT / "courses" / "python" / locale / "topics" / f"{stem}.json"
    old = json.loads(path.read_text(encoding="utf-8"))
    old.update({
        "title": content["title"],
        "difficulty": "medium",
        "sources": SOURCES,
        "spans": spans,
        "requires_visual": True,
        "visual_description": content["diagram"],
        "estimatedMinutes": 12,
    })
    first_use = {
        "11_11_lists": ["python-list-slice", "python-shallow-copy"],
        "13_13_dictionaries": ["python-keyerror"],
        "21_21_list_methods": ["python-sort-key", "python-stable-sort"],
        "12_12_tuples_sets": ["python-hashable-value", "python-set-difference"],
    }
    old["firstUseTerms"] = first_use[stem]
    path.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    index_path = ROOT / "courses" / "python" / locale / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))

    def update_topics(items):
        for item in items:
            if item.get("file") == f"courses/python/{locale}/topics/{stem}.json":
                item["title"] = content["title"]
                item["sources"] = SOURCES
            update_topics(item.get("topics", []))
            update_topics(item.get("categories", []))

    update_topics(index.get("categories", []))
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_glossary(stem, locale):
    path = ROOT / "courses" / "python" / locale / "dictionary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if stem == "13_13_dictionaries":
        prior_hashable_term = {
            "az": "Hashable açar",
            "tr": "Hashable anahtar",
            "en": "Hashable key",
            "ru": "Хешируемый ключ",
        }[locale].casefold()
        for section in data.get("sections", []):
            section["entries"] = [
                entry for entry in section.get("entries", [])
                if entry.get("term", "").casefold() != prior_hashable_term
            ]
    entries = [entry for section in data.get("sections", []) for entry in section.get("entries", [])]
    known = {entry.get("term", "").casefold() for entry in entries}
    section = next((item for item in data.get("sections", []) if item.get("id") == "course-glossary"), data["sections"][0])
    for term, short, detail, example in GLOSSARY[stem][locale]:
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


def main():
    for stem, locales in CONTENT.items():
        for locale in LOCALES:
            write_lesson(stem, locale, locales[locale])
            update_glossary(stem, locale)
    print("Rewrote Python collection lessons in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
