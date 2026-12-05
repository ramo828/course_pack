import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
SOURCES = [
    "https://www.postgresql.org/docs/current/tutorial-select.html",
    "https://www.postgresql.org/docs/current/queries.html",
    "https://www.sqlite.org/lang_select.html",
    "https://sqlbolt.com/lesson/select_queries_with_constraints",
]

CONTENT = {
    "en": {
        "title": "SELECT: build a useful result set",
        "scene": "A shop report needs products that are in stock, ordered by price so a staff member can restock or compare them. Returning every column and relying on accidental row order makes the report brittle.",
        "model": "Think of a query as shaping a result set, not changing the table. `FROM` chooses rows to read, `WHERE` filters them, `SELECT` projects the requested columns, and `ORDER BY` orders the final rows. This is a logical explanation, not a promise about the database's physical execution order; the optimizer may choose another plan.",
        "stage1": "Begin with a small projection and an explicit sort. `AS product` renames the output column only; it does not rename the stored column. The name tie-breaker makes equal-price rows deterministic.",
        "query1": "SELECT name AS product, price_cents\nFROM products\nORDER BY price_cents, name;",
        "out1": "Cocoa | 450\nTea | 450\nCoffee | 700",
        "stage2": "Add the inventory condition before sorting. The query now returns only available products, while keeping exact cents as integers avoids introducing floating-point rounding into stored prices.",
        "query2": "SELECT name AS product, price_cents\nFROM products\nWHERE stock > 0\nORDER BY price_cents, name;",
        "out2": "Cocoa | 450\nTea | 450",
        "edge": "`WHERE stock > 0` does not match rows where `stock` is `NULL`: the comparison is unknown, not true. If unknown inventory must be included, state that rule explicitly with `OR stock IS NULL`. A query without `ORDER BY` has no guaranteed row order; an empty match returns zero rows, not an error.",
        "activity": "Predict the second result if Cocoa's stock becomes zero. Then remove `, name` from `ORDER BY`: why should a report not promise which equal-price product appears first?",
        "rules": ["Select only columns the caller needs.", "Treat `AS` as an output label, not a schema change.", "Put row conditions in `WHERE`.", "Use `ORDER BY` whenever presentation order matters; add a tie-breaker.", "Handle `NULL` with `IS NULL`, not `= NULL`."],
        "diagram": "FROM products → WHERE stock > 0 → SELECT requested columns → ORDER BY price, name",
        "terms_heading": "Terms first introduced here",
        "terms": [
            ("Projection", "The choice of columns returned by a query.", "`SELECT name, price_cents` projects two columns instead of returning every field.", "SELECT name, price_cents"),
            ("Result set", "The rows and columns produced by a query.", "The report consumes this shaped output; the source table is unchanged.", "SELECT ... FROM products"),
            ("Column alias", "A temporary output label written with `AS`.", "`product` labels the returned `name` column without renaming the stored field.", "name AS product"),
            ("ORDER BY", "The clause that requests a defined result order.", "Sorting by price and name gives stable display order for tied prices.", "ORDER BY price_cents, name"),
        ],
        "ids": ["sql-projection", "sql-result-set", "sql-column-alias", "sql-order-by"],
    },
    "az": {
        "title": "SELECT: faydalı nəticə toplusu yaratmaq",
        "scene": "Mağaza hesabatında anbarda olan məhsullar qiymətə görə sıralanmalıdır ki, əməkdaş onları müqayisə edə və ya yenidən sifariş verə bilsin. Bütün sütunları qaytarmaq və təsadüfi sətir sırasına güvənmək hesabatı kövrək edir.",
        "model": "Sorğunu cədvəli dəyişdirmək yox, nəticə toplusunu formalaşdırmaq kimi düşün. `FROM` oxunacaq mənbəni seçir, `WHERE` sətirləri süzür, `SELECT` lazım olan sütunları çıxarır, `ORDER BY` isə nəticəni sıralayır. Bu məntiqi izahdır; verilənlər bazasının fiziki icra ardıcıllığına zəmanət deyil.",
        "stage1": "Əvvəl lazım olan sütunları seç və sıralamanı açıq yaz. `AS product` yalnız nəticə sütununun adını dəyişir, cədvəldəki sütunu yox. Eyni qiymətdə məhsul adına görə əlavə sıralama sabit nəticə verir.",
        "query1": "SELECT name AS product, price_cents\nFROM products\nORDER BY price_cents, name;",
        "out1": "Cocoa | 450\nTea | 450\nCoffee | 700",
        "stage2": "İndi sıralamadan əvvəl anbar şərtini əlavə et. Sorğu yalnız mövcud məhsulları qaytarır; qəpikləri tam ədəd saxlamaq qiymət hesablamasında həqiqi ədəd yuvarlaqlaşdırmasını önləyir.",
        "query2": "SELECT name AS product, price_cents\nFROM products\nWHERE stock > 0\nORDER BY price_cents, name;",
        "out2": "Cocoa | 450\nTea | 450",
        "edge": "`WHERE stock > 0` `stock` dəyəri `NULL` olan sətirləri uyğun saymır: müqayisənin nəticəsi doğru yox, naməlumdur. Naməlum ehtiyat da daxil edilməlidirsə, bunu `OR stock IS NULL` ilə açıq yaz. `ORDER BY` olmayan sorğuda sətir sırası təmin edilmir; uyğun sətir yoxdursa xəta yox, boş nəticə alınır.",
        "activity": "Cocoa ehtiyatını sıfır etsən ikinci nəticə necə dəyişər? Sonra `ORDER BY` hissəsindən `, name`-i sil: eyni qiymətli məhsullardan hansının əvvəl gələcəyinə niyə zəmanət verməməliyik?",
        "rules": ["Yalnız lazım olan sütunları seç.", "`AS` nəticə etiketidir, sxem dəyişikliyi deyil.", "Sətir şərtini `WHERE`-də yaz.", "Göstərmə sırası vacibdirsə `ORDER BY` və bərabərlik üçün əlavə açar istifadə et.", "`NULL` üçün `= NULL` yox, `IS NULL` yaz."],
        "diagram": "FROM products → WHERE stock > 0 → SELECT sütunları seç → ORDER BY price, name",
        "terms_heading": "İlk dəfə keçən anlayışlar",
        "terms": [
            ("Proyeksiya", "Sorğunun qaytardığı sütunların seçilməsidir.", "`SELECT name, price_cents` bütün sahələr əvəzinə iki sütun çıxarır.", "SELECT name, price_cents"),
            ("Nəticə toplusu", "Sorğunun yaratdığı sətir və sütunlardır.", "Hesabat bu formalaşdırılmış nəticəni istifadə edir; mənbə cədvəl dəyişmir.", "SELECT ... FROM products"),
            ("Sütun ləqəbi", "`AS` ilə verilən müvəqqəti nəticə adıdır.", "`product` saxlanmış sütunu dəyişmədən `name` nəticəsini adlandırır.", "name AS product"),
            ("ORDER BY", "Nəticənin müəyyən ardıcıllıqla qaytarılmasını istəyən hissədir.", "Qiymət və ad üzrə sıralama bərabər qiymətləri sabit göstərir.", "ORDER BY price_cents, name"),
        ],
        "ids": ["sql-projection", "sql-result-set", "sql-column-alias", "sql-order-by"],
    },
    "tr": {
        "title": "SELECT: işe yarar bir sonuç kümesi oluşturma",
        "scene": "Mağaza raporunda stokta bulunan ürünler fiyata göre sıralanmalı; böylece çalışan karşılaştırma yapabilir veya sipariş verebilir. Tüm sütunları döndürmek ve tesadüfi satır sırasına güvenmek raporu kırılganlaştırır.",
        "model": "Sorguyu tabloyu değiştirmek değil, sonuç kümesini biçimlendirmek olarak düşün. `FROM` okunacak kaynağı seçer, `WHERE` satırları filtreler, `SELECT` istenen sütunları projekte eder, `ORDER BY` sonucu sıralar. Bu mantıksal açıklamadır; veritabanının fiziksel çalışma sırası için garanti değildir.",
        "stage1": "Önce gereken sütunları seç ve sıralamayı açıkça belirt. `AS product` yalnızca sonuç sütununun adını değiştirir, tabloda saklanan sütunu değil. Eşit fiyatlarda adla ikinci sıralama kararlı bir görüntüleme sağlar.",
        "query1": "SELECT name AS product, price_cents\nFROM products\nORDER BY price_cents, name;",
        "out1": "Cocoa | 450\nTea | 450\nCoffee | 700",
        "stage2": "Şimdi sıralamadan önce stok koşulunu ekle. Sorgu yalnızca mevcut ürünleri döndürür; kuruşları tamsayı saklamak fiyatlarda kayan nokta yuvarlamasını önler.",
        "query2": "SELECT name AS product, price_cents\nFROM products\nWHERE stock > 0\nORDER BY price_cents, name;",
        "out2": "Cocoa | 450\nTea | 450",
        "edge": "`WHERE stock > 0`, `stock` değeri `NULL` olan satırları eşleştirmez; karşılaştırmanın sonucu doğru değil, bilinmeyendir. Bilinmeyen stok da alınacaksa kuralı `OR stock IS NULL` ile açıkça yaz. `ORDER BY` yoksa satır sırası garanti edilmez; eşleşme yoksa hata değil boş sonuç kümesi döner.",
        "activity": "Cocoa stoğunu sıfırlarsan ikinci sonuç nasıl değişir? Ardından `ORDER BY` içinden `, name` bölümünü çıkar: eşit fiyatlı ürünlerden hangisinin önce geleceği neden garanti değildir?",
        "rules": ["Yalnızca gereken sütunları seç.", "`AS` sonuç etiketidir, şema değişikliği değildir.", "Satır koşullarını `WHERE` bölümüne yaz.", "Görüntüleme sırası gerekiyorsa `ORDER BY` ve eşitlik için ek anahtar kullan.", "`NULL` için `= NULL` değil `IS NULL` kullan."],
        "diagram": "FROM products → WHERE stock > 0 → SELECT istenen sütunlar → ORDER BY price, name",
        "terms_heading": "İlk kez geçen kavramlar",
        "terms": [
            ("Projeksiyon", "Sorgunun döndüreceği sütunların seçimidir.", "`SELECT name, price_cents` tüm alanlar yerine iki sütun projekte eder.", "SELECT name, price_cents"),
            ("Sonuç kümesi", "Sorgunun ürettiği satır ve sütunlardır.", "Rapor bu biçimlenmiş çıktıyı kullanır; kaynak tablo değişmez.", "SELECT ... FROM products"),
            ("Sütun takma adı", "`AS` ile verilen geçici sonuç etiketidir.", "`product`, saklanan sütunu değiştirmeden `name` çıktısını adlandırır.", "name AS product"),
            ("ORDER BY", "Sonuçların tanımlı bir sırada dönmesini isteyen bölümdür.", "Fiyat ve ada göre sıralama, eşit fiyatları kararlı gösterir.", "ORDER BY price_cents, name"),
        ],
        "ids": ["sql-projection", "sql-result-set", "sql-column-alias", "sql-order-by"],
    },
    "ru": {
        "title": "SELECT: формирование полезного набора результатов",
        "scene": "Отчёту магазина нужны товары в наличии, отсортированные по цене для сравнения и повторного заказа. Возврат всех столбцов и надежда на случайный порядок строк делают отчёт ненадёжным.",
        "model": "Думай о запросе как о формировании набора результатов, а не изменении таблицы. `FROM` выбирает источник, `WHERE` фильтрует строки, `SELECT` оставляет нужные столбцы, `ORDER BY` упорядочивает итог. Это логический порядок объяснения, а не обещание физического порядка выполнения: оптимизатор может выбрать другой план.",
        "stage1": "Сначала выбери нужные столбцы и явно задай сортировку. `AS product` меняет только имя столбца в результате, а не имя в таблице. Дополнительная сортировка по имени упорядочивает товары с одинаковой ценой.",
        "query1": "SELECT name AS product, price_cents\nFROM products\nORDER BY price_cents, name;",
        "out1": "Cocoa | 450\nTea | 450\nCoffee | 700",
        "stage2": "Теперь добавь условие наличия до сортировки. Запрос вернёт только доступные товары; целое число копеек позволяет не вносить округление с плавающей точкой в хранимую цену.",
        "query2": "SELECT name AS product, price_cents\nFROM products\nWHERE stock > 0\nORDER BY price_cents, name;",
        "out2": "Cocoa | 450\nTea | 450",
        "edge": "`WHERE stock > 0` не выбирает строки, где `stock` равен `NULL`: результат сравнения неизвестен, а не истинен. Если неизвестный остаток нужно включать, явно добавь `OR stock IS NULL`. Без `ORDER BY` порядок строк не гарантирован; отсутствие совпадений возвращает пустой результат, а не ошибку.",
        "activity": "Как изменится второй результат, если остаток Cocoa станет нулевым? Затем убери `, name` из `ORDER BY`: почему нельзя гарантировать порядок товаров с одинаковой ценой?",
        "rules": ["Выбирай только нужные столбцы.", "`AS` задаёт метку результата, а не меняет схему.", "Условия для строк помещай в `WHERE`.", "Если важен порядок, используй `ORDER BY` и добавь критерий для равенства.", "Для `NULL` используй `IS NULL`, а не `= NULL`."],
        "diagram": "FROM products → WHERE stock > 0 → SELECT нужные столбцы → ORDER BY price, name",
        "terms_heading": "Новые термины",
        "terms": [
            ("Проекция", "Выбор столбцов, которые вернёт запрос.", "`SELECT name, price_cents` выбирает два столбца, а не все поля.", "SELECT name, price_cents"),
            ("Набор результатов", "Строки и столбцы, созданные запросом.", "Отчёт использует сформированный результат, исходная таблица не меняется.", "SELECT ... FROM products"),
            ("Псевдоним столбца", "Временная метка столбца результата, заданная через `AS`.", "`product` переименовывает вывод `name`, не меняя поле таблицы.", "name AS product"),
            ("ORDER BY", "Часть запроса, задающая порядок результата.", "Сортировка по цене и имени стабильно упорядочивает одинаковые цены.", "ORDER BY price_cents, name"),
        ],
        "ids": ["sql-projection", "sql-result-set", "sql-column-alias", "sql-order-by"],
    },
}

TITLE_LABELS = {
    "en": ("Scenario", "Mental model", "Stage 1 · Project and order", "Stage 2 · Filter before ordering", "Edge case and common mistake", "Your turn", "Practical rules"),
    "az": ("Səhnə", "Düşüncə modeli", "Mərhələ 1 · Sütunları seç və sırala", "Mərhələ 2 · Sıralamadan əvvəl süz", "Kənar hal və yayğın səhv", "Sən yoxla", "Praktik qaydalar"),
    "tr": ("Sahne", "Zihinsel model", "Aşama 1 · Sütunları seç ve sırala", "Aşama 2 · Sıralamadan önce filtrele", "Sınır durumu ve yaygın hata", "Şimdi sen dene", "Uygulanabilir kurallar"),
    "ru": ("Сценарий", "Модель", "Этап 1 · Выбери столбцы и порядок", "Этап 2 · Фильтруй до сортировки", "Крайний случай и частая ошибка", "Попробуй сам", "Практические правила"),
}


def main():
    for locale in LOCALES:
        content = CONTENT[locale]
        scene, model, stage1, stage2, warning, activity, rules_heading = TITLE_LABELS[locale]
        example_label = {"az": "Nümunə", "tr": "Örnek", "en": "Example", "ru": "Пример"}[locale]
        lesson_path = ROOT / "courses" / "sql" / locale / "topics" / "010_sql_select.json"
        lesson = json.loads(lesson_path.read_text(encoding="utf-8"))
        lesson.update({
            "title": content["title"],
            "sources": SOURCES,
            "firstUseTerms": content["ids"],
            "requires_visual": True,
            "visual_description": content["diagram"],
            "estimatedMinutes": 12,
            "spans": [
                {"type": "detail", "title": scene, "text": content["scene"]},
                {"type": "detail", "title": model, "text": content["model"]},
                {"type": "diagram", "id": "vitrine_sql_select", "caption": content["diagram"], "alt": content["diagram"]},
                {"type": "text", "text": stage1 + "\n", "bold": True},
                {"type": "text", "text": content["stage1"] + "\n\n"},
                {"type": "code", "language": "sql", "code": content["query1"], "showCopyButton": True},
                {"type": "code", "language": "text", "code": content["out1"], "showCopyButton": False},
                {"type": "text", "text": stage2 + "\n", "bold": True},
                {"type": "text", "text": content["stage2"] + "\n\n"},
                {"type": "code", "language": "sql", "code": content["query2"], "showCopyButton": True},
                {"type": "code", "language": "text", "code": content["out2"], "showCopyButton": False},
                {"type": "warning", "title": warning, "text": content["edge"]},
                {"type": "tip", "title": activity, "text": content["activity"]},
                {"type": "text", "text": rules_heading + "\n", "bold": True},
                {"type": "text", "text": "\n".join(f"{i}. {rule}" for i, rule in enumerate(content["rules"], 1)) + "\n\n"},
                {"type": "text", "text": content["terms_heading"] + "\n", "bold": True},
                {"type": "text", "text": "\n".join(f"`{term}` — {short} {detail} {example_label}: `{example}`." for term, short, detail, example in content["terms"]) + "\n"},
            ],
        })
        lesson_path.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        index_path = ROOT / "courses" / "sql" / locale / "index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))
        def update(nodes):
            for node in nodes:
                if node.get("file") == f"courses/sql/{locale}/topics/010_sql_select.json":
                    node["title"] = content["title"]
                update(node.get("topics", []))
                update(node.get("categories", []))
        update(index.get("categories", []))
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        dictionary_path = ROOT / "courses" / "sql" / locale / "dictionary.json"
        dictionary = json.loads(dictionary_path.read_text(encoding="utf-8"))
        entries = [entry for section in dictionary.get("sections", []) for entry in section.get("entries", [])]
        section = next((item for item in dictionary["sections"] if item.get("id") == "course-glossary"), dictionary["sections"][0])
        for term, short, detail, example in content["terms"]:
            entry = next((item for item in entries if item.get("term", "").casefold() == term.casefold()), None)
            if entry is None:
                entry = {"term": term, "kind": "technical term"}
                section.setdefault("entries", []).append(entry)
                entries.append(entry)
            entry.update({"short": short, "detail": detail, "example": example})
        dictionary_path.write_text(json.dumps(dictionary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Rewrote SQL SELECT lesson in AZ/TR/EN/RU.")


if __name__ == "__main__":
    main()
