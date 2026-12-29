Last updated: 2026-12-07

# مكتبة pytest_testmon للغة APL

مكتبة testmon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `testmon`.

## التثبيت

```
عمار مكتبة تحميل pytest_testmon
```

أو من داخل مشروعك:

```apl
استورد testmon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `testmon`، فلازم تكون متسطبة:

```
pip install pytest-testmon
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 146، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيستمون_بروسيس_كود_إلى_سيجنيد` | `testmon.process_code.to_signed` | دالة |
| `تيستمون_بروسيس_كود_إنشاء_فينجيربرينت` | `testmon.process_code.create_fingerprint` | دالة |
| `تيستمون_بروسيس_كود_إنشاء_فينجيربرينت_ساورك` | `testmon.process_code.create_fingerprint_source` | دالة |
| `تيستمون_بروسيس_كود_اقرأ_ساورك_شا` | `testmon.process_code.read_source_sha` | دالة |
| `تيستمون_بروسيس_كود_بلوب_إلى_تشيكسومس` | `testmon.process_code.blob_to_checksums` | دالة |
| `تيستمون_بروسيس_كود_بلوك` | `testmon.process_code.Block` | دالة |
| `تيستمون_بروسيس_كود_تشيكسومس_إلى_بلوب` | `testmon.process_code.checksums_to_blob` | دالة |
| `تيستمون_بروسيس_كود_جلب_ساورك_شا` | `testmon.process_code.get_source_sha` | دالة |
| `تيستمون_بروسيس_كود_ديبوج_بلوب_إلى_كود` | `testmon.process_code.debug_blob_to_code` | دالة |
| `تيستمون_بروسيس_كود_ديبوج_كود_إلى_بلوب` | `testmon.process_code.debug_code_to_blob` | دالة |
| `تيستمون_بروسيس_كود_ديبوج_ينكود_أسطر` | `testmon.process_code.debug_encode_lines` | دالة |
| `تيستمون_بروسيس_كود_طابق_فينجيربرينت` | `testmon.process_code.match_fingerprint` | دالة |
| `تيستمون_بروسيس_كود_طابق_فينجيربرينت_ساورك` | `testmon.process_code.match_fingerprint_source` | دالة |
| `تيستمون_بروسيس_كود_مودول` | `testmon.process_code.Module` | دالة |
| `تيستمون_بروسيس_كود_مودول_فرّغ_اند_بلوك` | `testmon.process_code.Module.dump_and_block` | دالة |
| `تيستمون_بروسيس_كود_ميثودس_إلى_تشيكسومس` | `testmon.process_code.methods_to_checksums` | دالة |
| `تيستمون_بروسيس_كود_نونكاتشيد_جلب_فيليس_شاس` | `testmon.process_code.noncached_get_files_shas` | دالة |
| `تيستمون_بيتيست_تيستمون_بيتيست_ادوبتيون` | `testmon.pytest_testmon.pytest_addoption` | دالة |
| `تيستمون_بيتيست_تيستمون_بيتيست_ريبورت_هيدير` | `testmon.pytest_testmon.pytest_report_header` | دالة |
| `تيستمون_بيتيست_تيستمون_بيتيست_كونفيجور` | `testmon.pytest_testmon.pytest_configure` | دالة |
| `تيستمون_بيتيست_تيستمون_بيتيست_ونكونفيجور` | `testmon.pytest_testmon.pytest_unconfigure` | دالة |
| `تيستمون_بيتيست_تيستمون_تشانجيد_ميساج` | `testmon.pytest_testmon.changed_message` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_خيارات` | `testmon.pytest_testmon.testmon_options` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت` | `testmon.pytest_testmon.TestmonSelect` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_تيرمينال_سوماري` | `testmon.pytest_testmon.TestmonSelect.pytest_terminal_summary` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_سيسيونفينيش` | `testmon.pytest_testmon.TestmonSelect.pytest_sessionfinish` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_كوليكتيون_موديفيتيمس` | `testmon.pytest_testmon.TestmonSelect.pytest_collection_modifyitems` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_كيبورد_ينتيروبت` | `testmon.pytest_testmon.TestmonSelect.pytest_keyboard_interrupt` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_سيليكت_بيتيست_يجنور_كوليكت` | `testmon.pytest_testmon.TestmonSelect.pytest_ignore_collect` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن` | `testmon.pytest_testmon.TestmonXdistSync` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن_بيتيست_كسديست_نود_كوليكتيون_فينيشيد` | `testmon.pytest_testmon.TestmonXdistSync.pytest_xdist_node_collection_finished` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كسديست_تزامن_بيتيست_كونفيجور_نود` | `testmon.pytest_testmon.TestmonXdistSync.pytest_configure_node` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت` | `testmon.pytest_testmon.TestmonCollect` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_بيكوليكت_ماكيتيم` | `testmon.pytest_testmon.TestmonCollect.pytest_pycollect_makeitem` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_بروتوكول` | `testmon.pytest_testmon.TestmonCollect.pytest_runtest_protocol` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_لوجريبورت` | `testmon.pytest_testmon.TestmonCollect.pytest_runtest_logreport` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_رونتيست_ماكيريبورت` | `testmon.pytest_testmon.TestmonCollect.pytest_runtest_makereport` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_سيسيونفينيش` | `testmon.pytest_testmon.TestmonCollect.pytest_sessionfinish` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_كوليكتيون_موديفيتيمس` | `testmon.pytest_testmon.TestmonCollect.pytest_collection_modifyitems` | دالة |
| `تيستمون_بيتيست_تيستمون_تيستمون_كوليكت_بيتيست_كيبورد_ينتيروبت` | `testmon.pytest_testmon.TestmonCollect.pytest_keyboard_interrupt` | دالة |
| `تيستمون_بيتيست_تيستمون_جلب_رونينج_اس` | `testmon.pytest_testmon.get_running_as` | دالة |
| `تيستمون_بيتيست_تيستمون_رتّب_عناصر_حسب_دوراتيون` | `testmon.pytest_testmon.sort_items_by_duration` | دالة |
| `تيستمون_بيتيست_تيستمون_ريجيستير_بلوجينس` | `testmon.pytest_testmon.register_plugins` | دالة |
| `تيستمون_بيتيست_تيستمون_فاك_عنصر_فروم_تيستمون` | `testmon.pytest_testmon.FakeItemFromTestmon` | دالة |
| `تيستمون_بيتيست_تيستمون_فورمات_وقت_سافيد` | `testmon.pytest_testmon.format_time_saved` | دالة |
| `تيستمون_بيتيست_تيستمون_ينيت_تيستمون_بيانات` | `testmon.pytest_testmon.init_testmon_data` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت` | `testmon.transports.Transport` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت_أدرج_تيست_ملف_فبس` | `testmon.transports.Transport.insert_test_file_fps` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت_أغلق` | `testmon.transports.Transport.close` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت_احذف_تيست_يكسيكوتيونس` | `testmon.transports.Transport.delete_test_executions` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت_فينيش_يكسيكوتيون` | `testmon.transports.Transport.finish_execution` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورت_ونكنون_تيستس` | `testmon.transports.Transport.unknown_tests` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس` | `testmon.transports.Transports` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس_أدرج_تيست_ملف_فبس` | `testmon.transports.Transports.insert_test_file_fps` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس_أدرج_تيستس_ونكنون_إلى_ميرورس` | `testmon.transports.Transports.insert_tests_unknown_to_mirrors` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس_أغلق` | `testmon.transports.Transports.close` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس_احذف_تيست_يكسيكوتيونس` | `testmon.transports.Transports.delete_test_executions` | دالة |
| `تيستمون_ترانسبورتس_ترانسبورتس_فينيش_يكسيكوتيون` | `testmon.transports.Transports.finish_execution` | دالة |
| `تيستمون_تيستمون_كور_بروسيس_نتيجة` | `testmon.testmon_core.process_result` | دالة |
| `تيستمون_تيستمون_كور_تشيك_فشا` | `testmon.testmon_core.check_fsha` | دالة |
| `تيستمون_تيستمون_كور_تشيك_فينجيربرينت` | `testmon.testmon_core.check_fingerprint` | دالة |
| `تيستمون_تيستمون_كور_تشيك_متيم` | `testmon.testmon_core.check_mtime` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_استثناء` | `testmon.testmon_core.TestmonException` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات` | `testmon.testmon_core.TestmonData` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_أغلق_كونيكتيون` | `testmon.testmon_core.TestmonData.close_connection` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_تزامن_دب_فس_تيستس` | `testmon.testmon_core.TestmonData.sync_db_fs_tests` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_جلب_تيستس_فينجيربرينتس` | `testmon.testmon_core.TestmonData.get_tests_fingerprints` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_ديتيرمين_ستابل` | `testmon.testmon_core.TestmonData.determine_stable` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_ساف_تيست_يكسيكوتيون_ملف_فبس` | `testmon.testmon_core.TestmonData.save_test_execution_file_fps` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_فور_لوكال_شغّل` | `testmon.testmon_core.TestmonData.for_local_run` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_فور_وركير` | `testmon.testmon_core.TestmonData.for_worker` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_فيتش_سافينج_إحصاءات` | `testmon.testmon_core.TestmonData.fetch_saving_stats` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_بيانات_فينيش_يكسيكوتيون` | `testmon.testmon_core.TestmonData.finish_execution` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور` | `testmon.testmon_core.TestmonCollector` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_أغلق` | `testmon.testmon_core.TestmonCollector.close` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_إيقاف_كوف` | `testmon.testmon_core.TestmonCollector.stop_cov` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_بدء_تيستمون` | `testmon.testmon_core.TestmonCollector.start_testmon` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_بدء_كوف` | `testmon.testmon_core.TestmonCollector.start_cov` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_تجاهل_كورينت` | `testmon.testmon_core.TestmonCollector.discard_current` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_جلب_باتش_كوفيراج_بيانات` | `testmon.testmon_core.TestmonCollector.get_batch_coverage_data` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_جلب_نوديس_فيليس_أسطر` | `testmon.testmon_core.TestmonCollector.get_nodes_files_lines` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_سيتوب_سوبروسيس` | `testmon.testmon_core.TestmonCollector.setup_subprocess` | دالة |
| `تيستمون_تيستمون_كور_تيستمون_كوليكتور_سيتوب_كوفيراج` | `testmon.testmon_core.TestmonCollector.setup_coverage` | دالة |
| `تيستمون_تيستمون_كور_جلب_بيانات_ملف_مسار` | `testmon.testmon_core.get_data_file_path` | دالة |
| `تيستمون_تيستمون_كور_جلب_تيست_يكسيكوتيون_كلاس_اسم` | `testmon.testmon_core.get_test_execution_class_name` | دالة |
| `تيستمون_تيستمون_كور_جلب_تيست_يكسيكوتيون_مودول_اسم` | `testmon.testmon_core.get_test_execution_module_name` | دالة |
| `تيستمون_تيستمون_كور_جلب_جديد_متيميس` | `testmon.testmon_core.get_new_mtimes` | دالة |
| `تيستمون_تيستمون_كور_ريموت_DB` | `testmon.testmon_core.RemoteDB` | دالة |
| `تيستمون_تيستمون_كور_ريموت_DB_أغلق` | `testmon.testmon_core.RemoteDB.close` | دالة |
| `تيستمون_تيستمون_كور_ريموت_DB_وس` | `testmon.testmon_core.RemoteDB.use` | دالة |
| `تيستمون_تيستمون_كور_ساورك_تري` | `testmon.testmon_core.SourceTree` | دالة |
| `تيستمون_تيستمون_كور_ساورك_تري_جلب_ملف` | `testmon.testmon_core.SourceTree.get_file` | دالة |
| `تيستمون_تيستمون_كور_فورك_كونتيكست_كابابل_كور` | `testmon.testmon_core.force_context_capable_core` | دالة |
| `تيستمون_تيستمون_كور_قسّم_صفّي` | `testmon.testmon_core.split_filter` | دالة |
| `تيستمون_تيستمون_كور_كوليكت_مهاشيس` | `testmon.testmon_core.collect_mhashes` | دالة |
| `تيستمون_تيستمون_كور_مهلة_ترانسبورت` | `testmon.testmon_core.timeout_transport` | دالة |
| `تيستمون_تيستمون_كور_نوت_شغّل_يت` | `testmon.testmon_core.not_run_yet` | دالة |
| `تيستمون_تيستمون_كور_هل_بيثون_ملف` | `testmon.testmon_core.is_python_file` | دالة |
| `تيستمون_تيستمون_كور_هوم_ملف` | `testmon.testmon_core.home_file` | دالة |
| `تيستمون_تيستمون_كور_يفال_ينفيرونمينت` | `testmon.testmon_core.eval_environment` | دالة |
| `تيستمون_دب_DB` | `testmon.db.DB` | دالة |
| `تيستمون_دب_DB_أدرج_تيست_ملف_فبس` | `testmon.db.DB.insert_test_file_fps` | دالة |
| `تيستمون_دب_DB_أدرج_ينتو_سويت_فيليس_فشاس` | `testmon.db.DB.insert_into_suite_files_fshas` | دالة |
| `تيستمون_دب_DB_أغلق` | `testmon.db.DB.close` | دالة |
| `تيستمون_دب_DB_احذف_تيست_يكسيكوتيونس` | `testmon.db.DB.delete_test_executions` | دالة |
| `تيستمون_دب_DB_احذف_فيليناميس` | `testmon.db.DB.delete_filenames` | دالة |
| `تيستمون_دب_DB_اكتب_اتريبوت` | `testmon.db.DB.write_attribute` | دالة |
| `تيستمون_دب_DB_حدّث_سافينج_إحصاءات` | `testmon.db.DB.update_saving_stats` | دالة |
| `تيستمون_دب_DB_حدّث_متيميس` | `testmon.db.DB.update_mtimes` | دالة |
| `تيستمون_دب_DB_ديتيرمين_تيستس` | `testmon.db.DB.determine_tests` | دالة |
| `تيستمون_دب_DB_فاكوم_ملف_فب` | `testmon.db.DB.vacuum_file_fp` | دالة |
| `تيستمون_دب_DB_فيتش_اتريبوت` | `testmon.db.DB.fetch_attribute` | دالة |
| `تيستمون_دب_DB_فيتش_تشانجيد_ملف_بيانات` | `testmon.db.DB.fetch_changed_file_data` | دالة |
| `تيستمون_دب_DB_فيتش_سافينج_إحصاءات` | `testmon.db.DB.fetch_saving_stats` | دالة |
| `تيستمون_دب_DB_فيتش_كورينت_شغّل_إحصاءات` | `testmon.db.DB.fetch_current_run_stats` | دالة |
| `تيستمون_دب_DB_فيتش_ور_إنشاء_ملف_فب` | `testmon.db.DB.fetch_or_create_file_fp` | دالة |
| `تيستمون_دب_DB_فيتش_ور_إنشاء_ينفيرونمينت` | `testmon.db.DB.fetch_or_create_environment` | دالة |
| `تيستمون_دب_DB_فيتش_ونكنون_فيليس` | `testmon.db.DB.fetch_unknown_files` | دالة |
| `تيستمون_دب_DB_فيرسيون_كومباتيبيليتي` | `testmon.db.DB.version_compatibility` | دالة |
| `تيستمون_دب_DB_فيليناميس` | `testmon.db.DB.filenames` | دالة |
| `تيستمون_دب_DB_فيليناميس_فينجيربرينتس` | `testmon.db.DB.filenames_fingerprints` | دالة |
| `تيستمون_دب_DB_فينيش_يكسيكوتيون` | `testmon.db.DB.finish_execution` | دالة |
| `تيستمون_دب_DB_كل_تيست_يكسيكوتيونس` | `testmon.db.DB.all_test_executions` | دالة |
| `تيستمون_دب_DB_كل_فيليناميس` | `testmon.db.DB.all_filenames` | دالة |
| `تيستمون_دب_DB_ينكريمينت_اتريبوتيس` | `testmon.db.DB.increment_attributes` | دالة |
| `تيستمون_دب_DB_ينيت_تابليس` | `testmon.db.DB.init_tables` | دالة |
| `تيستمون_دب_DB_ينيتيات_يكسيكوتيون` | `testmon.db.DB.initiate_execution` | دالة |
| `تيستمون_دب_تشانجيد_ملف_بيانات` | `testmon.db.ChangedFileData` | دالة |
| `تيستمون_دب_تشيك_بيانات_فيرسيون` | `testmon.db.check_data_version` | دالة |
| `تيستمون_دب_تشيك_فينجيربرينت_دب` | `testmon.db.check_fingerprint_db` | دالة |
| `تيستمون_دب_تيستمون_دب_استثناء` | `testmon.db.TestmonDbException` | دالة |
| `تيستمون_دب_كونيكت` | `testmon.db.connect` | دالة |
| `تيستمون_دب_كونيكتيون_خيارات` | `testmon.db.connection_options` | دالة |
| `تيستمون_كومون_أسقط_باتش_فيرسيون` | `testmon.common.drop_patch_version` | دالة |
| `تيستمون_كومون_جلب_سيستيم_باكاجيس` | `testmon.common.get_system_packages` | دالة |
| `تيستمون_كومون_جلب_سيستيم_باكاجيس_راو` | `testmon.common.get_system_packages_raw` | دالة |
| `تيستمون_كومون_جلب_لوجير` | `testmon.common.get_logger` | دالة |
| `تيستمون_كومون_جيت_كورينت_برانتش` | `testmon.common.git_current_branch` | دالة |
| `تيستمون_كومون_جيت_كورينت_رأس` | `testmon.common.git_current_head` | دالة |
| `تيستمون_كومون_جيت_مسار` | `testmon.common.git_path` | دالة |
| `تيستمون_كومون_جيت_هيدس` | `testmon.common.git_heads` | دالة |
| `تيستمون_كومون_دومي` | `testmon.common.dummy` | دالة |
| `تيستمون_كومون_ديبس_N_اوتكوميس` | `testmon.common.DepsNOutcomes` | دالة |
| `تيستمون_كومون_ملف_فب` | `testmon.common.FileFp` | دالة |
| `تيستمون_كونفيجور_تم_كونف` | `testmon.configure.TmConf` | دالة |
| `تيستمون_كونفيجور_هيدير_كوليكت_سيليكت` | `testmon.configure.header_collect_select` | دالة |
| `تيستمون_بروسيس_كود_تشيكومس_ARRAY_TYPE` | `testmon.process_code.CHECKUMS_ARRAY_TYPE` | ثابت |
| `تيستمون_تيستمون_فيرسيون` | `testmon.TESTMON_VERSION` | ثابت |
| `تيستمون_تيستمون_كور_DB_فيلينام` | `testmon.testmon_core.DB_FILENAME` | ثابت |
| `تيستمون_تيستمون_كور_GZIP_ثريشولد` | `testmon.testmon_core.GZIP_THRESHOLD` | ثابت |
| `تيستمون_تيستمون_كور_TEST_BATCH_SIZE` | `testmon.testmon_core.TEST_BATCH_SIZE` | ثابت |
| `تيستمون_تيستمون_كور_TM_كلينت_فيرسيون` | `testmon.testmon_core.TM_CLIENT_VERSION` | ثابت |
| `تيستمون_تيستمون_كور_تشيكومس_ARRAY_TYPE` | `testmon.testmon_core.CHECKUMS_ARRAY_TYPE` | ثابت |
| `تيستمون_تيستمون_كور_ريموت_مهلة` | `testmon.testmon_core.REMOTE_TIMEOUT` | ثابت |
| `تيستمون_تيستمون_كور_كوفيراج_CORE` | `testmon.testmon_core.COVERAGE_CORE` | ثابت |
| `تيستمون_دب_DATA_فيرسيون` | `testmon.db.DATA_VERSION` | ثابت |
| `تيستمون_كومون_PIPE` | `testmon.common.PIPE` | ثابت |
| `تيستمون_كومون_ديفنول` | `testmon.common.DEVNULL` | ثابت |
