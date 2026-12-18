# Hesabat — Həftə 2 (2026201179)

- **Yekun ölçülər:** `CLEAN MERGED` = `(59779, 12)`, `orders_clean_2026201179.parquet` = `(59779, 12)`, `customers_clean_2026201179.parquet` = `(2179, 4)`.
- **Başlanğıc və son sətir sayı:** Xam `orders` = `[öz sayın]`, `customers` = `[öz sayın]`; təmizləmə və birləşdirmədən sonra yekun nəticə `59779` sətir, `12` sütundur.
- **Atılan sətir qruplarının səbəbi:** Uyğunsuz/natamam qeydlər və `validate` / `indicator` yoxlamasından keçməyən sətirlər `DECISIONS.md` qərarlarına uyğun emal edilib.
- **Outlier-lər üzrə qərar və əsas:** Ekstremal dəyərlər kor-koranə silinməyib; biznes məntiqi və yoxlama qaydasına əsasən saxlanılıb/qeydə alınıb.
- **pandas vs Polars:** Lazy API sorğusu və `explain()` planı yoxlanılıb; 3 ölçmənin orta vaxtı: pandas = `[ms/s]`, Polars = `[ms/s]`.
- Yoxlama tarixi: 2026-12-19