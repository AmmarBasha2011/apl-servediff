"""مولّد تلقائياً — مكتبة servediff لـ APL.

مكتبة servediff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية servediff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERVEDIFF_FUNCS = {
    "سيرفيديف_اوديت_ريبورت": "servediff.audit.report",
    "سيرفيديف_اوديت_ريدس_نوثينج": "servediff.audit.reads_nothing",
    "سيرفيديف_اوديت_شاب": "servediff.audit.shape",
    "سيرفيديف_اوديت_قسّم": "servediff.audit.split",
    "سيرفيديف_اوديت_ميساج": "servediff.audit.message",
    "سيرفيديف_اوديت_هل_نويس": "servediff.audit.is_noise",
    "سيرفيديف_اوديت_ونريد": "servediff.audit.unread",
    "سيرفيديف_اوديت_ونريد_سامبليس": "servediff.audit.unread_samples",
    "سيرفيديف_جلوساري_جلوس": "servediff.glossary.Gloss",
    "سيرفيديف_جلوساري_فاميليس": "servediff.glossary.families",
    "سيرفيديف_جلوساري_لوكوب": "servediff.glossary.lookup",
    "سيرفيديف_ريبيتس_جراوبس": "servediff.repeats.groups",
    "سيرفيديف_ريبيتس_ريبورت": "servediff.repeats.report",
    "سيرفيديف_كلي_إعداد_نوتيس": "servediff.cli.config_notes",
    "سيرفيديف_كلي_ابسينك_نوتيس": "servediff.cli.absence_notes",
    "سيرفيديف_كلي_بارس": "servediff.cli.parse",
    "سيرفيديف_كلي_باوندس_نوتيس": "servediff.cli.bounds_notes",
    "سيرفيديف_كلي_ديف": "servediff.cli.diff",
    "سيرفيديف_كلي_ستاج_نوتيس": "servediff.cli.stage_notes",
    "سيرفيديف_كلي_ستال_نوتيس": "servediff.cli.stall_notes",
    "سيرفيديف_كلي_سيريس": "servediff.cli.series",
    "سيرفيديف_كلي_فاكت": "servediff.cli.Fact",
    "سيرفيديف_كلي_فاكت_أضف": "servediff.cli.Fact.add",
    "سيرفيديف_كلي_فقط_مطابقات": "servediff.cli.only_matches",
    "سيرفيديف_كلي_مين": "servediff.cli.main",
    "سيرفيديف_كلي_هوريزون_نوتيس": "servediff.cli.horizon_notes",
    "سيرفيديف_كلي_ينبوت_خطأ": "servediff.cli.InputError",
    "سيرفيديف_ينف_ديف": "servediff.env.diff",
    "سيرفيديف_ينف_رانكيد": "servediff.env.ranked",
    "سيرفيديف_ينف_سنابشوت": "servediff.env.snapshot",
    "سيرفيديف_ينف_هل_سنابشوت": "servediff.env.is_snapshot",
    "سيرفيديف_ينف_هل_مفتاح": "servediff.env.is_key",
}

SERVEDIFF_CONSTS = {
    "سيرفيديف_ينف_PROBE": "servediff.env.PROBE",
    "سيرفيديف_ينف_ستشيما": "servediff.env.SCHEMA",
}

IMPORT_MODULES = ['servediff', 'servediff.audit', 'servediff.cli', 'servediff.env', 'servediff.glossary', 'servediff.repeats']
IMPORT_CHECK = r"(?<![\w.])(?:servediff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERVEDIFF_HELP = [
    "# servediff - مكتبة servediff للغة APL",
]

_SERVEDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _servediff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERVEDIFF_CONSTS:
        return SERVEDIFF_CONSTS[word]
    if word in SERVEDIFF_FUNCS:
        return SERVEDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERVEDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERVEDIFF_TOKEN.sub(_servediff_replace, text)
