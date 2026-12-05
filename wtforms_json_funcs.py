"""مولّد تلقائياً — مكتبة wtforms_json لـ APL.

مكتبة wtforms_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wtforms_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WTFORMS_JSON_FUNCS = {
    "وتفورمس_جسون_سطّح_جسون": "wtforms_json.flatten_json",
    "وتفورمس_جسون_سطّح_جسون_قائمة": "wtforms_json.flatten_json_list",
    "وتفورمس_جسون_مولتي_قاموس": "wtforms_json.MultiDict",
    "وتفورمس_جسون_مولتي_قاموس_جيتال": "wtforms_json.MultiDict.getall",
    "وتفورمس_جسون_مولتي_قاموس_جيتليست": "wtforms_json.MultiDict.getlist",
    "وتفورمس_جسون_مونكي_باتش_بروسيس_فورمداتا": "wtforms_json.monkey_patch_process_formdata",
    "وتفورمس_جسون_مونكي_باتش_فيلد_بروسيس": "wtforms_json.monkey_patch_field_process",
    "وتفورمس_جسون_ينفاليد_بيانات": "wtforms_json.InvalidData",
    "وتفورمس_جسون_ينيت": "wtforms_json.init",
}

WTFORMS_JSON_CONSTS = {
    "وتفورمس_جسون_HAS_سقلالتشيمي_سوبورت": "wtforms_json.HAS_SQLALCHEMY_SUPPORT",
}

IMPORT_MODULES = ['wtforms_json']
IMPORT_CHECK = r"(?<![\w.])(?:wtforms_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WTFORMS_JSON_HELP = [
    "# wtforms_json - مكتبة wtforms_json للغة APL",
]

_WTFORMS_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wtforms_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WTFORMS_JSON_CONSTS:
        return WTFORMS_JSON_CONSTS[word]
    if word in WTFORMS_JSON_FUNCS:
        return WTFORMS_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WTFORMS_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WTFORMS_JSON_TOKEN.sub(_wtforms_json_replace, text)
