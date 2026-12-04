"""مولّد تلقائياً — مكتبة standard_imghdr لـ APL.

مكتبة imghdr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imghdr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STANDARD_IMGHDR_FUNCS = {
    "يمغدر_تيست": "imghdr.test",
    "يمغدر_تيست_بجم": "imghdr.test_pgm",
    "يمغدر_تيست_بم": "imghdr.test_pbm",
    "يمغدر_تيست_بم_2": "imghdr.test_ppm",
    "يمغدر_تيست_بمب": "imghdr.test_bmp",
    "يمغدر_تيست_بنج": "imghdr.test_png",
    "يمغدر_تيست_تيف": "imghdr.test_tiff",
    "يمغدر_تيست_جبيج": "imghdr.test_jpeg",
    "يمغدر_تيست_جيف": "imghdr.test_gif",
    "يمغدر_تيست_راست": "imghdr.test_rast",
    "يمغدر_تيست_رجب": "imghdr.test_rgb",
    "يمغدر_تيست_كسبم": "imghdr.test_xbm",
    "يمغدر_تيست_ويب": "imghdr.test_webp",
    "يمغدر_تيست_يكسر": "imghdr.test_exr",
    "يمغدر_تيستال": "imghdr.testall",
    "يمغدر_وهات": "imghdr.what",
}

STANDARD_IMGHDR_CONSTS = {
}

IMPORT_MODULES = ['imghdr']
IMPORT_CHECK = r"(?<![\w.])(?:imghdr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STANDARD_IMGHDR_HELP = [
    "# standard_imghdr - مكتبة imghdr للغة APL",
]

_STANDARD_IMGHDR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _standard_imghdr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STANDARD_IMGHDR_CONSTS:
        return STANDARD_IMGHDR_CONSTS[word]
    if word in STANDARD_IMGHDR_FUNCS:
        return STANDARD_IMGHDR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STANDARD_IMGHDR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STANDARD_IMGHDR_TOKEN.sub(_standard_imghdr_replace, text)
