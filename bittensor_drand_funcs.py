"""مولّد تلقائياً — مكتبة bittensor_drand لـ APL.

مكتبة bittensor_drand للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bittensor_drand، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITTENSOR_DRAND_FUNCS = {
    "بيتينسور_دراند_بيتينسور_دراند_جلب_سيجناتور_فور_راوند": "bittensor_drand.bittensor_drand.get_signature_for_round",
    "بيتينسور_دراند_بيتينسور_دراند_جلب_لاتيست_راوند": "bittensor_drand.bittensor_drand.get_latest_round",
    "بيتينسور_دراند_بيتينسور_دراند_جلب_ينكريبتيد_كوميت_ف_2": "bittensor_drand.bittensor_drand.get_encrypted_commit_v2",
    "بيتينسور_دراند_بيتينسور_دراند_جلب_ينكريبتيد_كوميتمينت": "bittensor_drand.bittensor_drand.get_encrypted_commitment",
    "بيتينسور_دراند_بيتينسور_دراند_ديكريبت": "bittensor_drand.bittensor_drand.decrypt",
    "بيتينسور_دراند_بيتينسور_دراند_ديكريبت_ويث_سيجناتور": "bittensor_drand.bittensor_drand.decrypt_with_signature",
    "بيتينسور_دراند_بيتينسور_دراند_ملكيم_كدف_يد": "bittensor_drand.bittensor_drand.mlkem_kdf_id",
    "بيتينسور_دراند_بيتينسور_دراند_ينكريبت": "bittensor_drand.bittensor_drand.encrypt",
    "بيتينسور_دراند_بيتينسور_دراند_ينكريبت_عند_راوند": "bittensor_drand.bittensor_drand.encrypt_at_round",
    "بيتينسور_دراند_بيتينسور_دراند_ينكريبت_ملكيم_768": "bittensor_drand.bittensor_drand.encrypt_mlkem768",
    "بيتينسور_دراند_جلب_سيجناتور_فور_راوند": "bittensor_drand.get_signature_for_round",
    "بيتينسور_دراند_جلب_لاتيست_راوند": "bittensor_drand.get_latest_round",
    "بيتينسور_دراند_جلب_ينكريبتيد_كوميت_ف_2": "bittensor_drand.get_encrypted_commit_v2",
    "بيتينسور_دراند_جلب_ينكريبتيد_كوميتمينت": "bittensor_drand.get_encrypted_commitment",
    "بيتينسور_دراند_ديكريبت": "bittensor_drand.decrypt",
    "بيتينسور_دراند_ديكريبت_ويث_سيجناتور": "bittensor_drand.decrypt_with_signature",
    "بيتينسور_دراند_ملكيم_كدف_يد": "bittensor_drand.mlkem_kdf_id",
    "بيتينسور_دراند_ينكريبت": "bittensor_drand.encrypt",
    "بيتينسور_دراند_ينكريبت_عند_راوند": "bittensor_drand.encrypt_at_round",
    "بيتينسور_دراند_ينكريبت_ملكيم_768": "bittensor_drand.encrypt_mlkem768",
}

BITTENSOR_DRAND_CONSTS = {
}

IMPORT_MODULES = ['bittensor_drand', 'bittensor_drand.bittensor_drand']
IMPORT_CHECK = r"(?<![\w.])(?:bittensor_drand)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITTENSOR_DRAND_HELP = [
    "# bittensor_drand - مكتبة bittensor_drand للغة APL",
]

_BITTENSOR_DRAND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bittensor_drand_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITTENSOR_DRAND_CONSTS:
        return BITTENSOR_DRAND_CONSTS[word]
    if word in BITTENSOR_DRAND_FUNCS:
        return BITTENSOR_DRAND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITTENSOR_DRAND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITTENSOR_DRAND_TOKEN.sub(_bittensor_drand_replace, text)
