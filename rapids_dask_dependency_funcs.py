"""مولّد تلقائياً — مكتبة rapids_dask_dependency لـ APL.

مكتبة rapids_dask_dependency للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rapids_dask_dependency، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAPIDS_DASK_DEPENDENCY_FUNCS = {
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_فيندير": "rapids_dask_dependency.dask_loader.DaskFinder",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_فيندير_جد_سبيك": "rapids_dask_dependency.dask_loader.DaskFinder.find_spec",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_فيندير_ديسابل": "rapids_dask_dependency.dask_loader.DaskFinder.disable",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_فيندير_ينستال": "rapids_dask_dependency.dask_loader.DaskFinder.install",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_لودير": "rapids_dask_dependency.dask_loader.DaskLoader",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_لودير_إنشاء_مودول": "rapids_dask_dependency.dask_loader.DaskLoader.create_module",
    "رابيدس_داسك_ديبيندينسي_داسك_لودير_داسك_لودير_يكسيك_مودول": "rapids_dask_dependency.dask_loader.DaskLoader.exec_module",
    "رابيدس_داسك_ديبيندينسي_لوديرس_ماك_فيندوريد_لودير": "rapids_dask_dependency.loaders.make_vendored_loader",
    "رابيدس_داسك_ديبيندينسي_لوديرس_ماك_مونكي_باتش_لودير": "rapids_dask_dependency.loaders.make_monkey_patch_loader",
    "رابيدس_داسك_ديبيندينسي_وتيلس_باتش_وارنينج_ستاكليفيل": "rapids_dask_dependency.utils.patch_warning_stacklevel",
}

RAPIDS_DASK_DEPENDENCY_CONSTS = {
    "رابيدس_داسك_ديبيندينسي_لوديرس_افتراضي_فيندوريد_بريفيكس": "rapids_dask_dependency.loaders.DEFAULT_VENDORED_PREFIX",
}

IMPORT_MODULES = ['rapids_dask_dependency', 'rapids_dask_dependency.dask_loader', 'rapids_dask_dependency.loaders', 'rapids_dask_dependency.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rapids_dask_dependency)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAPIDS_DASK_DEPENDENCY_HELP = [
    "# rapids_dask_dependency - مكتبة rapids_dask_dependency للغة APL",
]

_RAPIDS_DASK_DEPENDENCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rapids_dask_dependency_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAPIDS_DASK_DEPENDENCY_CONSTS:
        return RAPIDS_DASK_DEPENDENCY_CONSTS[word]
    if word in RAPIDS_DASK_DEPENDENCY_FUNCS:
        return RAPIDS_DASK_DEPENDENCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAPIDS_DASK_DEPENDENCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAPIDS_DASK_DEPENDENCY_TOKEN.sub(_rapids_dask_dependency_replace, text)
