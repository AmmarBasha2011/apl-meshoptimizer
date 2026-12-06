"""مولّد تلقائياً — مكتبة meshoptimizer لـ APL.

مكتبة meshoptimizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meshoptimizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MESHOPTIMIZER_FUNCS = {
    "ميشوبتيميزير_ديكودير_ديكود_صفّي_كوات": "meshoptimizer.decoder.decode_filter_quat",
    "ميشوبتيميزير_ديكودير_ديكود_صفّي_وكت": "meshoptimizer.decoder.decode_filter_oct",
    "ميشوبتيميزير_ديكودير_ديكود_صفّي_يكسب": "meshoptimizer.decoder.decode_filter_exp",
    "ميشوبتيميزير_ديكودير_ديكود_فهرس_بوفير": "meshoptimizer.decoder.decode_index_buffer",
    "ميشوبتيميزير_ديكودير_ديكود_فهرس_تسلسل": "meshoptimizer.decoder.decode_index_sequence",
    "ميشوبتيميزير_ديكودير_ديكود_فهرس_فيرسيون": "meshoptimizer.decoder.decode_index_version",
    "ميشوبتيميزير_ديكودير_ديكود_فيرتيكس_بوفير": "meshoptimizer.decoder.decode_vertex_buffer",
    "ميشوبتيميزير_ديكودير_ديكود_فيرتيكس_فيرسيون": "meshoptimizer.decoder.decode_vertex_version",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي": "meshoptimizer.simplifier.simplify",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_بوينتس": "meshoptimizer.simplifier.simplify_points",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_سكال": "meshoptimizer.simplifier.simplify_scale",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_سلوبي": "meshoptimizer.simplifier.simplify_sloppy",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_ويث_اتريبوتيس": "meshoptimizer.simplifier.simplify_with_attributes",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس": "meshoptimizer.limits.MeshoptLimits",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_فاليدات_فهرس_بارامس": "meshoptimizer.limits.MeshoptLimits.validate_index_params",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_فاليدات_فيرتيكس_بارامس": "meshoptimizer.limits.MeshoptLimits.validate_vertex_params",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة": "meshoptimizer.optimizer.optimize_vertex_cache",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة_الأول_دخولاً": "meshoptimizer.optimizer.optimize_vertex_cache_fifo",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_ذاكرة_مؤقتة_ستريب": "meshoptimizer.optimizer.optimize_vertex_cache_strip",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_فيتش": "meshoptimizer.optimizer.optimize_vertex_fetch",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_فيرتيكس_فيتش_ريماب": "meshoptimizer.optimizer.optimize_vertex_fetch_remap",
    "ميشوبتيميزير_وبتيميزير_وبتيميز_وفيردراو": "meshoptimizer.optimizer.optimize_overdraw",
    "ميشوبتيميزير_وتيلس_جينيرات_فيرتيكس_ريماب": "meshoptimizer.utils.generate_vertex_remap",
    "ميشوبتيميزير_وتيلس_ريماب_فهرس_بوفير": "meshoptimizer.utils.remap_index_buffer",
    "ميشوبتيميزير_وتيلس_ريماب_فيرتيكس_بوفير": "meshoptimizer.utils.remap_vertex_buffer",
    "ميشوبتيميزير_ينكودير_ينكود_فهرس_بوفير": "meshoptimizer.encoder.encode_index_buffer",
    "ميشوبتيميزير_ينكودير_ينكود_فهرس_تسلسل": "meshoptimizer.encoder.encode_index_sequence",
    "ميشوبتيميزير_ينكودير_ينكود_فهرس_فيرسيون": "meshoptimizer.encoder.encode_index_version",
    "ميشوبتيميزير_ينكودير_ينكود_فيرتيكس_بوفير": "meshoptimizer.encoder.encode_vertex_buffer",
    "ميشوبتيميزير_ينكودير_ينكود_فيرتيكس_فيرسيون": "meshoptimizer.encoder.encode_vertex_version",
}

MESHOPTIMIZER_CONSTS = {
    "ميشوبتيميزير_سيمبليفي_ERROR_ابسولوت": "meshoptimizer.SIMPLIFY_ERROR_ABSOLUTE",
    "ميشوبتيميزير_سيمبليفي_LOCK_بوردير": "meshoptimizer.SIMPLIFY_LOCK_BORDER",
    "ميشوبتيميزير_سيمبليفي_PRUNE": "meshoptimizer.SIMPLIFY_PRUNE",
    "ميشوبتيميزير_سيمبليفي_سبارس": "meshoptimizer.SIMPLIFY_SPARSE",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_ERROR_ابسولوت": "meshoptimizer.simplifier.SIMPLIFY_ERROR_ABSOLUTE",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_LOCK_بوردير": "meshoptimizer.simplifier.SIMPLIFY_LOCK_BORDER",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_PRUNE": "meshoptimizer.simplifier.SIMPLIFY_PRUNE",
    "ميشوبتيميزير_سيمبليفير_سيمبليفي_سبارس": "meshoptimizer.simplifier.SIMPLIFY_SPARSE",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_INDEX_COUNT": "meshoptimizer.limits.MeshoptLimits.MAX_INDEX_COUNT",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_TOTAL_BYTES": "meshoptimizer.limits.MeshoptLimits.MAX_TOTAL_BYTES",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_فيرتيكس_COUNT": "meshoptimizer.limits.MeshoptLimits.MAX_VERTEX_COUNT",
    "ميشوبتيميزير_ليميتس_ميشوبت_ليميتس_MAX_فيرتيكس_SIZE": "meshoptimizer.limits.MeshoptLimits.MAX_VERTEX_SIZE",
}

IMPORT_MODULES = ['meshoptimizer', 'meshoptimizer.decoder', 'meshoptimizer.encoder', 'meshoptimizer.limits', 'meshoptimizer.optimizer', 'meshoptimizer.simplifier', 'meshoptimizer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:meshoptimizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MESHOPTIMIZER_HELP = [
    "# meshoptimizer - مكتبة meshoptimizer للغة APL",
]

_MESHOPTIMIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meshoptimizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MESHOPTIMIZER_CONSTS:
        return MESHOPTIMIZER_CONSTS[word]
    if word in MESHOPTIMIZER_FUNCS:
        return MESHOPTIMIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MESHOPTIMIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MESHOPTIMIZER_TOKEN.sub(_meshoptimizer_replace, text)
