"""مولّد تلقائياً — مكتبة pydantic_tes لـ APL.

مكتبة pydantictes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantictes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_TES_FUNCS = {
    "بيدانتيكتيس_ابي_تيس_كلينت": "pydantictes.api.TesClient",
    "بيدانتيكتيس_ابي_تيس_كلينت_إنشاء_تاسك": "pydantictes.api.TesClient.create_task",
    "بيدانتيكتيس_ابي_تيس_كلينت_جلب_تاسك": "pydantictes.api.TesClient.get_task",
    "بيدانتيكتيس_ابي_تيس_كلينت_سيرفيك_معلومات": "pydantictes.api.TesClient.service_info",
    "بيدانتيكتيس_ابي_تيس_كلينت_قائمة_تاسكس": "pydantictes.api.TesClient.list_tasks",
    "بيدانتيكتيس_ابي_تيس_كلينت_كانسيل_تاسك": "pydantictes.api.TesClient.cancel_task",
    "بيدانتيكتيس_ابي_ريس_فور_ستاتوس": "pydantictes.api.raise_for_status",
    "بيدانتيكتيس_ابي_ريكويست_ريسبونس_خطأ": "pydantictes.api.RequestResponseError",
    "بيدانتيكتيس_فونيلفيكستور_فونيل_كلينت": "pydantictes.funnelfixture.funnel_client",
    "بيدانتيكتيس_فونيلورابير_فونيل_سيرفير": "pydantictes.funnelwrapper.FunnelServer",
    "بيدانتيكتيس_فونيلورابير_فونيل_سيرفير_إيقاف": "pydantictes.funnelwrapper.FunnelServer.stop",
    "بيدانتيكتيس_فونيلورابير_فونيل_سيرفير_بدء": "pydantictes.funnelwrapper.FunnelServer.start",
    "بيدانتيكتيس_موديلس_ارتيفاكت": "pydantictes.models.Artifact",
    "بيدانتيكتيس_موديلس_تيس_إنشاء_تاسك_ريسبونس": "pydantictes.models.TesCreateTaskResponse",
    "بيدانتيكتيس_موديلس_تيس_اوتبوت": "pydantictes.models.TesOutput",
    "بيدانتيكتيس_موديلس_تيس_اوتبوت_ملف_سجل": "pydantictes.models.TesOutputFileLog",
    "بيدانتيكتيس_موديلس_تيس_تاسك": "pydantictes.models.TesTask",
    "بيدانتيكتيس_موديلس_تيس_تاسك_سجل": "pydantictes.models.TesTaskLog",
    "بيدانتيكتيس_موديلس_تيس_حالة": "pydantictes.models.TesState",
    "بيدانتيكتيس_موديلس_تيس_ريساورسيس": "pydantictes.models.TesResources",
    "بيدانتيكتيس_موديلس_تيس_سيرفيك_معلومات": "pydantictes.models.TesServiceInfo",
    "بيدانتيكتيس_موديلس_تيس_سيرفيك_نوع": "pydantictes.models.TesServiceType",
    "بيدانتيكتيس_موديلس_تيس_قائمة_تاسكس_ريسبونس": "pydantictes.models.TesListTasksResponse",
    "بيدانتيكتيس_موديلس_تيس_كانسيل_تاسك_ريسبونس": "pydantictes.models.TesCancelTaskResponse",
    "بيدانتيكتيس_موديلس_تيس_ملف_نوع": "pydantictes.models.TesFileType",
    "بيدانتيكتيس_موديلس_تيس_يكسيكوتور": "pydantictes.models.TesExecutor",
    "بيدانتيكتيس_موديلس_تيس_يكسيكوتور_سجل": "pydantictes.models.TesExecutorLog",
    "بيدانتيكتيس_موديلس_تيس_ينبوت": "pydantictes.models.TesInput",
    "بيدانتيكتيس_موديلس_سيرفيك": "pydantictes.models.Service",
    "بيدانتيكتيس_موديلس_سيرفيك_نوع": "pydantictes.models.ServiceType",
    "بيدانتيكتيس_موديلس_ورجانيزاتيون": "pydantictes.models.Organization",
}

PYDANTIC_TES_CONSTS = {
    "بيدانتيكتيس_فونيلورابير_افتراضي_شوتدون_مهلة": "pydantictes.funnelwrapper.DEFAULT_SHUTDOWN_TIMEOUT",
    "بيدانتيكتيس_فونيلورابير_فونيل_GIT_ساورك": "pydantictes.funnelwrapper.FUNNEL_GIT_SOURCE",
}

IMPORT_MODULES = ['pydantictes', 'pydantictes.api', 'pydantictes.funnelfixture', 'pydantictes.funnelwrapper', 'pydantictes.models']
IMPORT_CHECK = r"(?<![\w.])(?:pydantictes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_TES_HELP = [
    "# pydantic_tes - مكتبة pydantictes للغة APL",
]

_PYDANTIC_TES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_tes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_TES_CONSTS:
        return PYDANTIC_TES_CONSTS[word]
    if word in PYDANTIC_TES_FUNCS:
        return PYDANTIC_TES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_TES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_TES_TOKEN.sub(_pydantic_tes_replace, text)
