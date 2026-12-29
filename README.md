Last updated: 2026-12-07

# مكتبة pydantic_tes للغة APL

مكتبة pydantictes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantictes`.

## التثبيت

```
عمار مكتبة تحميل pydantic_tes
```

أو من داخل مشروعك:

```apl
استورد pydantictes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantictes`، فلازم تكون متسطبة:

```
pip install pydantic-tes
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيكتيس_ابي_تيس_كلينت` | `pydantictes.api.TesClient` | دالة |
| `بيدانتيكتيس_ابي_تيس_كلينت_إنشاء_تاسك` | `pydantictes.api.TesClient.create_task` | دالة |
| `بيدانتيكتيس_ابي_تيس_كلينت_جلب_تاسك` | `pydantictes.api.TesClient.get_task` | دالة |
| `بيدانتيكتيس_ابي_تيس_كلينت_سيرفيك_معلومات` | `pydantictes.api.TesClient.service_info` | دالة |
| `بيدانتيكتيس_ابي_تيس_كلينت_قائمة_تاسكس` | `pydantictes.api.TesClient.list_tasks` | دالة |
| `بيدانتيكتيس_ابي_تيس_كلينت_كانسيل_تاسك` | `pydantictes.api.TesClient.cancel_task` | دالة |
| `بيدانتيكتيس_ابي_ريس_فور_ستاتوس` | `pydantictes.api.raise_for_status` | دالة |
| `بيدانتيكتيس_ابي_ريكويست_ريسبونس_خطأ` | `pydantictes.api.RequestResponseError` | دالة |
| `بيدانتيكتيس_فونيلفيكستور_فونيل_كلينت` | `pydantictes.funnelfixture.funnel_client` | دالة |
| `بيدانتيكتيس_فونيلورابير_فونيل_سيرفير` | `pydantictes.funnelwrapper.FunnelServer` | دالة |
| `بيدانتيكتيس_فونيلورابير_فونيل_سيرفير_إيقاف` | `pydantictes.funnelwrapper.FunnelServer.stop` | دالة |
| `بيدانتيكتيس_فونيلورابير_فونيل_سيرفير_بدء` | `pydantictes.funnelwrapper.FunnelServer.start` | دالة |
| `بيدانتيكتيس_موديلس_ارتيفاكت` | `pydantictes.models.Artifact` | دالة |
| `بيدانتيكتيس_موديلس_تيس_إنشاء_تاسك_ريسبونس` | `pydantictes.models.TesCreateTaskResponse` | دالة |
| `بيدانتيكتيس_موديلس_تيس_اوتبوت` | `pydantictes.models.TesOutput` | دالة |
| `بيدانتيكتيس_موديلس_تيس_اوتبوت_ملف_سجل` | `pydantictes.models.TesOutputFileLog` | دالة |
| `بيدانتيكتيس_موديلس_تيس_تاسك` | `pydantictes.models.TesTask` | دالة |
| `بيدانتيكتيس_موديلس_تيس_تاسك_سجل` | `pydantictes.models.TesTaskLog` | دالة |
| `بيدانتيكتيس_موديلس_تيس_حالة` | `pydantictes.models.TesState` | دالة |
| `بيدانتيكتيس_موديلس_تيس_ريساورسيس` | `pydantictes.models.TesResources` | دالة |
| `بيدانتيكتيس_موديلس_تيس_سيرفيك_معلومات` | `pydantictes.models.TesServiceInfo` | دالة |
| `بيدانتيكتيس_موديلس_تيس_سيرفيك_نوع` | `pydantictes.models.TesServiceType` | دالة |
| `بيدانتيكتيس_موديلس_تيس_قائمة_تاسكس_ريسبونس` | `pydantictes.models.TesListTasksResponse` | دالة |
| `بيدانتيكتيس_موديلس_تيس_كانسيل_تاسك_ريسبونس` | `pydantictes.models.TesCancelTaskResponse` | دالة |
| `بيدانتيكتيس_موديلس_تيس_ملف_نوع` | `pydantictes.models.TesFileType` | دالة |
| `بيدانتيكتيس_موديلس_تيس_يكسيكوتور` | `pydantictes.models.TesExecutor` | دالة |
| `بيدانتيكتيس_موديلس_تيس_يكسيكوتور_سجل` | `pydantictes.models.TesExecutorLog` | دالة |
| `بيدانتيكتيس_موديلس_تيس_ينبوت` | `pydantictes.models.TesInput` | دالة |
| `بيدانتيكتيس_موديلس_سيرفيك` | `pydantictes.models.Service` | دالة |
| `بيدانتيكتيس_موديلس_سيرفيك_نوع` | `pydantictes.models.ServiceType` | دالة |
| `بيدانتيكتيس_موديلس_ورجانيزاتيون` | `pydantictes.models.Organization` | دالة |
| `بيدانتيكتيس_فونيلورابير_افتراضي_شوتدون_مهلة` | `pydantictes.funnelwrapper.DEFAULT_SHUTDOWN_TIMEOUT` | ثابت |
| `بيدانتيكتيس_فونيلورابير_فونيل_GIT_ساورك` | `pydantictes.funnelwrapper.FUNNEL_GIT_SOURCE` | ثابت |
