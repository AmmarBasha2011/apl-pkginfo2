"""مولّد تلقائياً — مكتبة pkginfo2 لـ APL.

مكتبة pkginfo2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pkginfo2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PKGINFO2_FUNCS = {
    "بكجينفو_2_بديست_B_ديست": "pkginfo2.bdist.BDist",
    "بكجينفو_2_بديست_B_ديست_اقرأ": "pkginfo2.bdist.BDist.read",
    "بكجينفو_2_ديستريبوتيون_بارس": "pkginfo2.distribution.parse",
    "بكجينفو_2_ديستريبوتيون_جلب": "pkginfo2.distribution.get",
    "بكجينفو_2_ديستريبوتيون_جلب_كل": "pkginfo2.distribution.get_all",
    "بكجينفو_2_ديستريبوتيون_ديستريبوتيون": "pkginfo2.distribution.Distribution",
    "بكجينفو_2_ديستريبوتيون_ديستريبوتيون_اقرأ": "pkginfo2.distribution.Distribution.read",
    "بكجينفو_2_ديستريبوتيون_ديستريبوتيون_بارس": "pkginfo2.distribution.Distribution.parse",
    "بكجينفو_2_ديستريبوتيون_ديستريبوتيون_يتيركيس": "pkginfo2.distribution.Distribution.iterkeys",
    "بكجينفو_2_ديستريبوتيون_ديستريبوتيون_يكستراكت_ميتاداتا": "pkginfo2.distribution.Distribution.extractMetadata",
    "بكجينفو_2_ديفيلوب_ديفيلوب": "pkginfo2.develop.Develop",
    "بكجينفو_2_ديفيلوب_ديفيلوب_اقرأ": "pkginfo2.develop.Develop.read",
    "بكجينفو_2_سديست_S_ديست": "pkginfo2.sdist.SDist",
    "بكجينفو_2_سديست_S_ديست_اقرأ": "pkginfo2.sdist.SDist.read",
    "بكجينفو_2_سديست_ونباكيد_S_ديست": "pkginfo2.sdist.UnpackedSDist",
    "بكجينفو_2_سديست_ونباكيد_S_ديست_اقرأ": "pkginfo2.sdist.UnpackedSDist.read",
    "بكجينفو_2_فهرس_فهرس": "pkginfo2.index.Index",
    "بكجينفو_2_فهرس_فهرس_أضف": "pkginfo2.index.Index.add",
    "بكجينفو_2_كوماندلين_CSV": "pkginfo2.commandline.CSV",
    "بكجينفو_2_كوماندلين_INI": "pkginfo2.commandline.INI",
    "بكجينفو_2_كوماندلين_INI_فينيش": "pkginfo2.commandline.INI.finish",
    "بكجينفو_2_كوماندلين_JSON": "pkginfo2.commandline.JSON",
    "بكجينفو_2_كوماندلين_JSON_فينيش": "pkginfo2.commandline.JSON.finish",
    "بكجينفو_2_كوماندلين_أساس": "pkginfo2.commandline.Base",
    "بكجينفو_2_كوماندلين_أساس_فينيش": "pkginfo2.commandline.Base.finish",
    "بكجينفو_2_كوماندلين_سيمبل": "pkginfo2.commandline.Simple",
    "بكجينفو_2_كوماندلين_سينجل_سطر": "pkginfo2.commandline.SingleLine",
    "بكجينفو_2_كوماندلين_مين": "pkginfo2.commandline.main",
    "بكجينفو_2_وتيلس_جلب_ميتاداتا": "pkginfo2.utils.get_metadata",
    "بكجينفو_2_وهيل_وهيل": "pkginfo2.wheel.Wheel",
    "بكجينفو_2_وهيل_وهيل_اقرأ": "pkginfo2.wheel.Wheel.read",
    "بكجينفو_2_وهيل_وهيل_بارس": "pkginfo2.wheel.Wheel.parse",
    "بكجينفو_2_ينستاليد_جلب_كونتينت": "pkginfo2.installed.get_content",
    "بكجينفو_2_ينستاليد_ينستاليد": "pkginfo2.installed.Installed",
    "بكجينفو_2_ينستاليد_ينستاليد_اقرأ": "pkginfo2.installed.Installed.read",
}

PKGINFO2_CONSTS = {
}

IMPORT_MODULES = ['pkginfo2', 'pkginfo2.bdist', 'pkginfo2.commandline', 'pkginfo2.develop', 'pkginfo2.distribution', 'pkginfo2.index', 'pkginfo2.installed', 'pkginfo2.sdist', 'pkginfo2.utils', 'pkginfo2.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:pkginfo2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PKGINFO2_HELP = [
    "# pkginfo2 - مكتبة pkginfo2 للغة APL",
]

_PKGINFO2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pkginfo2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PKGINFO2_CONSTS:
        return PKGINFO2_CONSTS[word]
    if word in PKGINFO2_FUNCS:
        return PKGINFO2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PKGINFO2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PKGINFO2_TOKEN.sub(_pkginfo2_replace, text)
