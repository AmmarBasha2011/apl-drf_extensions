"""مولّد تلقائياً — مكتبة drf_extensions لـ APL.

مكتبة rest_framework_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_framework_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRF_EXTENSIONS_FUNCS = {
    "ريست_فراميورك_يكستينسيونس_بيرميسيونس_يكستينديد_دجانجو_وبجيكت_بيرميسيونس": "rest_framework_extensions.permissions.ExtendedDjangoObjectPermissions",
    "ريست_فراميورك_يكستينسيونس_بيرميسيونس_يكستينديد_دجانجو_وبجيكت_بيرميسيونس_يملك_وبجيكت_بيرميسيون": "rest_framework_extensions.permissions.ExtendedDjangoObjectPermissions.has_object_permission",
    "ريست_فراميورك_يكستينسيونس_ديكوراتورس_باجينات": "rest_framework_extensions.decorators.paginate",
    "ريست_فراميورك_يكستينسيونس_فيلدس_ريساورك_وري_فيلد": "rest_framework_extensions.fields.ResourceUriField",
    "ريست_فراميورك_يكستينسيونس_كومبات_كويريسيت_إلى_قيمة_قائمة": "rest_framework_extensions.compat.queryset_to_value_list",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ارجس_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.ArgsKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ارجس_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.ArgsKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_باجيناتيون_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.PaginationKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_باجيناتيون_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.PaginationKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريتريف_سقل_كويري_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.RetrieveSqlQueryKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريتريف_سقل_كويري_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.RetrieveSqlQueryKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريتريف_موديل_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.RetrieveModelKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريتريف_موديل_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.RetrieveModelKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريكويست_ميتا_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.RequestMetaKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_ريكويست_ميتا_مفتاح_بيت_جلب_ساورك_قاموس": "rest_framework_extensions.key_constructor.bits.RequestMetaKeyBit.get_source_dict",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_سقل_كويري_مفتاح_بيت_أساس": "rest_framework_extensions.key_constructor.bits.SqlQueryKeyBitBase",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فريد_عرض_يد_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.UniqueViewIdKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فريد_عرض_يد_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.UniqueViewIdKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فريد_ميثود_يد_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.UniqueMethodIdKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فريد_ميثود_يد_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.UniqueMethodIdKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فورمات_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.FormatKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_فورمات_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.FormatKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_قائمة_سقل_كويري_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.ListSqlQueryKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_قائمة_سقل_كويري_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.ListSqlQueryKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_قائمة_موديل_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.ListModelKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_قائمة_موديل_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.ListModelKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_كل_ارجس_ميكسين": "rest_framework_extensions.key_constructor.bits.AllArgsMixin",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_كوارجس_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.KwargsKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_كوارجس_مفتاح_بيت_جلب_ساورك_قاموس": "rest_framework_extensions.key_constructor.bits.KwargsKeyBit.get_source_dict",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_كويري_بارامس_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.QueryParamsKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_كويري_بارامس_مفتاح_بيت_جلب_ساورك_قاموس": "rest_framework_extensions.key_constructor.bits.QueryParamsKeyBit.get_source_dict",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_لانجواج_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.LanguageKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_لانجواج_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.LanguageKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_أساس": "rest_framework_extensions.key_constructor.bits.KeyBitBase",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_أساس_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.KeyBitBase.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_قاموس_أساس": "rest_framework_extensions.key_constructor.bits.KeyBitDictBase",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_قاموس_أساس_بريبار_مفتاح_فور_قيمة_اسيجنمينت": "rest_framework_extensions.key_constructor.bits.KeyBitDictBase.prepare_key_for_value_assignment",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_قاموس_أساس_بريبار_مفتاح_فور_قيمة_ريتريفينج": "rest_framework_extensions.key_constructor.bits.KeyBitDictBase.prepare_key_for_value_retrieving",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_قاموس_أساس_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.KeyBitDictBase.get_data",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_مفتاح_بيت_قاموس_أساس_جلب_ساورك_قاموس": "rest_framework_extensions.key_constructor.bits.KeyBitDictBase.get_source_dict",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_موديل_ينستانك_مفتاح_بيت_أساس": "rest_framework_extensions.key_constructor.bits.ModelInstanceKeyBitBase",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_هيديرس_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.HeadersKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_هيديرس_مفتاح_بيت_بريبار_مفتاح_فور_قيمة_اسيجنمينت": "rest_framework_extensions.key_constructor.bits.HeadersKeyBit.prepare_key_for_value_assignment",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_هيديرس_مفتاح_بيت_بريبار_مفتاح_فور_قيمة_ريتريفينج": "rest_framework_extensions.key_constructor.bits.HeadersKeyBit.prepare_key_for_value_retrieving",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_هيديرس_مفتاح_بيت_جلب_ساورك_قاموس": "rest_framework_extensions.key_constructor.bits.HeadersKeyBit.get_source_dict",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_وسير_مفتاح_بيت": "rest_framework_extensions.key_constructor.bits.UserKeyBit",
    "ريست_فراميورك_يكستينسيونس_مفتاح_كونستروكتور_بيتس_وسير_مفتاح_بيت_جلب_بيانات": "rest_framework_extensions.key_constructor.bits.UserKeyBit.get_data",
    "ريست_فراميورك_يكستينسيونس_يكسيبتيونس_بريكونديتيون_ريكويريد_استثناء": "rest_framework_extensions.exceptions.PreconditionRequiredException",
}

DRF_EXTENSIONS_CONSTS = {
    "ريست_فراميورك_يكستينسيونس_فيرسيون": "rest_framework_extensions.VERSION",
}

IMPORT_MODULES = ['rest_framework_extensions', 'rest_framework_extensions.compat', 'rest_framework_extensions.decorators', 'rest_framework_extensions.exceptions', 'rest_framework_extensions.fields', 'rest_framework_extensions.key_constructor.bits', 'rest_framework_extensions.permissions']
IMPORT_CHECK = r"(?<![\w.])(?:rest_framework_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRF_EXTENSIONS_HELP = [
    "# drf_extensions - مكتبة rest_framework_extensions للغة APL",
]

_DRF_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drf_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRF_EXTENSIONS_CONSTS:
        return DRF_EXTENSIONS_CONSTS[word]
    if word in DRF_EXTENSIONS_FUNCS:
        return DRF_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRF_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRF_EXTENSIONS_TOKEN.sub(_drf_extensions_replace, text)
