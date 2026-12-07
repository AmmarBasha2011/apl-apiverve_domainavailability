"""مولّد تلقائياً — مكتبة apiverve_domainavailability لـ APL.

مكتبة apiverve_domainavailability للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_domainavailability، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_DOMAINAVAILABILITY_FUNCS = {
    "ابيفيرف_دومينافيلابيليتي_ابي_كلينت_دومينافيلابيليتي_API_كلينت": "apiverve_domainavailability.apiClient.DomainavailabilityAPIClient",
    "ابيفيرف_دومينافيلابيليتي_ابي_كلينت_دومينافيلابيليتي_API_كلينت_أغلق": "apiverve_domainavailability.apiClient.DomainavailabilityAPIClient.close",
    "ابيفيرف_دومينافيلابيليتي_ابي_كلينت_دومينافيلابيليتي_API_كلينت_خطأ": "apiverve_domainavailability.apiClient.DomainavailabilityAPIClientError",
    "ابيفيرف_دومينافيلابيليتي_ابي_كلينت_دومينافيلابيليتي_API_كلينت_يكسيكوت": "apiverve_domainavailability.apiClient.DomainavailabilityAPIClient.execute",
    "ابيفيرف_دومينافيلابيليتي_ابي_كلينت_فاليداتيون_خطأ": "apiverve_domainavailability.apiClient.ValidationError",
    "ابيفيرف_دومينافيلابيليتي_يكسيبتيونس_دومينافيلابيليتي_دومين_افيلابيليتي_API_خطأ": "apiverve_domainavailability.exceptions.DomainavailabilityDomainAvailabilityAPIError",
}

APIVERVE_DOMAINAVAILABILITY_CONSTS = {
}

IMPORT_MODULES = ['apiverve_domainavailability', 'apiverve_domainavailability.apiClient', 'apiverve_domainavailability.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_domainavailability)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_DOMAINAVAILABILITY_HELP = [
    "# apiverve_domainavailability - مكتبة apiverve_domainavailability للغة APL",
]

_APIVERVE_DOMAINAVAILABILITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_domainavailability_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_DOMAINAVAILABILITY_CONSTS:
        return APIVERVE_DOMAINAVAILABILITY_CONSTS[word]
    if word in APIVERVE_DOMAINAVAILABILITY_FUNCS:
        return APIVERVE_DOMAINAVAILABILITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_DOMAINAVAILABILITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_DOMAINAVAILABILITY_TOKEN.sub(_apiverve_domainavailability_replace, text)
