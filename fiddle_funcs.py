"""مولّد تلقائياً — مكتبة fiddle لـ APL.

مكتبة fiddle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fiddle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FIDDLE_FUNCS = {
    "فيدل_إعداد_تيست_تاج_1": "fiddle.config_test.Tag1",
    "فيدل_إعداد_تيست_تاج_2": "fiddle.config_test.Tag2",
    "فيدل_ابسل_أعلام_يكسامبل_بوسينيس_لوجيك_بولك_ينفيرينك_رونير": "fiddle.absl_flags.example.business_logic.BulkInferenceRunner",
    "فيدل_ابسل_أعلام_يكسامبل_بوسينيس_لوجيك_بولك_ينفيرينك_رونير_شغّل": "fiddle.absl_flags.example.business_logic.BulkInferenceRunner.run",
    "فيدل_ابسل_أعلام_يكسامبل_بوسينيس_لوجيك_مي_بيانات_لودير": "fiddle.absl_flags.example.business_logic.MyDataLoader",
    "فيدل_ابسل_أعلام_يكسامبل_بوسينيس_لوجيك_مي_لينير_موديل": "fiddle.absl_flags.example.business_logic.MyLinearModel",
    "فيدل_ابسل_أعلام_يكسامبل_تاجس_اكتيفاتيون_دتيب": "fiddle.absl_flags.example.tags.ActivationDtype",
    "فيدل_ابسل_أعلام_يكسامبل_كونفيجس_سواب_ويغت_اند_انحياز": "fiddle.absl_flags.example.configs.swap_weight_and_bias",
    "فيدل_ابسل_أعلام_يكسامبل_كونفيجس_يكسبيريمينت_2": "fiddle.absl_flags.example.configs.experiment_2",
    "فيدل_ابسل_أعلام_يكسامبل_كونفيجس_يكسبيريمينت_3": "fiddle.absl_flags.example.configs.experiment_3",
    "فيدل_ابسل_أعلام_يكسامبل_كونفيجس_يكسبيريمينت_4": "fiddle.absl_flags.example.configs.experiment_4",
    "فيدل_ابسل_أعلام_يكسامبل_يكسامبل_مين": "fiddle.absl_flags.example.example.main",
}

FIDDLE_CONSTS = {
}

IMPORT_MODULES = ['fiddle', 'fiddle.absl_flags.example.business_logic', 'fiddle.absl_flags.example.configs', 'fiddle.absl_flags.example.example', 'fiddle.absl_flags.example.tags', 'fiddle.config_test']
IMPORT_CHECK = r"(?<![\w.])(?:fiddle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FIDDLE_HELP = [
    "# fiddle - مكتبة fiddle للغة APL",
]

_FIDDLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fiddle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FIDDLE_CONSTS:
        return FIDDLE_CONSTS[word]
    if word in FIDDLE_FUNCS:
        return FIDDLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FIDDLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FIDDLE_TOKEN.sub(_fiddle_replace, text)
