Last updated: 2026-12-05

# مكتبة nv_one_logger_training_telemetry للغة APL

مكتبة nv_one_logger للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nv_one_logger`.

## التثبيت

```
عمار مكتبة تحميل nv_one_logger_training_telemetry
```

أو من داخل مشروعك:

```apl
استورد nv_one_logger
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nv_one_logger`، فلازم تكون متسطبة:

```
pip install nv-one-logger-training-telemetry
```

## الكلمات اللي بتضيفها

**162 عنصراً عربياً** (الدوال: 132، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نف_واحد_لوجير_ابي_إعداد_لوجير_إعداد` | `nv_one_logger.api.config.LoggerConfig` | دالة |
| `نف_واحد_لوجير_ابي_إعداد_لوجير_إعداد_فاليدات_إعداد` | `nv_one_logger.api.config.LoggerConfig.validate_config` | دالة |
| `نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد` | `nv_one_logger.api.config.OneLoggerConfig` | دالة |
| `نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد_ابلي_خطأ_هاندلينج_ديفاولتس` | `nv_one_logger.api.config.OneLoggerConfig.apply_error_handling_defaults` | دالة |
| `نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد_فاليدات_إعداد` | `nv_one_logger.api.config.OneLoggerConfig.validate_config` | دالة |
| `نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_خطأ_هاندلينج_ستراتيجي` | `nv_one_logger.api.config.OneLoggerErrorHandlingStrategy` | دالة |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع` | `nv_one_logger.api.telemetry_config.ApplicationType` | دالة |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_تيليميتري_إعداد` | `nv_one_logger.api.telemetry_config.TelemetryConfig` | دالة |
| `نف_واحد_لوجير_ابي_تيميد_سبان_تيميد_سبان` | `nv_one_logger.api.timed_span.timed_span` | دالة |
| `نف_واحد_لوجير_ابي_تيميد_سبان_جلب_ريكوردير` | `nv_one_logger.api.timed_span.get_recorder` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير` | `nv_one_logger.api.recorder.Recorder` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_أغلق` | `nv_one_logger.api.recorder.Recorder.close` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_إيقاف` | `nv_one_logger.api.recorder.Recorder.stop` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_بدء` | `nv_one_logger.api.recorder.Recorder.start` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_تيليميتري_بيانات_خطأ` | `nv_one_logger.api.recorder.Recorder.telemetry_data_error` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_خطأ` | `nv_one_logger.api.recorder.Recorder.error` | دالة |
| `نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_يفينت` | `nv_one_logger.api.recorder.Recorder.event` | دالة |
| `نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير` | `nv_one_logger.api.one_logger_provider.OneLoggerProvider` | دالة |
| `نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير_فورك_ديسابل_تسجيل` | `nv_one_logger.api.one_logger_provider.OneLoggerProvider.force_disable_logging` | دالة |
| `نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير_كونفيجور` | `nv_one_logger.api.one_logger_provider.OneLoggerProvider.configure` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير` | `nv_one_logger.recorder.default_recorder.DefaultRecorder` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_أغلق` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.close` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_إيقاف` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.stop` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_بدء` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.start` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_تيليميتري_بيانات_خطأ` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.telemetry_data_error` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_جلب_اكتيف_سبانس_حسب_اسم` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.get_active_spans_by_name` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_خطأ` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.error` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_يفينت` | `nv_one_logger.recorder.default_recorder.DefaultRecorder.event` | دالة |
| `نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_يكسبورت_كوستوميزاتيون_نمط` | `nv_one_logger.recorder.default_recorder.ExportCustomizationMode` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوت` | `nv_one_logger.core.attributes.Attribute` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس` | `nv_one_logger.core.attributes.Attributes` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف` | `nv_one_logger.core.attributes.Attributes.add` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف_اتريبوت` | `nv_one_logger.core.attributes.Attributes.add_attribute` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف_اتريبوتيس` | `nv_one_logger.core.attributes.Attributes.add_attributes` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_إلى_جسون` | `nv_one_logger.core.attributes.Attributes.to_json` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_صحيح_قيمة` | `nv_one_logger.core.attributes.Attributes.get_int_value` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_عشري_قيمة` | `nv_one_logger.core.attributes.Attributes.get_float_value` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_منطقي_قيمة` | `nv_one_logger.core.attributes.Attributes.get_bool_value` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_نص_قيمة` | `nv_one_logger.core.attributes.Attributes.get_str_value` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_فروم_جسون` | `nv_one_logger.core.attributes.Attributes.from_json` | دالة |
| `نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_ميرج` | `nv_one_logger.core.attributes.Attributes.merge` | دالة |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور` | `nv_one_logger.core.span.NVTXColor` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان` | `nv_one_logger.core.span.Span` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_أضف_اتريبوت` | `nv_one_logger.core.span.Span.add_attribute` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_أضف_اتريبوتيس` | `nv_one_logger.core.span.Span.add_attributes` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_أضف_يفينت` | `nv_one_logger.core.span.Span.add_event` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_إلى_جسون` | `nv_one_logger.core.span.Span.to_json` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_إنشاء` | `nv_one_logger.core.span.Span.create` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_إيقاف` | `nv_one_logger.core.span.Span.stop` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_دوراتيون_مسيك` | `nv_one_logger.core.span.Span.duration_msec` | دالة |
| `نف_واحد_لوجير_كور_سبان_سبان_فروم_جسون` | `nv_one_logger.core.span.Span.from_json` | دالة |
| `نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم` | `nv_one_logger.core.span.StandardSpanAttributeName` | دالة |
| `نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اسم` | `nv_one_logger.core.span.StandardSpanName` | دالة |
| `نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب` | `nv_one_logger.core.time.TracingTimestamp` | دالة |
| `نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_إلى_جسون` | `nv_one_logger.core.time.TracingTimestamp.to_json` | دالة |
| `نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_فروم_جسون` | `nv_one_logger.core.time.TracingTimestamp.from_json` | دالة |
| `نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_فور_تيميستامب` | `nv_one_logger.core.time.TracingTimestamp.for_timestamp` | دالة |
| `نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_نو` | `nv_one_logger.core.time.TracingTimestamp.now` | دالة |
| `نف_واحد_لوجير_كور_وقت_تيمير` | `nv_one_logger.core.time.Timer` | دالة |
| `نف_واحد_لوجير_كور_وقت_تيمير_إيقاف` | `nv_one_logger.core.time.Timer.stop` | دالة |
| `نف_واحد_لوجير_كور_وقت_تيمير_بدء` | `nv_one_logger.core.time.Timer.start` | دالة |
| `نف_واحد_لوجير_كور_وقت_تيمير_ريسيت` | `nv_one_logger.core.time.Timer.reset` | دالة |
| `نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ` | `nv_one_logger.core.event.TelemetryDataError` | دالة |
| `نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_إلى_جسون` | `nv_one_logger.core.event.TelemetryDataError.to_json` | دالة |
| `نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_إنشاء` | `nv_one_logger.core.event.TelemetryDataError.create` | دالة |
| `نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_فروم_جسون` | `nv_one_logger.core.event.TelemetryDataError.from_json` | دالة |
| `نف_واحد_لوجير_كور_يفينت_خطأ_يفينت` | `nv_one_logger.core.event.ErrorEvent` | دالة |
| `نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_إلى_جسون` | `nv_one_logger.core.event.ErrorEvent.to_json` | دالة |
| `نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_إنشاء` | `nv_one_logger.core.event.ErrorEvent.create` | دالة |
| `نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_فروم_جسون` | `nv_one_logger.core.event.ErrorEvent.from_json` | دالة |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم` | `nv_one_logger.core.event.StandardEventAttributeName` | دالة |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم` | `nv_one_logger.core.event.StandardEventName` | دالة |
| `نف_واحد_لوجير_كور_يفينت_يفينت` | `nv_one_logger.core.event.Event` | دالة |
| `نف_واحد_لوجير_كور_يفينت_يفينت_إلى_جسون` | `nv_one_logger.core.event.Event.to_json` | دالة |
| `نف_واحد_لوجير_كور_يفينت_يفينت_إنشاء` | `nv_one_logger.core.event.Event.create` | دالة |
| `نف_واحد_لوجير_كور_يفينت_يفينت_فروم_جسون` | `nv_one_logger.core.event.Event.from_json` | دالة |
| `نف_واحد_لوجير_كور_يكسيبتيونس_اسيرت_ثات` | `nv_one_logger.core.exceptions.assert_that` | دالة |
| `نف_واحد_لوجير_كور_يكسيبتيونس_واحد_لوجير_خطأ` | `nv_one_logger.core.exceptions.OneLoggerError` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_تسجيل_جلب_لوجير` | `nv_one_logger.core.internal.logging.get_logger` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_ساف_يكسيكوتيون_استثناء_جوارد` | `nv_one_logger.core.internal.safe_execution.exception_guard` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_ساف_يكسيكوتيون_سافيلي_يكسيكوت` | `nv_one_logger.core.internal.safe_execution.safely_execute` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_سينجليتون_سينجليتون_ميتا` | `nv_one_logger.core.internal.singleton.SingletonMeta` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_سينجليتون_سينجليتون_ميتا_ينستانك` | `nv_one_logger.core.internal.singleton.SingletonMeta.instance` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جد_بيبروجيكت` | `nv_one_logger.core.internal.version.find_pyproject` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جلب_فيرسيون` | `nv_one_logger.core.internal.version.get_version` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جلب_فيرسيون_فروم_بيبروجيكت` | `nv_one_logger.core.internal.version.get_version_from_pyproject` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_متري_سوماريزير_متري_سوماريزير` | `nv_one_logger.core.internal.metric_summarizer.MetricSummarizer` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_متري_سوماريزير_متري_سوماريزير_أضف_قيمة` | `nv_one_logger.core.internal.metric_summarizer.MetricSummarizer.add_value` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير` | `nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_إيقاف` | `nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.stop` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_بدء` | `nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.start` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_ريسيت` | `nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.reset` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_وتيلس_باتش_فونكتيون` | `nv_one_logger.core.internal.utils.patch_function` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_وتيلس_باتش_ميثود` | `nv_one_logger.core.internal.utils.patch_method` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_وتيلس_تيمبوراريلي_موديفي_ينف` | `nv_one_logger.core.internal.utils.temporarily_modify_env` | دالة |
| `نف_واحد_لوجير_كور_ينتيرنال_وتيلس_يفالوات_قيمة` | `nv_one_logger.core.internal.utils.evaluate_value` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_أغلق` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.close` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_إيقاف` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_stop` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_بدء` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_start` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_telemetry_data_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_خطأ` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_يفينت` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_event` | دالة |
| `نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_ينيتياليز` | `nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.initialize` | دالة |
| `نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير` | `nv_one_logger.exporter.logger_exporter.LoggerExporter` | دالة |
| `نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير_ديسيرياليز_سجل` | `nv_one_logger.exporter.logger_exporter.LoggerExporter.deserialize_log` | دالة |
| `نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير_ينيتياليز` | `nv_one_logger.exporter.logger_exporter.LoggerExporter.initialize` | دالة |
| `نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير` | `nv_one_logger.exporter.file_exporter.FileExporter` | دالة |
| `نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير_أغلق` | `nv_one_logger.exporter.file_exporter.FileExporter.close` | دالة |
| `نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير_ينيتياليز` | `nv_one_logger.exporter.file_exporter.FileExporter.initialize` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير` | `nv_one_logger.exporter.export_config_manager.ExporterConfigManager` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_إنشاء_يكسبورتيرس_فروم_إعداد` | `nv_one_logger.exporter.export_config_manager.ExporterConfigManager.create_exporters_from_config` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_جينيرات_يكسبورت_إعداد` | `nv_one_logger.exporter.export_config_manager.ExporterConfigManager.generate_export_config` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير` | `nv_one_logger.exporter.exporter.BaseExporter` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_أغلق` | `nv_one_logger.exporter.exporter.BaseExporter.close` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_إيقاف` | `nv_one_logger.exporter.exporter.BaseExporter.export_stop` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_بدء` | `nv_one_logger.exporter.exporter.BaseExporter.export_start` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ` | `nv_one_logger.exporter.exporter.BaseExporter.export_telemetry_data_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_خطأ` | `nv_one_logger.exporter.exporter.BaseExporter.export_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_يفينت` | `nv_one_logger.exporter.exporter.BaseExporter.export_event` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_ينيتياليز` | `nv_one_logger.exporter.exporter.BaseExporter.initialize` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_إعداد_يكسبورتير_إعداد` | `nv_one_logger.exporter.exporter_config.ExporterConfig` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورت_خطأ` | `nv_one_logger.exporter.exporter.ExportError` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير` | `nv_one_logger.exporter.exporter.Exporter` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_أغلق` | `nv_one_logger.exporter.exporter.Exporter.close` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_إيقاف` | `nv_one_logger.exporter.exporter.Exporter.export_stop` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_بدء` | `nv_one_logger.exporter.exporter.Exporter.export_start` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ` | `nv_one_logger.exporter.exporter.Exporter.export_telemetry_data_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_خطأ` | `nv_one_logger.exporter.exporter.Exporter.export_error` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_يفينت` | `nv_one_logger.exporter.exporter.Exporter.export_event` | دالة |
| `نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_ينيتياليز` | `nv_one_logger.exporter.exporter.Exporter.initialize` | دالة |
| `نف_واحد_لوجير_يكسبورتير_ينتيرنال_ريكورد_نوع_ريكورد_نوع` | `nv_one_logger.exporter.internal.record_type.RecordType` | دالة |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_BATCH_ينفيرينك` | `nv_one_logger.api.telemetry_config.ApplicationType.BATCH_INFERENCE` | ثابت |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_DATA_بروسيسينج` | `nv_one_logger.api.telemetry_config.ApplicationType.DATA_PROCESSING` | ثابت |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_ترينينج` | `nv_one_logger.api.telemetry_config.ApplicationType.TRAINING` | ثابت |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_فاليداتيون` | `nv_one_logger.api.telemetry_config.ApplicationType.VALIDATION` | ثابت |
| `نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_ونلين_ينفيرينك` | `nv_one_logger.api.telemetry_config.ApplicationType.ONLINE_INFERENCE` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_BLUE` | `nv_one_logger.core.span.NVTXColor.BLUE` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_CYAN` | `nv_one_logger.core.span.NVTXColor.CYAN` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_DARK_GREEN` | `nv_one_logger.core.span.NVTXColor.DARK_GREEN` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_GREEN` | `nv_one_logger.core.span.NVTXColor.GREEN` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_RED` | `nv_one_logger.core.span.NVTXColor.RED` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_UNSET` | `nv_one_logger.core.span.NVTXColor.UNSET` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_WHITE` | `nv_one_logger.core.span.NVTXColor.WHITE` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_بوربل` | `nv_one_logger.core.span.NVTXColor.PURPLE` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_رابيدس` | `nv_one_logger.core.span.NVTXColor.RAPIDS` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_ورانج` | `nv_one_logger.core.span.NVTXColor.ORANGE` | ثابت |
| `نف_واحد_لوجير_كور_سبان_NVTX_كولور_يلو` | `nv_one_logger.core.span.NVTXColor.YELLOW` | ثابت |
| `نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم_NVTX_COLOR` | `nv_one_logger.core.span.StandardSpanAttributeName.NVTX_COLOR` | ثابت |
| `نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم_دوراتيون_MSEC` | `nv_one_logger.core.span.StandardSpanAttributeName.DURATION_MSEC` | ثابت |
| `نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اسم_ابليكاتيون` | `nv_one_logger.core.span.StandardSpanName.APPLICATION` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_ERROR_ميساج` | `nv_one_logger.core.event.StandardEventAttributeName.ERROR_MESSAGE` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_TYPE` | `nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_TYPE` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_تراسيباك` | `nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_TRACEBACK` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_ميساج` | `nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_MESSAGE` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_تيليميتري_DATA_ERROR_TYPE` | `nv_one_logger.core.event.StandardEventAttributeName.TELEMETRY_DATA_ERROR_TYPE` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_تيميستامب_MSEC` | `nv_one_logger.core.event.StandardEventAttributeName.TIMESTAMP_MSEC` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_ERROR` | `nv_one_logger.core.event.StandardEventName.ERROR` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_SPAN_START` | `nv_one_logger.core.event.StandardEventName.SPAN_START` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_SPAN_STOP` | `nv_one_logger.core.event.StandardEventName.SPAN_STOP` | ثابت |
| `نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_تيليميتري_DATA_ERROR` | `nv_one_logger.core.event.StandardEventName.TELEMETRY_DATA_ERROR` | ثابت |
| `نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_ENTRY_POINT_NAME` | `nv_one_logger.exporter.export_config_manager.ExporterConfigManager.ENTRY_POINT_NAME` | ثابت |
