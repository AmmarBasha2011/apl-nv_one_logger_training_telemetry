"""مولّد تلقائياً — مكتبة nv_one_logger_training_telemetry لـ APL.

مكتبة nv_one_logger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nv_one_logger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NV_ONE_LOGGER_TRAINING_TELEMETRY_FUNCS = {
    "نف_واحد_لوجير_ابي_إعداد_لوجير_إعداد": "nv_one_logger.api.config.LoggerConfig",
    "نف_واحد_لوجير_ابي_إعداد_لوجير_إعداد_فاليدات_إعداد": "nv_one_logger.api.config.LoggerConfig.validate_config",
    "نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد": "nv_one_logger.api.config.OneLoggerConfig",
    "نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد_ابلي_خطأ_هاندلينج_ديفاولتس": "nv_one_logger.api.config.OneLoggerConfig.apply_error_handling_defaults",
    "نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_إعداد_فاليدات_إعداد": "nv_one_logger.api.config.OneLoggerConfig.validate_config",
    "نف_واحد_لوجير_ابي_إعداد_واحد_لوجير_خطأ_هاندلينج_ستراتيجي": "nv_one_logger.api.config.OneLoggerErrorHandlingStrategy",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع": "nv_one_logger.api.telemetry_config.ApplicationType",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_تيليميتري_إعداد": "nv_one_logger.api.telemetry_config.TelemetryConfig",
    "نف_واحد_لوجير_ابي_تيميد_سبان_تيميد_سبان": "nv_one_logger.api.timed_span.timed_span",
    "نف_واحد_لوجير_ابي_تيميد_سبان_جلب_ريكوردير": "nv_one_logger.api.timed_span.get_recorder",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير": "nv_one_logger.api.recorder.Recorder",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_أغلق": "nv_one_logger.api.recorder.Recorder.close",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_إيقاف": "nv_one_logger.api.recorder.Recorder.stop",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_بدء": "nv_one_logger.api.recorder.Recorder.start",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_تيليميتري_بيانات_خطأ": "nv_one_logger.api.recorder.Recorder.telemetry_data_error",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_خطأ": "nv_one_logger.api.recorder.Recorder.error",
    "نف_واحد_لوجير_ابي_ريكوردير_ريكوردير_يفينت": "nv_one_logger.api.recorder.Recorder.event",
    "نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير": "nv_one_logger.api.one_logger_provider.OneLoggerProvider",
    "نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير_فورك_ديسابل_تسجيل": "nv_one_logger.api.one_logger_provider.OneLoggerProvider.force_disable_logging",
    "نف_واحد_لوجير_ابي_واحد_لوجير_بروفيدير_واحد_لوجير_بروفيدير_كونفيجور": "nv_one_logger.api.one_logger_provider.OneLoggerProvider.configure",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير": "nv_one_logger.recorder.default_recorder.DefaultRecorder",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_أغلق": "nv_one_logger.recorder.default_recorder.DefaultRecorder.close",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_إيقاف": "nv_one_logger.recorder.default_recorder.DefaultRecorder.stop",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_بدء": "nv_one_logger.recorder.default_recorder.DefaultRecorder.start",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_تيليميتري_بيانات_خطأ": "nv_one_logger.recorder.default_recorder.DefaultRecorder.telemetry_data_error",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_جلب_اكتيف_سبانس_حسب_اسم": "nv_one_logger.recorder.default_recorder.DefaultRecorder.get_active_spans_by_name",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_خطأ": "nv_one_logger.recorder.default_recorder.DefaultRecorder.error",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_افتراضي_ريكوردير_يفينت": "nv_one_logger.recorder.default_recorder.DefaultRecorder.event",
    "نف_واحد_لوجير_ريكوردير_افتراضي_ريكوردير_يكسبورت_كوستوميزاتيون_نمط": "nv_one_logger.recorder.default_recorder.ExportCustomizationMode",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوت": "nv_one_logger.core.attributes.Attribute",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس": "nv_one_logger.core.attributes.Attributes",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف": "nv_one_logger.core.attributes.Attributes.add",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف_اتريبوت": "nv_one_logger.core.attributes.Attributes.add_attribute",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_أضف_اتريبوتيس": "nv_one_logger.core.attributes.Attributes.add_attributes",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_إلى_جسون": "nv_one_logger.core.attributes.Attributes.to_json",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_صحيح_قيمة": "nv_one_logger.core.attributes.Attributes.get_int_value",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_عشري_قيمة": "nv_one_logger.core.attributes.Attributes.get_float_value",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_منطقي_قيمة": "nv_one_logger.core.attributes.Attributes.get_bool_value",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_جلب_نص_قيمة": "nv_one_logger.core.attributes.Attributes.get_str_value",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_فروم_جسون": "nv_one_logger.core.attributes.Attributes.from_json",
    "نف_واحد_لوجير_كور_اتريبوتيس_اتريبوتيس_ميرج": "nv_one_logger.core.attributes.Attributes.merge",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور": "nv_one_logger.core.span.NVTXColor",
    "نف_واحد_لوجير_كور_سبان_سبان": "nv_one_logger.core.span.Span",
    "نف_واحد_لوجير_كور_سبان_سبان_أضف_اتريبوت": "nv_one_logger.core.span.Span.add_attribute",
    "نف_واحد_لوجير_كور_سبان_سبان_أضف_اتريبوتيس": "nv_one_logger.core.span.Span.add_attributes",
    "نف_واحد_لوجير_كور_سبان_سبان_أضف_يفينت": "nv_one_logger.core.span.Span.add_event",
    "نف_واحد_لوجير_كور_سبان_سبان_إلى_جسون": "nv_one_logger.core.span.Span.to_json",
    "نف_واحد_لوجير_كور_سبان_سبان_إنشاء": "nv_one_logger.core.span.Span.create",
    "نف_واحد_لوجير_كور_سبان_سبان_إيقاف": "nv_one_logger.core.span.Span.stop",
    "نف_واحد_لوجير_كور_سبان_سبان_دوراتيون_مسيك": "nv_one_logger.core.span.Span.duration_msec",
    "نف_واحد_لوجير_كور_سبان_سبان_فروم_جسون": "nv_one_logger.core.span.Span.from_json",
    "نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم": "nv_one_logger.core.span.StandardSpanAttributeName",
    "نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اسم": "nv_one_logger.core.span.StandardSpanName",
    "نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب": "nv_one_logger.core.time.TracingTimestamp",
    "نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_إلى_جسون": "nv_one_logger.core.time.TracingTimestamp.to_json",
    "نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_فروم_جسون": "nv_one_logger.core.time.TracingTimestamp.from_json",
    "نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_فور_تيميستامب": "nv_one_logger.core.time.TracingTimestamp.for_timestamp",
    "نف_واحد_لوجير_كور_وقت_تراسينج_تيميستامب_نو": "nv_one_logger.core.time.TracingTimestamp.now",
    "نف_واحد_لوجير_كور_وقت_تيمير": "nv_one_logger.core.time.Timer",
    "نف_واحد_لوجير_كور_وقت_تيمير_إيقاف": "nv_one_logger.core.time.Timer.stop",
    "نف_واحد_لوجير_كور_وقت_تيمير_بدء": "nv_one_logger.core.time.Timer.start",
    "نف_واحد_لوجير_كور_وقت_تيمير_ريسيت": "nv_one_logger.core.time.Timer.reset",
    "نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ": "nv_one_logger.core.event.TelemetryDataError",
    "نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_إلى_جسون": "nv_one_logger.core.event.TelemetryDataError.to_json",
    "نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_إنشاء": "nv_one_logger.core.event.TelemetryDataError.create",
    "نف_واحد_لوجير_كور_يفينت_تيليميتري_بيانات_خطأ_فروم_جسون": "nv_one_logger.core.event.TelemetryDataError.from_json",
    "نف_واحد_لوجير_كور_يفينت_خطأ_يفينت": "nv_one_logger.core.event.ErrorEvent",
    "نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_إلى_جسون": "nv_one_logger.core.event.ErrorEvent.to_json",
    "نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_إنشاء": "nv_one_logger.core.event.ErrorEvent.create",
    "نف_واحد_لوجير_كور_يفينت_خطأ_يفينت_فروم_جسون": "nv_one_logger.core.event.ErrorEvent.from_json",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم": "nv_one_logger.core.event.StandardEventAttributeName",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم": "nv_one_logger.core.event.StandardEventName",
    "نف_واحد_لوجير_كور_يفينت_يفينت": "nv_one_logger.core.event.Event",
    "نف_واحد_لوجير_كور_يفينت_يفينت_إلى_جسون": "nv_one_logger.core.event.Event.to_json",
    "نف_واحد_لوجير_كور_يفينت_يفينت_إنشاء": "nv_one_logger.core.event.Event.create",
    "نف_واحد_لوجير_كور_يفينت_يفينت_فروم_جسون": "nv_one_logger.core.event.Event.from_json",
    "نف_واحد_لوجير_كور_يكسيبتيونس_اسيرت_ثات": "nv_one_logger.core.exceptions.assert_that",
    "نف_واحد_لوجير_كور_يكسيبتيونس_واحد_لوجير_خطأ": "nv_one_logger.core.exceptions.OneLoggerError",
    "نف_واحد_لوجير_كور_ينتيرنال_تسجيل_جلب_لوجير": "nv_one_logger.core.internal.logging.get_logger",
    "نف_واحد_لوجير_كور_ينتيرنال_ساف_يكسيكوتيون_استثناء_جوارد": "nv_one_logger.core.internal.safe_execution.exception_guard",
    "نف_واحد_لوجير_كور_ينتيرنال_ساف_يكسيكوتيون_سافيلي_يكسيكوت": "nv_one_logger.core.internal.safe_execution.safely_execute",
    "نف_واحد_لوجير_كور_ينتيرنال_سينجليتون_سينجليتون_ميتا": "nv_one_logger.core.internal.singleton.SingletonMeta",
    "نف_واحد_لوجير_كور_ينتيرنال_سينجليتون_سينجليتون_ميتا_ينستانك": "nv_one_logger.core.internal.singleton.SingletonMeta.instance",
    "نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جد_بيبروجيكت": "nv_one_logger.core.internal.version.find_pyproject",
    "نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جلب_فيرسيون": "nv_one_logger.core.internal.version.get_version",
    "نف_واحد_لوجير_كور_ينتيرنال_فيرسيون_جلب_فيرسيون_فروم_بيبروجيكت": "nv_one_logger.core.internal.version.get_version_from_pyproject",
    "نف_واحد_لوجير_كور_ينتيرنال_متري_سوماريزير_متري_سوماريزير": "nv_one_logger.core.internal.metric_summarizer.MetricSummarizer",
    "نف_واحد_لوجير_كور_ينتيرنال_متري_سوماريزير_متري_سوماريزير_أضف_قيمة": "nv_one_logger.core.internal.metric_summarizer.MetricSummarizer.add_value",
    "نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير": "nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer",
    "نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_إيقاف": "nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.stop",
    "نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_بدء": "nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.start",
    "نف_واحد_لوجير_كور_ينتيرنال_مولتي_نافذة_تيمير_مولتي_نافذة_تيمير_ريسيت": "nv_one_logger.core.internal.multi_window_timer.MultiWindowTimer.reset",
    "نف_واحد_لوجير_كور_ينتيرنال_وتيلس_باتش_فونكتيون": "nv_one_logger.core.internal.utils.patch_function",
    "نف_واحد_لوجير_كور_ينتيرنال_وتيلس_باتش_ميثود": "nv_one_logger.core.internal.utils.patch_method",
    "نف_واحد_لوجير_كور_ينتيرنال_وتيلس_تيمبوراريلي_موديفي_ينف": "nv_one_logger.core.internal.utils.temporarily_modify_env",
    "نف_واحد_لوجير_كور_ينتيرنال_وتيلس_يفالوات_قيمة": "nv_one_logger.core.internal.utils.evaluate_value",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_أغلق": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.close",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_إيقاف": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_stop",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_بدء": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_start",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_telemetry_data_error",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_خطأ": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_error",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_يكسبورت_يفينت": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.export_event",
    "نف_واحد_لوجير_يكسبورتير_أساس_جسون_يكسبورتير_أساس_جسون_يكسبورتير_ينيتياليز": "nv_one_logger.exporter.base_json_exporter.BaseJsonExporter.initialize",
    "نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير": "nv_one_logger.exporter.logger_exporter.LoggerExporter",
    "نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير_ديسيرياليز_سجل": "nv_one_logger.exporter.logger_exporter.LoggerExporter.deserialize_log",
    "نف_واحد_لوجير_يكسبورتير_لوجير_يكسبورتير_لوجير_يكسبورتير_ينيتياليز": "nv_one_logger.exporter.logger_exporter.LoggerExporter.initialize",
    "نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير": "nv_one_logger.exporter.file_exporter.FileExporter",
    "نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير_أغلق": "nv_one_logger.exporter.file_exporter.FileExporter.close",
    "نف_واحد_لوجير_يكسبورتير_ملف_يكسبورتير_ملف_يكسبورتير_ينيتياليز": "nv_one_logger.exporter.file_exporter.FileExporter.initialize",
    "نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير": "nv_one_logger.exporter.export_config_manager.ExporterConfigManager",
    "نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_إنشاء_يكسبورتيرس_فروم_إعداد": "nv_one_logger.exporter.export_config_manager.ExporterConfigManager.create_exporters_from_config",
    "نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_جينيرات_يكسبورت_إعداد": "nv_one_logger.exporter.export_config_manager.ExporterConfigManager.generate_export_config",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير": "nv_one_logger.exporter.exporter.BaseExporter",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_أغلق": "nv_one_logger.exporter.exporter.BaseExporter.close",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_إيقاف": "nv_one_logger.exporter.exporter.BaseExporter.export_stop",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_بدء": "nv_one_logger.exporter.exporter.BaseExporter.export_start",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ": "nv_one_logger.exporter.exporter.BaseExporter.export_telemetry_data_error",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_خطأ": "nv_one_logger.exporter.exporter.BaseExporter.export_error",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_يكسبورت_يفينت": "nv_one_logger.exporter.exporter.BaseExporter.export_event",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_أساس_يكسبورتير_ينيتياليز": "nv_one_logger.exporter.exporter.BaseExporter.initialize",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_إعداد_يكسبورتير_إعداد": "nv_one_logger.exporter.exporter_config.ExporterConfig",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورت_خطأ": "nv_one_logger.exporter.exporter.ExportError",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير": "nv_one_logger.exporter.exporter.Exporter",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_أغلق": "nv_one_logger.exporter.exporter.Exporter.close",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_إيقاف": "nv_one_logger.exporter.exporter.Exporter.export_stop",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_بدء": "nv_one_logger.exporter.exporter.Exporter.export_start",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_تيليميتري_بيانات_خطأ": "nv_one_logger.exporter.exporter.Exporter.export_telemetry_data_error",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_خطأ": "nv_one_logger.exporter.exporter.Exporter.export_error",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_يكسبورت_يفينت": "nv_one_logger.exporter.exporter.Exporter.export_event",
    "نف_واحد_لوجير_يكسبورتير_يكسبورتير_يكسبورتير_ينيتياليز": "nv_one_logger.exporter.exporter.Exporter.initialize",
    "نف_واحد_لوجير_يكسبورتير_ينتيرنال_ريكورد_نوع_ريكورد_نوع": "nv_one_logger.exporter.internal.record_type.RecordType",
}

NV_ONE_LOGGER_TRAINING_TELEMETRY_CONSTS = {
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_BATCH_ينفيرينك": "nv_one_logger.api.telemetry_config.ApplicationType.BATCH_INFERENCE",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_DATA_بروسيسينج": "nv_one_logger.api.telemetry_config.ApplicationType.DATA_PROCESSING",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_ترينينج": "nv_one_logger.api.telemetry_config.ApplicationType.TRAINING",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_فاليداتيون": "nv_one_logger.api.telemetry_config.ApplicationType.VALIDATION",
    "نف_واحد_لوجير_ابي_تيليميتري_إعداد_ابليكاتيون_نوع_ونلين_ينفيرينك": "nv_one_logger.api.telemetry_config.ApplicationType.ONLINE_INFERENCE",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_BLUE": "nv_one_logger.core.span.NVTXColor.BLUE",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_CYAN": "nv_one_logger.core.span.NVTXColor.CYAN",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_DARK_GREEN": "nv_one_logger.core.span.NVTXColor.DARK_GREEN",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_GREEN": "nv_one_logger.core.span.NVTXColor.GREEN",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_RED": "nv_one_logger.core.span.NVTXColor.RED",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_UNSET": "nv_one_logger.core.span.NVTXColor.UNSET",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_WHITE": "nv_one_logger.core.span.NVTXColor.WHITE",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_بوربل": "nv_one_logger.core.span.NVTXColor.PURPLE",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_رابيدس": "nv_one_logger.core.span.NVTXColor.RAPIDS",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_ورانج": "nv_one_logger.core.span.NVTXColor.ORANGE",
    "نف_واحد_لوجير_كور_سبان_NVTX_كولور_يلو": "nv_one_logger.core.span.NVTXColor.YELLOW",
    "نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم_NVTX_COLOR": "nv_one_logger.core.span.StandardSpanAttributeName.NVTX_COLOR",
    "نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اتريبوت_اسم_دوراتيون_MSEC": "nv_one_logger.core.span.StandardSpanAttributeName.DURATION_MSEC",
    "نف_واحد_لوجير_كور_سبان_ستاندارد_سبان_اسم_ابليكاتيون": "nv_one_logger.core.span.StandardSpanName.APPLICATION",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_ERROR_ميساج": "nv_one_logger.core.event.StandardEventAttributeName.ERROR_MESSAGE",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_TYPE": "nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_TYPE",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_تراسيباك": "nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_TRACEBACK",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_استثناء_ميساج": "nv_one_logger.core.event.StandardEventAttributeName.EXCEPTION_MESSAGE",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_تيليميتري_DATA_ERROR_TYPE": "nv_one_logger.core.event.StandardEventAttributeName.TELEMETRY_DATA_ERROR_TYPE",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اتريبوت_اسم_تيميستامب_MSEC": "nv_one_logger.core.event.StandardEventAttributeName.TIMESTAMP_MSEC",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_ERROR": "nv_one_logger.core.event.StandardEventName.ERROR",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_SPAN_START": "nv_one_logger.core.event.StandardEventName.SPAN_START",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_SPAN_STOP": "nv_one_logger.core.event.StandardEventName.SPAN_STOP",
    "نف_واحد_لوجير_كور_يفينت_ستاندارد_يفينت_اسم_تيليميتري_DATA_ERROR": "nv_one_logger.core.event.StandardEventName.TELEMETRY_DATA_ERROR",
    "نف_واحد_لوجير_يكسبورتير_يكسبورت_إعداد_ماناجير_يكسبورتير_إعداد_ماناجير_ENTRY_POINT_NAME": "nv_one_logger.exporter.export_config_manager.ExporterConfigManager.ENTRY_POINT_NAME",
}

IMPORT_MODULES = ['nv_one_logger', 'nv_one_logger.api.config', 'nv_one_logger.api.one_logger_provider', 'nv_one_logger.api.recorder', 'nv_one_logger.api.telemetry_config', 'nv_one_logger.api.timed_span', 'nv_one_logger.core.attributes', 'nv_one_logger.core.event', 'nv_one_logger.core.exceptions', 'nv_one_logger.core.internal.logging', 'nv_one_logger.core.internal.metric_summarizer', 'nv_one_logger.core.internal.multi_window_timer', 'nv_one_logger.core.internal.safe_execution', 'nv_one_logger.core.internal.singleton', 'nv_one_logger.core.internal.utils', 'nv_one_logger.core.internal.version', 'nv_one_logger.core.span', 'nv_one_logger.core.time', 'nv_one_logger.exporter.base_json_exporter', 'nv_one_logger.exporter.export_config_manager', 'nv_one_logger.exporter.exporter', 'nv_one_logger.exporter.exporter_config', 'nv_one_logger.exporter.file_exporter', 'nv_one_logger.exporter.internal.record_type', 'nv_one_logger.exporter.logger_exporter', 'nv_one_logger.recorder.default_recorder']
IMPORT_CHECK = r"(?<![\w.])(?:nv_one_logger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NV_ONE_LOGGER_TRAINING_TELEMETRY_HELP = [
    "# nv_one_logger_training_telemetry - مكتبة nv_one_logger للغة APL",
]

_NV_ONE_LOGGER_TRAINING_TELEMETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nv_one_logger_training_telemetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NV_ONE_LOGGER_TRAINING_TELEMETRY_CONSTS:
        return NV_ONE_LOGGER_TRAINING_TELEMETRY_CONSTS[word]
    if word in NV_ONE_LOGGER_TRAINING_TELEMETRY_FUNCS:
        return NV_ONE_LOGGER_TRAINING_TELEMETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NV_ONE_LOGGER_TRAINING_TELEMETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NV_ONE_LOGGER_TRAINING_TELEMETRY_TOKEN.sub(_nv_one_logger_training_telemetry_replace, text)
