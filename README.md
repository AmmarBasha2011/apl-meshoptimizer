Last updated: 2026-12-06

# مكتبة meshoptimizer للغة APL

مكتبة meshoptimizer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `meshoptimizer`.

## التثبيت

```
عمار مكتبة تحميل meshoptimizer
```

أو من داخل مشروعك:

```apl
استورد meshoptimizer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `meshoptimizer`، فلازم تكون متسطبة:

```
pip install meshoptimizer
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 30، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميشوبتيميزير_ديكودير_ديكود_صفّي_كوات` | `meshoptimizer.decoder.decode_filter_quat` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_صفّي_وكت` | `meshoptimizer.decoder.decode_filter_oct` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_صفّي_يكسب` | `meshoptimizer.decoder.decode_filter_exp` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_فهرس_بوفير` | `meshoptimizer.decoder.decode_index_buffer` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_فهرس_تسلسل` | `meshoptimizer.decoder.decode_index_sequence` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_فهرس_فيرسيون` | `meshoptimizer.decoder.decode_index_version` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_فيرتيكس_بوفير` | `meshoptimizer.decoder.decode_vertex_buffer` | دالة |
| `ميشوبتيميزير_ديكودير_ديكود_فيرتيكس_فيرسيون` | `meshoptimizer.decoder.decode_vertex_version` | دالة |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي` | `meshoptimizer.simplifier.simplify` | دالة |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_بوينتس` | `meshoptimizer.simplifier.simplify_points` | دالة |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_سكال` | `meshoptimizer.simplifier.simplify_scale` | دالة |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_سلوبي` | `meshoptimizer.simplifier.simplify_sloppy` | دالة |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_ويث_اتريبوتيس` | `meshoptimizer.simplifier.simplify_with_attributes` | دالة |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس` | `meshoptimizer.limits.MeshoptLimits` | دالة |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_فاليدات_فهرس_بارامس` | `meshoptimizer.limits.MeshoptLimits.validate_index_params` | دالة |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_فاليدات_فيرتيكس_بارامس` | `meshoptimizer.limits.MeshoptLimits.validate_vertex_params` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة` | `meshoptimizer.optimizer.optimize_vertex_cache` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة_الأول_دخولاً` | `meshoptimizer.optimizer.optimize_vertex_cache_fifo` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة_ستريب` | `meshoptimizer.optimizer.optimize_vertex_cache_strip` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_فيتش` | `meshoptimizer.optimizer.optimize_vertex_fetch` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_فيتش_ريماب` | `meshoptimizer.optimizer.optimize_vertex_fetch_remap` | دالة |
| `ميشوبتيميزير_وبتيميزير_وبتيميز_وفيردراو` | `meshoptimizer.optimizer.optimize_overdraw` | دالة |
| `ميشوبتيميزير_وتيلس_جينيرات_فيرتيكس_ريماب` | `meshoptimizer.utils.generate_vertex_remap` | دالة |
| `ميشوبتيميزير_وتيلس_ريماب_فهرس_بوفير` | `meshoptimizer.utils.remap_index_buffer` | دالة |
| `ميشوبتيميزير_وتيلس_ريماب_فيرتيكس_بوفير` | `meshoptimizer.utils.remap_vertex_buffer` | دالة |
| `ميشوبتيميزير_ينكودير_ينكود_فهرس_بوفير` | `meshoptimizer.encoder.encode_index_buffer` | دالة |
| `ميشوبتيميزير_ينكودير_ينكود_فهرس_تسلسل` | `meshoptimizer.encoder.encode_index_sequence` | دالة |
| `ميشوبتيميزير_ينكودير_ينكود_فهرس_فيرسيون` | `meshoptimizer.encoder.encode_index_version` | دالة |
| `ميشوبتيميزير_ينكودير_ينكود_فيرتيكس_بوفير` | `meshoptimizer.encoder.encode_vertex_buffer` | دالة |
| `ميشوبتيميزير_ينكودير_ينكود_فيرتيكس_فيرسيون` | `meshoptimizer.encoder.encode_vertex_version` | دالة |
| `ميشوبتيميزير_سيمبليفي_ERROR_ابسولوت` | `meshoptimizer.SIMPLIFY_ERROR_ABSOLUTE` | ثابت |
| `ميشوبتيميزير_سيمبليفي_LOCK_بوردير` | `meshoptimizer.SIMPLIFY_LOCK_BORDER` | ثابت |
| `ميشوبتيميزير_سيمبليفي_PRUNE` | `meshoptimizer.SIMPLIFY_PRUNE` | ثابت |
| `ميشوبتيميزير_سيمبليفي_سبارس` | `meshoptimizer.SIMPLIFY_SPARSE` | ثابت |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_ERROR_ابسولوت` | `meshoptimizer.simplifier.SIMPLIFY_ERROR_ABSOLUTE` | ثابت |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_LOCK_بوردير` | `meshoptimizer.simplifier.SIMPLIFY_LOCK_BORDER` | ثابت |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_PRUNE` | `meshoptimizer.simplifier.SIMPLIFY_PRUNE` | ثابت |
| `ميشوبتيميزير_سيمبليفير_سيمبليفي_سبارس` | `meshoptimizer.simplifier.SIMPLIFY_SPARSE` | ثابت |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_INDEX_COUNT` | `meshoptimizer.limits.MeshoptLimits.MAX_INDEX_COUNT` | ثابت |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_TOTAL_BYTES` | `meshoptimizer.limits.MeshoptLimits.MAX_TOTAL_BYTES` | ثابت |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_فيرتيكس_COUNT` | `meshoptimizer.limits.MeshoptLimits.MAX_VERTEX_COUNT` | ثابت |
| `ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_فيرتيكس_SIZE` | `meshoptimizer.limits.MeshoptLimits.MAX_VERTEX_SIZE` | ثابت |
