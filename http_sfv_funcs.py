"""مولّد تلقائياً — مكتبة http_sfv لـ APL.

مكتبة http_sfv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية http_sfv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTP_SFV_FUNCS = {
    "هتب_سف_أنواع_توكين": "http_sfv.types.Token",
    "هتب_سف_أنواع_ديسبلي_نص": "http_sfv.types.DisplayString",
    "هتب_سف_بولين_بارس_بولين": "http_sfv.boolean.parse_boolean",
    "هتب_سف_بولين_سير_بولين": "http_sfv.boolean.ser_boolean",
    "هتب_سف_بيتيسيق_بارس_بيتيسيق": "http_sfv.byteseq.parse_byteseq",
    "هتب_سف_بيتيسيق_سير_بيتيسيق": "http_sfv.byteseq.ser_byteseq",
    "هتب_سف_تاريخ_بارس_تاريخ": "http_sfv.date.parse_date",
    "هتب_سف_تاريخ_سير_تاريخ": "http_sfv.date.ser_date",
    "هتب_سف_توكين_بارس_توكين": "http_sfv.token.parse_token",
    "هتب_سف_توكين_سير_توكين": "http_sfv.token.ser_token",
    "هتب_سف_ديسبلي_نص_بارس_ديسبلي_نص": "http_sfv.display_string.parse_display_string",
    "هتب_سف_ديسبلي_نص_سير_ديسبلي_نص": "http_sfv.display_string.ser_display_string",
    "هتب_سف_ديسيمال_بارس_ديسيمال": "http_sfv.decimal.parse_decimal",
    "هتب_سف_ديسيمال_سير_ديسيمال": "http_sfv.decimal.ser_decimal",
    "هتب_سف_ديكتيوناري_ديكتيوناري": "http_sfv.dictionary.Dictionary",
    "هتب_سف_ديكتيوناري_ديكتيوناري_إلى_جسون": "http_sfv.dictionary.Dictionary.to_json",
    "هتب_سف_ديكتيوناري_ديكتيوناري_بارس_كونتينت": "http_sfv.dictionary.Dictionary.parse_content",
    "هتب_سف_ديكتيوناري_ديكتيوناري_فروم_جسون": "http_sfv.dictionary.Dictionary.from_json",
    "هتب_سف_عنصر_باراميتيرس": "http_sfv.item.Parameters",
    "هتب_سف_عنصر_باراميتيرس_إلى_جسون": "http_sfv.item.Parameters.to_json",
    "هتب_سف_عنصر_باراميتيرس_بارس": "http_sfv.item.Parameters.parse",
    "هتب_سف_عنصر_باراميتيرس_فروم_جسون": "http_sfv.item.Parameters.from_json",
    "هتب_سف_عنصر_بارس_بار_عنصر": "http_sfv.item.parse_bare_item",
    "هتب_سف_عنصر_سير_بار_عنصر": "http_sfv.item.ser_bare_item",
    "هتب_سف_عنصر_عنصر": "http_sfv.item.Item",
    "هتب_سف_عنصر_عنصر_إلى_جسون": "http_sfv.item.Item.to_json",
    "هتب_سف_عنصر_عنصر_بارس_كونتينت": "http_sfv.item.Item.parse_content",
    "هتب_سف_عنصر_عنصر_فروم_جسون": "http_sfv.item.Item.from_json",
    "هتب_سف_عنصر_يتيميس": "http_sfv.item.itemise",
    "هتب_سف_عنصر_ينير_قائمة": "http_sfv.item.InnerList",
    "هتب_سف_عنصر_ينير_قائمة_أدرج": "http_sfv.item.InnerList.insert",
    "هتب_سف_عنصر_ينير_قائمة_ألحق": "http_sfv.item.InnerList.append",
    "هتب_سف_عنصر_ينير_قائمة_إلى_جسون": "http_sfv.item.InnerList.to_json",
    "هتب_سف_عنصر_ينير_قائمة_بارس": "http_sfv.item.InnerList.parse",
    "هتب_سف_عنصر_ينير_قائمة_فروم_جسون": "http_sfv.item.InnerList.from_json",
    "هتب_سف_قائمة_بارس_عنصر_ور_ينير_قائمة": "http_sfv.list.parse_item_or_inner_list",
    "هتب_سف_قائمة_قائمة": "http_sfv.list.List",
    "هتب_سف_قائمة_قائمة_أدرج": "http_sfv.list.List.insert",
    "هتب_سف_قائمة_قائمة_ألحق": "http_sfv.list.List.append",
    "هتب_سف_قائمة_قائمة_إلى_جسون": "http_sfv.list.List.to_json",
    "هتب_سف_قائمة_قائمة_بارس_كونتينت": "http_sfv.list.List.parse_content",
    "هتب_سف_قائمة_قائمة_فروم_جسون": "http_sfv.list.List.from_json",
    "هتب_سف_نص_بارس_نص": "http_sfv.string.parse_string",
    "هتب_سف_نص_سير_نص": "http_sfv.string.ser_string",
    "هتب_سف_وتيل_بارس_مفتاح": "http_sfv.util.parse_key",
    "هتب_سف_وتيل_تجاهل_هتب_وس": "http_sfv.util.discard_http_ows",
    "هتب_سف_وتيل_تجاهل_وس": "http_sfv.util.discard_ows",
    "هتب_سف_وتيل_جسون_قيمة_إلى_جسون": "http_sfv.util_json.value_to_json",
    "هتب_سف_وتيل_جسون_قيمة_فروم_جسون": "http_sfv.util_json.value_from_json",
    "هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة": "http_sfv.util.StructuredFieldValue",
    "هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة_بارس": "http_sfv.util.StructuredFieldValue.parse",
    "هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة_بارس_كونتينت": "http_sfv.util.StructuredFieldValue.parse_content",
    "هتب_سف_وتيل_سير_مفتاح": "http_sfv.util.ser_key",
    "هتب_سف_ينتيجير_بارس_رقم": "http_sfv.integer.parse_number",
    "هتب_سف_ينتيجير_بارس_ينتيجير": "http_sfv.integer.parse_integer",
    "هتب_سف_ينتيجير_سير_ينتيجير": "http_sfv.integer.ser_integer",
}

HTTP_SFV_CONSTS = {
    "هتب_سف_بولين_ONE": "http_sfv.boolean.ONE",
    "هتب_سف_بولين_ZERO": "http_sfv.boolean.ZERO",
    "هتب_سف_بولين_كويستيون": "http_sfv.boolean.QUESTION",
    "هتب_سف_بيتيسيق_BYTE_ديليميت": "http_sfv.byteseq.BYTE_DELIMIT",
    "هتب_سف_ديسبلي_نص_بيرسينت": "http_sfv.display_string.PERCENT",
    "هتب_سف_ديسبلي_نص_دكوت": "http_sfv.display_string.DQUOTE",
    "هتب_سف_ديسيمال_FRAC_ديجيتس": "http_sfv.decimal.FRAC_DIGITS",
    "هتب_سف_ديسيمال_INT_ديجيتس": "http_sfv.decimal.INT_DIGITS",
    "هتب_سف_ديكتيوناري_COMMA": "http_sfv.dictionary.COMMA",
    "هتب_سف_ديكتيوناري_يكوالس": "http_sfv.dictionary.EQUALS",
    "هتب_سف_عنصر_BYTE_ديليميت": "http_sfv.item.BYTE_DELIMIT",
    "هتب_سف_عنصر_PAREN_CLOSE": "http_sfv.item.PAREN_CLOSE",
    "هتب_سف_عنصر_PAREN_OPEN": "http_sfv.item.PAREN_OPEN",
    "هتب_سف_عنصر_دكوت": "http_sfv.item.DQUOTE",
    "هتب_سف_عنصر_سيميكولون": "http_sfv.item.SEMICOLON",
    "هتب_سف_عنصر_يكوالس": "http_sfv.item.EQUALS",
    "هتب_سف_قائمة_COMMA": "http_sfv.list.COMMA",
    "هتب_سف_قائمة_PAREN_OPEN": "http_sfv.list.PAREN_OPEN",
    "هتب_سف_نص_باكسلاش": "http_sfv.string.BACKSLASH",
    "هتب_سف_نص_دكوت": "http_sfv.string.DQUOTE",
    "هتب_سف_وتيل_SPACE": "http_sfv.util.SPACE",
    "هتب_سف_وتيل_كومبات": "http_sfv.util.COMPAT",
    "هتب_سف_ينتيجير_MAX_INT": "http_sfv.integer.MAX_INT",
    "هتب_سف_ينتيجير_MINUS": "http_sfv.integer.MINUS",
    "هتب_سف_ينتيجير_MIN_INT": "http_sfv.integer.MIN_INT",
    "هتب_سف_ينتيجير_بيريود": "http_sfv.integer.PERIOD",
    "هتب_سف_ينتيجير_ديسيمال": "http_sfv.integer.DECIMAL",
    "هتب_سف_ينتيجير_ينتيجير": "http_sfv.integer.INTEGER",
}

IMPORT_MODULES = ['http_sfv', 'http_sfv.boolean', 'http_sfv.byteseq', 'http_sfv.date', 'http_sfv.decimal', 'http_sfv.dictionary', 'http_sfv.display_string', 'http_sfv.integer', 'http_sfv.item', 'http_sfv.list', 'http_sfv.string', 'http_sfv.token', 'http_sfv.types', 'http_sfv.util', 'http_sfv.util_json']
IMPORT_CHECK = r"(?<![\w.])(?:http_sfv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTP_SFV_HELP = [
    "# http_sfv - مكتبة http_sfv للغة APL",
]

_HTTP_SFV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _http_sfv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTP_SFV_CONSTS:
        return HTTP_SFV_CONSTS[word]
    if word in HTTP_SFV_FUNCS:
        return HTTP_SFV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTP_SFV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTP_SFV_TOKEN.sub(_http_sfv_replace, text)
