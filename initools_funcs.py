"""مولّد تلقائياً — مكتبة initools لـ APL.

مكتبة initools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية initools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INITOOLS_FUNCS = {
    "ينيتولس_ينيبارسير_INI_بارسير": "initools.iniparser.INIParser",
    "ينيتولس_ينيبارسير_INI_بارسير_أضف_كومينت": "initools.iniparser.INIParser.add_comment",
    "ينيتولس_ينيبارسير_INI_بارسير_اسيجنمينت": "initools.iniparser.INIParser.assignment",
    "ينيتولس_ينيبارسير_INI_بارسير_بارس_خطأ": "initools.iniparser.INIParser.parse_error",
    "ينيتولس_ينيبارسير_INI_بارسير_بروسيس_اسيجنمينت": "initools.iniparser.INIParser.process_assignment",
    "ينيتولس_ينيبارسير_INI_بارسير_بروسيس_ملف": "initools.iniparser.INIParser.process_file",
    "ينيتولس_ينيبارسير_INI_بارسير_جديد_سيكتيون": "initools.iniparser.INIParser.new_section",
    "ينيتولس_ينيبارسير_INI_بارسير_جلب_سيكتيون": "initools.iniparser.INIParser.get_section",
    "ينيتولس_ينيبارسير_INI_بارسير_جلب_كومينت": "initools.iniparser.INIParser.get_comment",
    "ينيتولس_ينيبارسير_INI_بارسير_حمّل": "initools.iniparser.INIParser.load",
    "ينيتولس_ينيبارسير_INI_بارسير_خطأ_سيكتيون_ويثاوت_نهاية_براكيت": "initools.iniparser.INIParser.error_section_without_end_bracket",
    "ينيتولس_ينيبارسير_INI_بارسير_خطأ_كونتينواتيون_ويثاوت_اسيجنمينت": "initools.iniparser.INIParser.error_continuation_without_assignment",
    "ينيتولس_ينيبارسير_INI_بارسير_خطأ_ميسينج_يكوال": "initools.iniparser.INIParser.error_missing_equal",
    "ينيتولس_ينيبارسير_INI_بارسير_خطأ_نو_سيكتيون_اسم": "initools.iniparser.INIParser.error_no_section_name",
    "ينيتولس_ينيبارسير_INI_بارسير_ريسيت": "initools.iniparser.INIParser.reset",
    "ينيتولس_ينيبارسير_INI_بارسير_قسّم_اسم_قيمة": "initools.iniparser.INIParser.split_name_value",
    "ينيتولس_ينيبارسير_INI_بارسير_لودسترينج": "initools.iniparser.INIParser.loadstring",
    "ينيتولس_ينيبارسير_INI_بارسير_لودفيل": "initools.iniparser.INIParser.loadfile",
    "ينيتولس_ينيبارسير_بارس_خطأ": "initools.iniparser.ParseError",
    "ينيتولس_ينيبارسير_باسيك_بارسير": "initools.iniparser.BasicParser",
    "ينيتولس_ينيبارسير_باسيك_بارسير_اسيجنمينت": "initools.iniparser.BasicParser.assignment",
    "ينيتولس_ينيبارسير_باسيك_بارسير_ريسيت": "initools.iniparser.BasicParser.reset",
}

INITOOLS_CONSTS = {
}

IMPORT_MODULES = ['initools', 'initools.iniparser']
IMPORT_CHECK = r"(?<![\w.])(?:initools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INITOOLS_HELP = [
    "# initools - مكتبة initools للغة APL",
]

_INITOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _initools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INITOOLS_CONSTS:
        return INITOOLS_CONSTS[word]
    if word in INITOOLS_FUNCS:
        return INITOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INITOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INITOOLS_TOKEN.sub(_initools_replace, text)
