"""مولّد تلقائياً — مكتبة token_bucket لـ APL.

مكتبة token_bucket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية token_bucket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOKEN_BUCKET_FUNCS = {
    "توكين_بوكيت_ستوراج_أساس_ستوراج_أساس": "token_bucket.storage_base.StorageBase",
    "توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_استهلك": "token_bucket.storage_base.StorageBase.consume",
    "توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_جلب_توكين_عدد": "token_bucket.storage_base.StorageBase.get_token_count",
    "توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_ريبلينيش": "token_bucket.storage_base.StorageBase.replenish",
    "توكين_بوكيت_ستوراج_ميموري_ستوراج": "token_bucket.storage.MemoryStorage",
    "توكين_بوكيت_ستوراج_ميموري_ستوراج_استهلك": "token_bucket.storage.MemoryStorage.consume",
    "توكين_بوكيت_ستوراج_ميموري_ستوراج_جلب_توكين_عدد": "token_bucket.storage.MemoryStorage.get_token_count",
    "توكين_بوكيت_ستوراج_ميموري_ستوراج_ريبلينيش": "token_bucket.storage.MemoryStorage.replenish",
    "توكين_بوكيت_ليميتير_ليميتير": "token_bucket.limiter.Limiter",
    "توكين_بوكيت_ليميتير_ليميتير_استهلك": "token_bucket.limiter.Limiter.consume",
}

TOKEN_BUCKET_CONSTS = {
}

IMPORT_MODULES = ['token_bucket', 'token_bucket.limiter', 'token_bucket.storage', 'token_bucket.storage_base']
IMPORT_CHECK = r"(?<![\w.])(?:token_bucket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOKEN_BUCKET_HELP = [
    "# token_bucket - مكتبة token_bucket للغة APL",
]

_TOKEN_BUCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _token_bucket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOKEN_BUCKET_CONSTS:
        return TOKEN_BUCKET_CONSTS[word]
    if word in TOKEN_BUCKET_FUNCS:
        return TOKEN_BUCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOKEN_BUCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOKEN_BUCKET_TOKEN.sub(_token_bucket_replace, text)
