"""مولّد تلقائياً — مكتبة pytest_testmon لـ APL.

مكتبة testmon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية testmon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_TESTMON_FUNCS = {
    "تيستمون_بروسيس_كود_إلى_سيجنيد": "testmon.process_code.to_signed",
    "تيستمون_بروسيس_كود_إنشاء_فينجيربرينت": "testmon.process_code.create_fingerprint",
    "تيستمون_بروسيس_كود_إنشاء_فينجيربرينت_ساورك": "testmon.process_code.create_fingerprint_source",
    "تيستمون_بروسيس_كود_اقرأ_ساورك_شا": "testmon.process_code.read_source_sha",
    "تيستمون_بروسيس_كود_بلوب_إلى_تشيكسومس": "testmon.process_code.blob_to_checksums",
    "تيستمون_بروسيس_كود_بلوك": "testmon.process_code.Block",
    "تيستمون_بروسيس_كود_تشيكسومس_إلى_بلوب": "testmon.process_code.checksums_to_blob",
    "تيستمون_بروسيس_كود_جلب_ساورك_شا": "testmon.process_code.get_source_sha",
    "تيستمون_بروسيس_كود_ديبوج_بلوب_إلى_كود": "testmon.process_code.debug_blob_to_code",
    "تيستمون_بروسيس_كود_ديبوج_كود_إلى_بلوب": "testmon.process_code.debug_code_to_blob",
    "تيستمون_بروسيس_كود_ديبوج_ينكود_أسطر": "testmon.process_code.debug_encode_lines",
    "تيستمون_بروسيس_كود_طابق_فينجيربرينت": "testmon.process_code.match_fingerprint",
    "تيستمون_بروسيس_كود_طابق_فينجيربرينت_ساورك": "testmon.process_code.match_fingerprint_source",
    "تيستمون_بروسيس_كود_مودول": "testmon.process_code.Module",
    "تيستمون_بروسيس_كود_مودول_فرّغ_اند_بلوك": "testmon.process_code.Module.dump_and_block",
    "تيستمون_بروسيس_كود_ميثودس_إلى_تشيكسومس": "testmon.process_code.methods_to_checksums",
    "تيستمون_بروسيس_كود_نونكاتشيد_جلب_فيليس_شاس": "testmon.process_code.noncached_get_files_shas",
    "تيستمون_بيتيست_تيستمون_بيتيست_ادوبتيون": "testmon.pytest_testmon.pytest_addoption",
    "تيستمون_بيتيست_تيستمون_بيتيست_ريبورت_هيدير": "testmon.pytest_testmon.pytest_report_header",
    "تيستمون_بيتيست_تيستمون_بيتيست_كونفيجور": "testmon.pytest_testmon.pytest_configure",
    "تيستمون_بيتيست_تيستمون_بيتيست_ونكونفيجور": "testmon.pytest_testmon.pytest_unconfigure",
    "تيستمون_بيتيست_تيستمون_تشانجيد_ميساج": "testmon.pytest_testmon.changed_message",
    "تيستمون_بيتيست_تيستمون_تيستمون_خيارات": "testmon.pytest_testmon.testmon_options",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت": "testmon.pytest_testmon.TestmonSelect",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_تيرمينال_سوماري": "testmon.pytest_testmon.TestmonSelect.pytest_terminal_summary",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_سيسيونفينيش": "testmon.pytest_testmon.TestmonSelect.pytest_sessionfinish",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_كوليكتيون_موديفيتيمس": "testmon.pytest_testmon.TestmonSelect.pytest_collection_modifyitems",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_كيبورد_ينتيروبت": "testmon.pytest_testmon.TestmonSelect.pytest_keyboard_interrupt",
    "تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_يجنور_كوليكت": "testmon.pytest_testmon.TestmonSelect.pytest_ignore_collect",
    "تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن": "testmon.pytest_testmon.TestmonXdistSync",
    "تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن_بيتيست_كسديست_نود_كوليكتيون_فينيشيد": "testmon.pytest_testmon.TestmonXdistSync.pytest_xdist_node_collection_finished",
    "تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن_بيتيست_كونفيجور_نود": "testmon.pytest_testmon.TestmonXdistSync.pytest_configure_node",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت": "testmon.pytest_testmon.TestmonCollect",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_بيكوليكت_ماكيتيم": "testmon.pytest_testmon.TestmonCollect.pytest_pycollect_makeitem",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_بروتوكول": "testmon.pytest_testmon.TestmonCollect.pytest_runtest_protocol",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_لوجريبورت": "testmon.pytest_testmon.TestmonCollect.pytest_runtest_logreport",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_ماكيريبورت": "testmon.pytest_testmon.TestmonCollect.pytest_runtest_makereport",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_سيسيونفينيش": "testmon.pytest_testmon.TestmonCollect.pytest_sessionfinish",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_كوليكتيون_موديفيتيمس": "testmon.pytest_testmon.TestmonCollect.pytest_collection_modifyitems",
    "تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_كيبورد_ينتيروبت": "testmon.pytest_testmon.TestmonCollect.pytest_keyboard_interrupt",
    "تيستمون_بيتيست_تيستمون_جلب_رونينج_اس": "testmon.pytest_testmon.get_running_as",
    "تيستمون_بيتيست_تيستمون_رتّب_عناصر_حسب_دوراتيون": "testmon.pytest_testmon.sort_items_by_duration",
    "تيستمون_بيتيست_تيستمون_ريجيستير_بلوجينس": "testmon.pytest_testmon.register_plugins",
    "تيستمون_بيتيست_تيستمون_فاك_عنصر_فروم_تيستمون": "testmon.pytest_testmon.FakeItemFromTestmon",
    "تيستمون_بيتيست_تيستمون_فورمات_وقت_سافيد": "testmon.pytest_testmon.format_time_saved",
    "تيستمون_بيتيست_تيستمون_ينيت_تيستمون_بيانات": "testmon.pytest_testmon.init_testmon_data",
    "تيستمون_ترانسبورتس_ترانسبورت": "testmon.transports.Transport",
    "تيستمون_ترانسبورتس_ترانسبورت_أدرج_تيست_ملف_فبس": "testmon.transports.Transport.insert_test_file_fps",
    "تيستمون_ترانسبورتس_ترانسبورت_أغلق": "testmon.transports.Transport.close",
    "تيستمون_ترانسبورتس_ترانسبورت_احذف_تيست_يكسيكوتيونس": "testmon.transports.Transport.delete_test_executions",
    "تيستمون_ترانسبورتس_ترانسبورت_فينيش_يكسيكوتيون": "testmon.transports.Transport.finish_execution",
    "تيستمون_ترانسبورتس_ترانسبورت_ونكنون_تيستس": "testmon.transports.Transport.unknown_tests",
    "تيستمون_ترانسبورتس_ترانسبورتس": "testmon.transports.Transports",
    "تيستمون_ترانسبورتس_ترانسبورتس_أدرج_تيست_ملف_فبس": "testmon.transports.Transports.insert_test_file_fps",
    "تيستمون_ترانسبورتس_ترانسبورتس_أدرج_تيستس_ونكنون_إلى_ميرورس": "testmon.transports.Transports.insert_tests_unknown_to_mirrors",
    "تيستمون_ترانسبورتس_ترانسبورتس_أغلق": "testmon.transports.Transports.close",
    "تيستمون_ترانسبورتس_ترانسبورتس_احذف_تيست_يكسيكوتيونس": "testmon.transports.Transports.delete_test_executions",
    "تيستمون_ترانسبورتس_ترانسبورتس_فينيش_يكسيكوتيون": "testmon.transports.Transports.finish_execution",
    "تيستمون_تيستمون_كور_بروسيس_نتيجة": "testmon.testmon_core.process_result",
    "تيستمون_تيستمون_كور_تشيك_فشا": "testmon.testmon_core.check_fsha",
    "تيستمون_تيستمون_كور_تشيك_فينجيربرينت": "testmon.testmon_core.check_fingerprint",
    "تيستمون_تيستمون_كور_تشيك_متيم": "testmon.testmon_core.check_mtime",
    "تيستمون_تيستمون_كور_تيستمون_استثناء": "testmon.testmon_core.TestmonException",
    "تيستمون_تيستمون_كور_تيستمون_بيانات": "testmon.testmon_core.TestmonData",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_أغلق_كونيكتيون": "testmon.testmon_core.TestmonData.close_connection",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_تزامن_دب_فس_تيستس": "testmon.testmon_core.TestmonData.sync_db_fs_tests",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_جلب_تيستس_فينجيربرينتس": "testmon.testmon_core.TestmonData.get_tests_fingerprints",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_ديتيرمين_ستابل": "testmon.testmon_core.TestmonData.determine_stable",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_ساف_تيست_يكسيكوتيون_ملف_فبس": "testmon.testmon_core.TestmonData.save_test_execution_file_fps",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_فور_لوكال_شغّل": "testmon.testmon_core.TestmonData.for_local_run",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_فور_وركير": "testmon.testmon_core.TestmonData.for_worker",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_فيتش_سافينج_إحصاءات": "testmon.testmon_core.TestmonData.fetch_saving_stats",
    "تيستمون_تيستمون_كور_تيستمون_بيانات_فينيش_يكسيكوتيون": "testmon.testmon_core.TestmonData.finish_execution",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور": "testmon.testmon_core.TestmonCollector",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_أغلق": "testmon.testmon_core.TestmonCollector.close",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_إيقاف_كوف": "testmon.testmon_core.TestmonCollector.stop_cov",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_بدء_تيستمون": "testmon.testmon_core.TestmonCollector.start_testmon",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_بدء_كوف": "testmon.testmon_core.TestmonCollector.start_cov",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_تجاهل_كورينت": "testmon.testmon_core.TestmonCollector.discard_current",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_جلب_باتش_كوفيراج_بيانات": "testmon.testmon_core.TestmonCollector.get_batch_coverage_data",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_جلب_نوديس_فيليس_أسطر": "testmon.testmon_core.TestmonCollector.get_nodes_files_lines",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_سيتوب_سوبروسيس": "testmon.testmon_core.TestmonCollector.setup_subprocess",
    "تيستمون_تيستمون_كور_تيستمون_كوليكتور_سيتوب_كوفيراج": "testmon.testmon_core.TestmonCollector.setup_coverage",
    "تيستمون_تيستمون_كور_جلب_بيانات_ملف_مسار": "testmon.testmon_core.get_data_file_path",
    "تيستمون_تيستمون_كور_جلب_تيست_يكسيكوتيون_كلاس_اسم": "testmon.testmon_core.get_test_execution_class_name",
    "تيستمون_تيستمون_كور_جلب_تيست_يكسيكوتيون_مودول_اسم": "testmon.testmon_core.get_test_execution_module_name",
    "تيستمون_تيستمون_كور_جلب_جديد_متيميس": "testmon.testmon_core.get_new_mtimes",
    "تيستمون_تيستمون_كور_ريموت_DB": "testmon.testmon_core.RemoteDB",
    "تيستمون_تيستمون_كور_ريموت_DB_أغلق": "testmon.testmon_core.RemoteDB.close",
    "تيستمون_تيستمون_كور_ريموت_DB_وس": "testmon.testmon_core.RemoteDB.use",
    "تيستمون_تيستمون_كور_ساورك_تري": "testmon.testmon_core.SourceTree",
    "تيستمون_تيستمون_كور_ساورك_تري_جلب_ملف": "testmon.testmon_core.SourceTree.get_file",
    "تيستمون_تيستمون_كور_فورك_كونتيكست_كابابل_كور": "testmon.testmon_core.force_context_capable_core",
    "تيستمون_تيستمون_كور_قسّم_صفّي": "testmon.testmon_core.split_filter",
    "تيستمون_تيستمون_كور_كوليكت_مهاشيس": "testmon.testmon_core.collect_mhashes",
    "تيستمون_تيستمون_كور_مهلة_ترانسبورت": "testmon.testmon_core.timeout_transport",
    "تيستمون_تيستمون_كور_نوت_شغّل_يت": "testmon.testmon_core.not_run_yet",
    "تيستمون_تيستمون_كور_هل_بيثون_ملف": "testmon.testmon_core.is_python_file",
    "تيستمون_تيستمون_كور_هوم_ملف": "testmon.testmon_core.home_file",
    "تيستمون_تيستمون_كور_يفال_ينفيرونمينت": "testmon.testmon_core.eval_environment",
    "تيستمون_دب_DB": "testmon.db.DB",
    "تيستمون_دب_DB_أدرج_تيست_ملف_فبس": "testmon.db.DB.insert_test_file_fps",
    "تيستمون_دب_DB_أدرج_ينتو_سويت_فيليس_فشاس": "testmon.db.DB.insert_into_suite_files_fshas",
    "تيستمون_دب_DB_أغلق": "testmon.db.DB.close",
    "تيستمون_دب_DB_احذف_تيست_يكسيكوتيونس": "testmon.db.DB.delete_test_executions",
    "تيستمون_دب_DB_احذف_فيليناميس": "testmon.db.DB.delete_filenames",
    "تيستمون_دب_DB_اكتب_اتريبوت": "testmon.db.DB.write_attribute",
    "تيستمون_دب_DB_حدّث_سافينج_إحصاءات": "testmon.db.DB.update_saving_stats",
    "تيستمون_دب_DB_حدّث_متيميس": "testmon.db.DB.update_mtimes",
    "تيستمون_دب_DB_ديتيرمين_تيستس": "testmon.db.DB.determine_tests",
    "تيستمون_دب_DB_فاكوم_ملف_فب": "testmon.db.DB.vacuum_file_fp",
    "تيستمون_دب_DB_فيتش_اتريبوت": "testmon.db.DB.fetch_attribute",
    "تيستمون_دب_DB_فيتش_تشانجيد_ملف_بيانات": "testmon.db.DB.fetch_changed_file_data",
    "تيستمون_دب_DB_فيتش_سافينج_إحصاءات": "testmon.db.DB.fetch_saving_stats",
    "تيستمون_دب_DB_فيتش_كورينت_شغّل_إحصاءات": "testmon.db.DB.fetch_current_run_stats",
    "تيستمون_دب_DB_فيتش_ور_إنشاء_ملف_فب": "testmon.db.DB.fetch_or_create_file_fp",
    "تيستمون_دب_DB_فيتش_ور_إنشاء_ينفيرونمينت": "testmon.db.DB.fetch_or_create_environment",
    "تيستمون_دب_DB_فيتش_ونكنون_فيليس": "testmon.db.DB.fetch_unknown_files",
    "تيستمون_دب_DB_فيرسيون_كومباتيبيليتي": "testmon.db.DB.version_compatibility",
    "تيستمون_دب_DB_فيليناميس": "testmon.db.DB.filenames",
    "تيستمون_دب_DB_فيليناميس_فينجيربرينتس": "testmon.db.DB.filenames_fingerprints",
    "تيستمون_دب_DB_فينيش_يكسيكوتيون": "testmon.db.DB.finish_execution",
    "تيستمون_دب_DB_كل_تيست_يكسيكوتيونس": "testmon.db.DB.all_test_executions",
    "تيستمون_دب_DB_كل_فيليناميس": "testmon.db.DB.all_filenames",
    "تيستمون_دب_DB_ينكريمينت_اتريبوتيس": "testmon.db.DB.increment_attributes",
    "تيستمون_دب_DB_ينيت_تابليس": "testmon.db.DB.init_tables",
    "تيستمون_دب_DB_ينيتيات_يكسيكوتيون": "testmon.db.DB.initiate_execution",
    "تيستمون_دب_تشانجيد_ملف_بيانات": "testmon.db.ChangedFileData",
    "تيستمون_دب_تشيك_بيانات_فيرسيون": "testmon.db.check_data_version",
    "تيستمون_دب_تشيك_فينجيربرينت_دب": "testmon.db.check_fingerprint_db",
    "تيستمون_دب_تيستمون_دب_استثناء": "testmon.db.TestmonDbException",
    "تيستمون_دب_كونيكت": "testmon.db.connect",
    "تيستمون_دب_كونيكتيون_خيارات": "testmon.db.connection_options",
    "تيستمون_كومون_أسقط_باتش_فيرسيون": "testmon.common.drop_patch_version",
    "تيستمون_كومون_جلب_سيستيم_باكاجيس": "testmon.common.get_system_packages",
    "تيستمون_كومون_جلب_سيستيم_باكاجيس_راو": "testmon.common.get_system_packages_raw",
    "تيستمون_كومون_جلب_لوجير": "testmon.common.get_logger",
    "تيستمون_كومون_جيت_كورينت_برانتش": "testmon.common.git_current_branch",
    "تيستمون_كومون_جيت_كورينت_رأس": "testmon.common.git_current_head",
    "تيستمون_كومون_جيت_مسار": "testmon.common.git_path",
    "تيستمون_كومون_جيت_هيدس": "testmon.common.git_heads",
    "تيستمون_كومون_دومي": "testmon.common.dummy",
    "تيستمون_كومون_ديبس_N_اوتكوميس": "testmon.common.DepsNOutcomes",
    "تيستمون_كومون_ملف_فب": "testmon.common.FileFp",
    "تيستمون_كونفيجور_تم_كونف": "testmon.configure.TmConf",
    "تيستمون_كونفيجور_هيدير_كوليكت_سيليكت": "testmon.configure.header_collect_select",
}

PYTEST_TESTMON_CONSTS = {
    "تيستمون_بروسيس_كود_تشيكومس_ARRAY_TYPE": "testmon.process_code.CHECKUMS_ARRAY_TYPE",
    "تيستمون_تيستمون_فيرسيون": "testmon.TESTMON_VERSION",
    "تيستمون_تيستمون_كور_DB_فيلينام": "testmon.testmon_core.DB_FILENAME",
    "تيستمون_تيستمون_كور_GZIP_ثريشولد": "testmon.testmon_core.GZIP_THRESHOLD",
    "تيستمون_تيستمون_كور_TEST_BATCH_SIZE": "testmon.testmon_core.TEST_BATCH_SIZE",
    "تيستمون_تيستمون_كور_TM_كلينت_فيرسيون": "testmon.testmon_core.TM_CLIENT_VERSION",
    "تيستمون_تيستمون_كور_تشيكومس_ARRAY_TYPE": "testmon.testmon_core.CHECKUMS_ARRAY_TYPE",
    "تيستمون_تيستمون_كور_ريموت_مهلة": "testmon.testmon_core.REMOTE_TIMEOUT",
    "تيستمون_تيستمون_كور_كوفيراج_CORE": "testmon.testmon_core.COVERAGE_CORE",
    "تيستمون_دب_DATA_فيرسيون": "testmon.db.DATA_VERSION",
    "تيستمون_كومون_PIPE": "testmon.common.PIPE",
    "تيستمون_كومون_ديفنول": "testmon.common.DEVNULL",
}

IMPORT_MODULES = ['testmon', 'testmon.common', 'testmon.configure', 'testmon.db', 'testmon.process_code', 'testmon.pytest_testmon', 'testmon.testmon_core', 'testmon.transports']
IMPORT_CHECK = r"(?<![\w.])(?:testmon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_TESTMON_HELP = [
    "# pytest_testmon - مكتبة testmon للغة APL",
]

_PYTEST_TESTMON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_testmon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_TESTMON_CONSTS:
        return PYTEST_TESTMON_CONSTS[word]
    if word in PYTEST_TESTMON_FUNCS:
        return PYTEST_TESTMON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_TESTMON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_TESTMON_TOKEN.sub(_pytest_testmon_replace, text)
