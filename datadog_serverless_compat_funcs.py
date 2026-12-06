"""مولّد تلقائياً — مكتبة datadog_serverless_compat لـ APL.

مكتبة datadog_serverless_compat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datadog_serverless_compat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATADOG_SERVERLESS_COMPAT_FUNCS = {
    "داتادوج_سيرفيرليس_كومبات_لوجير_ينيتياليز_تسجيل": "datadog_serverless_compat.logger.initialize_logging",
    "داتادوج_سيرفيرليس_كومبات_مين_بدء": "datadog_serverless_compat.main.start",
    "داتادوج_سيرفيرليس_كومبات_مين_جلب_باكاج_فيرسيون": "datadog_serverless_compat.main.get_package_version",
    "داتادوج_سيرفيرليس_كومبات_مين_جلب_بيناري_مسار": "datadog_serverless_compat.main.get_binary_path",
    "داتادوج_سيرفيرليس_كومبات_مين_جلب_ينفيرونمينت": "datadog_serverless_compat.main.get_environment",
    "داتادوج_سيرفيرليس_كومبات_مين_كلاود_ينفيرونمينت": "datadog_serverless_compat.main.CloudEnvironment",
    "داتادوج_سيرفيرليس_كومبات_مين_هل_ازور_فليكس_ويثاوت_د_ازور_رج_ينف_فار": "datadog_serverless_compat.main.is_azure_flex_without_dd_azure_rg_env_var",
}

DATADOG_SERVERLESS_COMPAT_CONSTS = {
}

IMPORT_MODULES = ['datadog_serverless_compat', 'datadog_serverless_compat.logger', 'datadog_serverless_compat.main']
IMPORT_CHECK = r"(?<![\w.])(?:datadog_serverless_compat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATADOG_SERVERLESS_COMPAT_HELP = [
    "# datadog_serverless_compat - مكتبة datadog_serverless_compat للغة APL",
]

_DATADOG_SERVERLESS_COMPAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datadog_serverless_compat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATADOG_SERVERLESS_COMPAT_CONSTS:
        return DATADOG_SERVERLESS_COMPAT_CONSTS[word]
    if word in DATADOG_SERVERLESS_COMPAT_FUNCS:
        return DATADOG_SERVERLESS_COMPAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATADOG_SERVERLESS_COMPAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATADOG_SERVERLESS_COMPAT_TOKEN.sub(_datadog_serverless_compat_replace, text)
