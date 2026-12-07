"""مولّد تلقائياً — مكتبة alibabacloud_tea لـ APL.

مكتبة Tea للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Tea، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_TEA_FUNCS = {
    "تي_تدفق_أساس_تدفق": "Tea.stream.BaseStream",
    "تي_تدفق_أساس_تدفق_اقرأ": "Tea.stream.BaseStream.read",
    "تي_تدفق_ريدابل": "Tea.stream.READABLE",
    "تي_تدفق_وريتابل": "Tea.stream.WRITABLE",
    "تي_ديكوراتورس_ديبريكاتيد": "Tea.decorators.deprecated",
    "تي_ريسبونس_تي_ريسبونس": "Tea.response.TeaResponse",
    "تي_ريكويست_تي_ريكويست": "Tea.request.TeaRequest",
    "تي_كور_TLS_فيرسيون": "Tea.core.TLSVersion",
    "تي_كور_تي_كور": "Tea.core.TeaCore",
    "تي_كور_تي_كور_إلى_طبّق": "Tea.core.TeaCore.to_map",
    "تي_كور_تي_كور_اسينك_دو_اكتيون": "Tea.core.TeaCore.async_do_action",
    "تي_كور_تي_كور_الو_إعادة_محاولة": "Tea.core.TeaCore.allow_retry",
    "تي_كور_تي_كور_بايتات_ريدابل": "Tea.core.TeaCore.bytes_readable",
    "تي_كور_تي_كور_جلب_ادابتير": "Tea.core.TeaCore.get_adapter",
    "تي_كور_تي_كور_جلب_باكوف_وقت": "Tea.core.TeaCore.get_backoff_time",
    "تي_كور_تي_كور_جلب_ريسبونس_بودي": "Tea.core.TeaCore.get_response_body",
    "تي_كور_تي_كور_دو_اكتيون": "Tea.core.TeaCore.do_action",
    "تي_كور_تي_كور_فروم_طبّق": "Tea.core.TeaCore.from_map",
    "تي_كور_تي_كور_كومبوس_ورل": "Tea.core.TeaCore.compose_url",
    "تي_كور_تي_كور_ميرج": "Tea.core.TeaCore.merge",
    "تي_كور_تي_كور_نوم": "Tea.core.TeaCore.sleep",
    "تي_كور_تي_كور_نوم_اسينك": "Tea.core.TeaCore.sleep_async",
    "تي_كور_تي_كور_هل_ريتريابل": "Tea.core.TeaCore.is_retryable",
    "تي_موديل_تي_موديل": "Tea.model.TeaModel",
    "تي_موديل_تي_موديل_إلى_طبّق": "Tea.model.TeaModel.to_map",
    "تي_موديل_تي_موديل_فاليدات": "Tea.model.TeaModel.validate",
    "تي_موديل_تي_موديل_فاليدات_أدنى_طول": "Tea.model.TeaModel.validate_min_length",
    "تي_موديل_تي_موديل_فاليدات_أقصى_طول": "Tea.model.TeaModel.validate_max_length",
    "تي_موديل_تي_موديل_فاليدات_باتيرن": "Tea.model.TeaModel.validate_pattern",
    "تي_موديل_تي_موديل_فاليدات_ريكويريد": "Tea.model.TeaModel.validate_required",
    "تي_موديل_تي_موديل_فاليدات_ماكسيموم": "Tea.model.TeaModel.validate_maximum",
    "تي_موديل_تي_موديل_فاليدات_مينيموم": "Tea.model.TeaModel.validate_minimum",
    "تي_موديل_تي_موديل_فروم_طبّق": "Tea.model.TeaModel.from_map",
    "تي_يكسيبتيونس_إعادة_محاولة_خطأ": "Tea.exceptions.RetryError",
    "تي_يكسيبتيونس_تي_استثناء": "Tea.exceptions.TeaException",
    "تي_يكسيبتيونس_ريكويريد_ارجومينت_استثناء": "Tea.exceptions.RequiredArgumentException",
    "تي_يكسيبتيونس_فاليدات_استثناء": "Tea.exceptions.ValidateException",
    "تي_يكسيبتيونس_ونريتريابل_استثناء": "Tea.exceptions.UnretryableException",
}

ALIBABACLOUD_TEA_CONSTS = {
    "تي_كور_افتراضي_POOL_SIZE": "Tea.core.DEFAULT_POOL_SIZE",
    "تي_كور_افتراضي_READ_مهلة": "Tea.core.DEFAULT_READ_TIMEOUT",
    "تي_كور_افتراضي_كونيكت_مهلة": "Tea.core.DEFAULT_CONNECT_TIMEOUT",
}

IMPORT_MODULES = ['Tea', 'Tea.core', 'Tea.decorators', 'Tea.exceptions', 'Tea.model', 'Tea.request', 'Tea.response', 'Tea.stream']
IMPORT_CHECK = r"(?<![\w.])(?:Tea)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_TEA_HELP = [
    "# alibabacloud_tea - مكتبة Tea للغة APL",
]

_ALIBABACLOUD_TEA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_tea_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_TEA_CONSTS:
        return ALIBABACLOUD_TEA_CONSTS[word]
    if word in ALIBABACLOUD_TEA_FUNCS:
        return ALIBABACLOUD_TEA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_TEA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_TEA_TOKEN.sub(_alibabacloud_tea_replace, text)
