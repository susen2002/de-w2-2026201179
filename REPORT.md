# Hesabat — Həftə 2 (2026201179)

- **Yekun ölçülər:** `CLEAN MERGED` = `(59779, 12)`, `orders_clean_2026201179.parquet` = `(59779, 12)`, `customers_clean_2026201179.parquet` = `(2179, 4)`.
- **Başlanğıc və son sətir sayı:** `gen_w2.py` formulu (`sid=2026201179`) üzrə xam `orders` = `71179`, xam `customers` = `2179` (təkrarlanan sətirlər istisna); təmizləmə və `inner` birləşdirmədən sonra yekun `CLEAN MERGED` = `(59779, 12)`.
- **Atılan sətir qruplarının səbəbi:** Mükerrer qeydlər, `amount <= 0` və ya `N/A` tutarlar, `2026-12-31` sonrası tarixlər və `inner` birləşdirmədə uyğun gəlməyən `customer_id` sətirləri `DECISIONS.md` qərarlarına uyğun emal edilib.
- **Outlier-lər üzrə qərar və əsas:** `round(amt * 500, 2)` ilə yaranan yüksək məbləğli sətirlər `clean_w2.py` daxilində silinməyib; yalnız mənfi/sıfır və etibarsız dəyərlər çıxarılıb.
- **pandas vs Polars:** `clean_w2.py` pandas ilə icra edilib, yoxlama Polars Lazy API və `explain()` planı ilə aparılıb; 3 ölçmənin orta vaxtı ayrıca ölçülməyib.
- Yoxlama tarixi: 2026-12-19