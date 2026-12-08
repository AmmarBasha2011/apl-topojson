"""مولّد تلقائياً — مكتبة topojson لـ APL.

مكتبة topojson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية topojson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOPOJSON_FUNCS = {
    "توبوجسون_كور_اربط_اربط": "topojson.core.join.Join",
    "توبوجسون_كور_اربط_اربط_إلى_سفج": "topojson.core.join.Join.to_svg",
    "توبوجسون_كور_اربط_اربط_إلى_قاموس": "topojson.core.join.Join.to_dict",
    "توبوجسون_كور_توبولوجي_توبولوجي": "topojson.core.topology.Topology",
    "توبوجسون_كور_توبولوجي_توبولوجي_أضف": "topojson.core.topology.Topology.add",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_الت": "topojson.core.topology.Topology.to_alt",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_بولارس": "topojson.core.topology.Topology.to_polars",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_جدف": "topojson.core.topology.Topology.to_gdf",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_جسون": "topojson.core.topology.Topology.to_json",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_جيوجسون": "topojson.core.topology.Topology.to_geojson",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_سفج": "topojson.core.topology.Topology.to_svg",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_قاموس": "topojson.core.topology.Topology.to_dict",
    "توبوجسون_كور_توبولوجي_توبولوجي_إلى_ويدجيت": "topojson.core.topology.Topology.to_widget",
    "توبوجسون_كور_توبولوجي_توبولوجي_احذف": "topojson.core.topology.Topology.remove",
    "توبوجسون_كور_توبولوجي_توبولوجي_اقرأ_جسون": "topojson.core.topology.Topology.read_json",
    "توبوجسون_كور_توبولوجي_توبولوجي_تزامن": "topojson.core.topology.Topology.sync",
    "توبوجسون_كور_توبولوجي_توبولوجي_توبوسيمبليفي": "topojson.core.topology.Topology.toposimplify",
    "توبوجسون_كور_توبولوجي_توبولوجي_توبوكوانتيز": "topojson.core.topology.Topology.topoquantize",
    "توبوجسون_كور_ديدوب_ديدوب": "topojson.core.dedup.Dedup",
    "توبوجسون_كور_ديدوب_ديدوب_إلى_سفج": "topojson.core.dedup.Dedup.to_svg",
    "توبوجسون_كور_ديدوب_ديدوب_إلى_قاموس": "topojson.core.dedup.Dedup.to_dict",
    "توبوجسون_كور_كوت_كوت": "topojson.core.cut.Cut",
    "توبوجسون_كور_كوت_كوت_إلى_سفج": "topojson.core.cut.Cut.to_svg",
    "توبوجسون_كور_كوت_كوت_إلى_قاموس": "topojson.core.cut.Cut.to_dict",
    "توبوجسون_كور_هاشماب_هاشماب": "topojson.core.hashmap.Hashmap",
    "توبوجسون_كور_هاشماب_هاشماب_إلى_الت": "topojson.core.hashmap.Hashmap.to_alt",
    "توبوجسون_كور_هاشماب_هاشماب_إلى_جسون": "topojson.core.hashmap.Hashmap.to_json",
    "توبوجسون_كور_هاشماب_هاشماب_إلى_سفج": "topojson.core.hashmap.Hashmap.to_svg",
    "توبوجسون_كور_هاشماب_هاشماب_إلى_قاموس": "topojson.core.hashmap.Hashmap.to_dict",
    "توبوجسون_كور_يكستراكت_يكستراكت": "topojson.core.extract.Extract",
    "توبوجسون_كور_يكستراكت_يكستراكت_إلى_سفج": "topojson.core.extract.Extract.to_svg",
    "توبوجسون_كور_يكستراكت_يكستراكت_إلى_قاموس": "topojson.core.extract.Extract.to_dict",
    "توبوجسون_كور_ينكريمينتال_أسقط_كولابسيد_رينجس": "topojson.core.incremental.drop_collapsed_rings",
    "توبوجسون_كور_ينكريمينتال_أضف_فيتوريس": "topojson.core.incremental.add_features",
    "توبوجسون_كور_ينكريمينتال_احذف_فيتوريس": "topojson.core.incremental.remove_features",
    "توبوجسون_كور_ينكريمينتال_ديكود": "topojson.core.incremental.decode",
    "توبوجسون_كور_ينكريمينتال_رينج_ستارتس": "topojson.core.incremental.ring_starts",
    "توبوجسون_كور_ينكريمينتال_ينكود": "topojson.core.incremental.encode",
    "توبوجسون_وبس_أدرج_كوردس_ين_سطر": "topojson.ops.insert_coords_in_line",
    "توبوجسون_وبس_احذف_سبيكيس": "topojson.ops.remove_spikes",
    "توبوجسون_وبس_احذف_كولينير_بوينتس": "topojson.ops.remove_collinear_points",
    "توبوجسون_وبس_ارك_اريس": "topojson.ops.arc_areas",
    "توبوجسون_وبس_ارك_كورديناتيس": "topojson.ops.arc_coordinates",
    "توبوجسون_وبس_اسفويد": "topojson.ops.asvoid",
    "توبوجسون_وبس_باوندس": "topojson.ops.bounds",
    "توبوجسون_وبس_بروبيرتيس_فوريجن": "topojson.ops.properties_foreign",
    "توبوجسون_وبس_بروبيرتيس_ليفيل": "topojson.ops.properties_level",
    "توبوجسون_وبس_بريتيفي": "topojson.ops.prettify",
    "توبوجسون_وبس_جد_دوبليكاتيس": "topojson.ops.find_duplicates",
    "توبوجسون_وبس_جلب_مطابقات": "topojson.ops.get_matches",
    "توبوجسون_وبس_دب_ويغتس": "topojson.ops.dp_weights",
    "توبوجسون_وبس_ديكوانتيز": "topojson.ops.dequantize",
    "توبوجسون_وبس_راوند_كورديناتيس": "topojson.ops.round_coordinates",
    "توبوجسون_وبس_ريستور_كولابسيد_رينجس": "topojson.ops.restore_collapsed_rings",
    "توبوجسون_وبس_سترتري_كويري_جيومس": "topojson.ops.strtree_query_geoms",
    "توبوجسون_وبس_سترتري_كويري_فهرس": "topojson.ops.strtree_query_index",
    "توبوجسون_وبس_سيجنيد_اري": "topojson.ops.signed_area",
    "توبوجسون_وبس_سيليكت_فريد": "topojson.ops.select_unique",
    "توبوجسون_وبس_سيليكت_فريد_كومبس": "topojson.ops.select_unique_combs",
    "توبوجسون_وبس_سيمبليفي": "topojson.ops.simplify",
    "توبوجسون_وبس_سيمبليفي_كوفيراج": "topojson.ops.simplify_coverage",
    "توبوجسون_وبس_سيمبليفي_كيب": "topojson.ops.simplify_keep",
    "توبوجسون_وبس_شاريد_مسار_نهاية": "topojson.ops.shared_path_ends",
    "توبوجسون_وبس_شاريد_مسار_نهاية_عند_جريد": "topojson.ops.shared_path_ends_on_grid",
    "توبوجسون_وبس_طبّق_قيم": "topojson.ops.map_values",
    "توبوجسون_وبس_فاست_قسّم": "topojson.ops.fast_split",
    "توبوجسون_وبس_فاليدات_ترانسفورم": "topojson.ops.validate_transform",
    "توبوجسون_وبس_فرق_ديكودينج": "topojson.ops.delta_decoding",
    "توبوجسون_وبس_فرق_ينكودينج": "topojson.ops.delta_encoding",
    "توبوجسون_وبس_كارت": "topojson.ops.cart",
    "توبوجسون_وبس_كوانتيز": "topojson.ops.quantize",
    "توبوجسون_وبس_كوت_أسطر_عند_جريد": "topojson.ops.cut_lines_on_grid",
    "توبوجسون_وبس_كوت_سطر": "topojson.ops.cut_line",
    "توبوجسون_وبس_كومبار_باوندس": "topojson.ops.compare_bounds",
    "توبوجسون_وبس_ليستس_فروم_نب_اري": "topojson.ops.lists_from_np_array",
    "توبوجسون_وبس_لينيميرج_يكست": "topojson.ops.linemerge_ext",
    "توبوجسون_وبس_نب_اري_بوكس_بوينتس_سطر": "topojson.ops.np_array_bbox_points_line",
    "توبوجسون_وبس_نب_اري_فروم_اركس": "topojson.ops.np_array_from_arcs",
    "توبوجسون_وبس_نب_اري_فروم_ليستس": "topojson.ops.np_array_from_lists",
    "توبوجسون_وبس_هاش_باثس": "topojson.ops.hash_paths",
    "توبوجسون_وبس_هل_كو": "topojson.ops.is_ccw",
    "توبوجسون_وبس_ويندينج_وردير": "topojson.ops.winding_order",
    "توبوجسون_وبس_يكسبلود": "topojson.ops.explode",
    "توبوجسون_وبس_يكستراكت_أسطر": "topojson.ops.extract_lines",
    "توبوجسون_وتيلس_باسيكتيب_2_نص": "topojson.utils.basictype2str",
    "توبوجسون_وتيلس_بريتيجسون": "topojson.utils.prettyjson",
    "توبوجسون_وتيلس_توبو_خيارات": "topojson.utils.TopoOptions",
    "توبوجسون_وتيلس_توبوسيمبكوانت": "topojson.utils.toposimpquant",
    "توبوجسون_وتيلس_جيتسوبيتيمس": "topojson.utils.getsubitems",
    "توبوجسون_وتيلس_جيوميتري": "topojson.utils.geometry",
    "توبوجسون_وتيلس_سيرياليز_اس_التير": "topojson.utils.serialize_as_altair",
    "توبوجسون_وتيلس_سيرياليز_اس_بولارس": "topojson.utils.serialize_as_polars",
    "توبوجسون_وتيلس_سيرياليز_اس_توبوجسون": "topojson.utils.serialize_as_topojson",
    "توبوجسون_وتيلس_سيرياليز_اس_جسون": "topojson.utils.serialize_as_json",
    "توبوجسون_وتيلس_سيرياليز_اس_جيوجسون": "topojson.utils.serialize_as_geojson",
    "توبوجسون_وتيلس_سيرياليز_اس_جيوداتافرام": "topojson.utils.serialize_as_geodataframe",
    "توبوجسون_وتيلس_سيرياليز_اس_سفج": "topojson.utils.serialize_as_svg",
    "توبوجسون_وتيلس_سيرياليز_اس_يبيويدجيتس": "topojson.utils.serialize_as_ipywidgets",
    "توبوجسون_وتيلس_كورديناتيس": "topojson.utils.coordinates",
    "توبوجسون_وتيلس_يكسامبل_بيانات_افريكا": "topojson.utils.example_data_africa",
    "توبوجسون_وتيلس_يندينتيتيمس": "topojson.utils.indentitems",
    "توبوجسون_وتيلس_ينستانك": "topojson.utils.instance",
}

TOPOJSON_CONSTS = {
    "توبوجسون_كور_توبولوجي_TYPE_تشيكينج": "topojson.core.topology.TYPE_CHECKING",
}

IMPORT_MODULES = ['topojson', 'topojson.core.cut', 'topojson.core.dedup', 'topojson.core.extract', 'topojson.core.hashmap', 'topojson.core.incremental', 'topojson.core.join', 'topojson.core.topology', 'topojson.ops', 'topojson.utils']
IMPORT_CHECK = r"(?<![\w.])(?:topojson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOPOJSON_HELP = [
    "# topojson - مكتبة topojson للغة APL",
]

_TOPOJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _topojson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOPOJSON_CONSTS:
        return TOPOJSON_CONSTS[word]
    if word in TOPOJSON_FUNCS:
        return TOPOJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOPOJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOPOJSON_TOKEN.sub(_topojson_replace, text)
