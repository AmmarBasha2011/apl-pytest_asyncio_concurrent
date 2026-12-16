"""مولّد تلقائياً — مكتبة pytest_asyncio_concurrent لـ APL.

مكتبة pytest_asyncio_concurrent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_asyncio_concurrent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ASYNCIO_CONCURRENT_FUNCS = {
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_ادهوكس": "pytest_asyncio_concurrent.plugin.pytest_addhooks",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_ادوبتيون": "pytest_asyncio_concurrent.plugin.pytest_addoption",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_بيكوليكت_ماكيتيم_ماك_جمّع_اند_ميمبير": "pytest_asyncio_concurrent.plugin.pytest_pycollect_makeitem_make_group_and_member",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_ديسيليكتيد_حدّث_جمّع": "pytest_asyncio_concurrent.plugin.pytest_deselected_update_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_استدعاء_اسينك": "pytest_asyncio_concurrent.plugin.pytest_runtest_call_async",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_بروتوكول_اسينك_جمّع": "pytest_asyncio_concurrent.plugin.pytest_runtest_protocol_async_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_بروتوكول_اسينك_جمّع_وارنينج": "pytest_asyncio_concurrent.plugin.pytest_runtest_protocol_async_group_warning",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_تيردون_اسينك_جمّع": "pytest_asyncio_concurrent.plugin.pytest_runtest_teardown_async_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_تيردون_هاندل_اسينك_فونكتيون": "pytest_asyncio_concurrent.plugin.pytest_runtest_teardown_handle_async_function",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_سيتوب_اسينك_جمّع": "pytest_asyncio_concurrent.plugin.pytest_runtest_setup_async_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيست_سيتوب_هاندل_اسينك_فونكتيون": "pytest_asyncio_concurrent.plugin.pytest_runtest_setup_handle_async_function",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_رونتيستلوب_هاندل_اسينك_حسب_جمّع": "pytest_asyncio_concurrent.plugin.pytest_runtestloop_handle_async_by_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_كونفيجور": "pytest_asyncio_concurrent.plugin.pytest_configure",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_بيتيست_يتيمكوليكتيد_ريجيستير_ين_جمّع": "pytest_asyncio_concurrent.plugin.pytest_itemcollected_register_in_group",
    "بيتيست_اسينسيو_كونكورينت_بلوجين_هوك_غلاف_ينتيريد": "pytest_asyncio_concurrent.plugin.hook_wrapper_entered",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_أضف_تشيلد": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup.add_child",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_احذف_تشيلد": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup.remove_child",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_تيردون_تشيلد": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup.teardown_child",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_رونتيست": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup.runtest",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_سيتوب": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroup.setup",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_ميمبير": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroupMember",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_ميمبير_ادفيناليزير": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroupMember.addfinalizer",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_اسينسيو_كونكورينت_جمّع_ميمبير_بروموت_فروم_فونكتيون": "pytest_asyncio_concurrent.grouping.AsyncioConcurrentGroupMember.promote_from_function",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_بيتيست_اسينسيو_كونكورينت_جراوبينج_وارنينج": "pytest_asyncio_concurrent.grouping.PytestAsyncioConcurrentGroupingWarning",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_بيتيست_اسينسيو_كونكورينت_ينفاليد_مارك_وارنينج": "pytest_asyncio_concurrent.grouping.PytestAsyncioConcurrentInvalidMarkWarning",
    "بيتيست_اسينسيو_كونكورينت_جراوبينج_بيتيست_يسنسيو_جمّع_ينفوك_خطأ": "pytest_asyncio_concurrent.grouping.PytestAysncioGroupInvokeError",
    "بيتيست_اسينسيو_كونكورينت_فيكستور_اسينك_بيتيست_سيسيونستارت_ذاكرة_مؤقتة_فيكستور": "pytest_asyncio_concurrent.fixture_async.pytest_sessionstart_cache_fixture",
    "بيتيست_اسينسيو_كونكورينت_فيكستور_اسينك_بيتيست_فيكستور_سيتوب_وراب_اسينك": "pytest_asyncio_concurrent.fixture_async.pytest_fixture_setup_wrap_async",
    "بيتيست_اسينسيو_كونكورينت_هوكس_بيتيست_رونتيست_استدعاء_اسينك": "pytest_asyncio_concurrent.hooks.pytest_runtest_call_async",
    "بيتيست_اسينسيو_كونكورينت_هوكس_بيتيست_رونتيست_بروتوكول_اسينك_جمّع": "pytest_asyncio_concurrent.hooks.pytest_runtest_protocol_async_group",
    "بيتيست_اسينسيو_كونكورينت_هوكس_بيتيست_رونتيست_تيردون_اسينك_جمّع": "pytest_asyncio_concurrent.hooks.pytest_runtest_teardown_async_group",
    "بيتيست_اسينسيو_كونكورينت_هوكس_بيتيست_رونتيست_سيتوب_اسينك_جمّع": "pytest_asyncio_concurrent.hooks.pytest_runtest_setup_async_group",
}

PYTEST_ASYNCIO_CONCURRENT_CONSTS = {
}

IMPORT_MODULES = ['pytest_asyncio_concurrent', 'pytest_asyncio_concurrent.fixture_async', 'pytest_asyncio_concurrent.grouping', 'pytest_asyncio_concurrent.hooks', 'pytest_asyncio_concurrent.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_asyncio_concurrent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ASYNCIO_CONCURRENT_HELP = [
    "# pytest_asyncio_concurrent - مكتبة pytest_asyncio_concurrent للغة APL",
]

_PYTEST_ASYNCIO_CONCURRENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_asyncio_concurrent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ASYNCIO_CONCURRENT_CONSTS:
        return PYTEST_ASYNCIO_CONCURRENT_CONSTS[word]
    if word in PYTEST_ASYNCIO_CONCURRENT_FUNCS:
        return PYTEST_ASYNCIO_CONCURRENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ASYNCIO_CONCURRENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ASYNCIO_CONCURRENT_TOKEN.sub(_pytest_asyncio_concurrent_replace, text)
