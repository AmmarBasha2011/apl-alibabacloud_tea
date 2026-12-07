# مكتبة alibabacloud_tea للغة APL

مكتبة Tea للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `Tea`.

## التثبيت

```
عمار مكتبة تحميل alibabacloud_tea
```

أو من داخل مشروعك:

```apl
استورد Tea
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `Tea`، فلازم تكون متسطبة:

```
pip install alibabacloud-tea
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 38، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تي_تدفق_أساس_تدفق` | `Tea.stream.BaseStream` | دالة |
| `تي_تدفق_أساس_تدفق_اقرأ` | `Tea.stream.BaseStream.read` | دالة |
| `تي_تدفق_ريدابل` | `Tea.stream.READABLE` | دالة |
| `تي_تدفق_وريتابل` | `Tea.stream.WRITABLE` | دالة |
| `تي_ديكوراتورس_ديبريكاتيد` | `Tea.decorators.deprecated` | دالة |
| `تي_ريسبونس_تي_ريسبونس` | `Tea.response.TeaResponse` | دالة |
| `تي_ريكويست_تي_ريكويست` | `Tea.request.TeaRequest` | دالة |
| `تي_كور_TLS_فيرسيون` | `Tea.core.TLSVersion` | دالة |
| `تي_كور_تي_كور` | `Tea.core.TeaCore` | دالة |
| `تي_كور_تي_كور_إلى_طبّق` | `Tea.core.TeaCore.to_map` | دالة |
| `تي_كور_تي_كور_اسينك_دو_اكتيون` | `Tea.core.TeaCore.async_do_action` | دالة |
| `تي_كور_تي_كور_الو_إعادة_محاولة` | `Tea.core.TeaCore.allow_retry` | دالة |
| `تي_كور_تي_كور_بايتات_ريدابل` | `Tea.core.TeaCore.bytes_readable` | دالة |
| `تي_كور_تي_كور_جلب_ادابتير` | `Tea.core.TeaCore.get_adapter` | دالة |
| `تي_كور_تي_كور_جلب_باكوف_وقت` | `Tea.core.TeaCore.get_backoff_time` | دالة |
| `تي_كور_تي_كور_جلب_ريسبونس_بودي` | `Tea.core.TeaCore.get_response_body` | دالة |
| `تي_كور_تي_كور_دو_اكتيون` | `Tea.core.TeaCore.do_action` | دالة |
| `تي_كور_تي_كور_فروم_طبّق` | `Tea.core.TeaCore.from_map` | دالة |
| `تي_كور_تي_كور_كومبوس_ورل` | `Tea.core.TeaCore.compose_url` | دالة |
| `تي_كور_تي_كور_ميرج` | `Tea.core.TeaCore.merge` | دالة |
| `تي_كور_تي_كور_نوم` | `Tea.core.TeaCore.sleep` | دالة |
| `تي_كور_تي_كور_نوم_اسينك` | `Tea.core.TeaCore.sleep_async` | دالة |
| `تي_كور_تي_كور_هل_ريتريابل` | `Tea.core.TeaCore.is_retryable` | دالة |
| `تي_موديل_تي_موديل` | `Tea.model.TeaModel` | دالة |
| `تي_موديل_تي_موديل_إلى_طبّق` | `Tea.model.TeaModel.to_map` | دالة |
| `تي_موديل_تي_موديل_فاليدات` | `Tea.model.TeaModel.validate` | دالة |
| `تي_موديل_تي_موديل_فاليدات_أدنى_طول` | `Tea.model.TeaModel.validate_min_length` | دالة |
| `تي_موديل_تي_موديل_فاليدات_أقصى_طول` | `Tea.model.TeaModel.validate_max_length` | دالة |
| `تي_موديل_تي_موديل_فاليدات_باتيرن` | `Tea.model.TeaModel.validate_pattern` | دالة |
| `تي_موديل_تي_موديل_فاليدات_ريكويريد` | `Tea.model.TeaModel.validate_required` | دالة |
| `تي_موديل_تي_موديل_فاليدات_ماكسيموم` | `Tea.model.TeaModel.validate_maximum` | دالة |
| `تي_موديل_تي_موديل_فاليدات_مينيموم` | `Tea.model.TeaModel.validate_minimum` | دالة |
| `تي_موديل_تي_موديل_فروم_طبّق` | `Tea.model.TeaModel.from_map` | دالة |
| `تي_يكسيبتيونس_إعادة_محاولة_خطأ` | `Tea.exceptions.RetryError` | دالة |
| `تي_يكسيبتيونس_تي_استثناء` | `Tea.exceptions.TeaException` | دالة |
| `تي_يكسيبتيونس_ريكويريد_ارجومينت_استثناء` | `Tea.exceptions.RequiredArgumentException` | دالة |
| `تي_يكسيبتيونس_فاليدات_استثناء` | `Tea.exceptions.ValidateException` | دالة |
| `تي_يكسيبتيونس_ونريتريابل_استثناء` | `Tea.exceptions.UnretryableException` | دالة |
| `تي_كور_افتراضي_POOL_SIZE` | `Tea.core.DEFAULT_POOL_SIZE` | ثابت |
| `تي_كور_افتراضي_READ_مهلة` | `Tea.core.DEFAULT_READ_TIMEOUT` | ثابت |
| `تي_كور_افتراضي_كونيكت_مهلة` | `Tea.core.DEFAULT_CONNECT_TIMEOUT` | ثابت |
