# مكتبة sops للغة APL

مكتبة sops للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sops`.

## التثبيت

```
عمار مكتبة تحميل sops
```

أو من داخل مشروعك:

```apl
استورد sops
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sops`، فلازم تكون متسطبة:

```
pip install sops
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 38، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبس_A_هل_نيوير_ثان_B` | `sops.A_is_newer_than_B` | دالة |
| `سوبس_أضف_جديد_ماستير_مفاتيح` | `sops.add_new_master_keys` | دالة |
| `سوبس_إلى_بايتات` | `sops.to_bytes` | دالة |
| `سوبس_احذف_ماستير_مفاتيح` | `sops.remove_master_keys` | دالة |
| `سوبس_اكتب_ملف` | `sops.write_file` | دالة |
| `سوبس_بارس_بجب_فب` | `sops.parse_pgp_fp` | دالة |
| `سوبس_بارس_كمس_ارن` | `sops.parse_kms_arn` | دالة |
| `سوبس_بارس_كمس_كونتيكست` | `sops.parse_kms_context` | دالة |
| `سوبس_بانيك` | `sops.panic` | دالة |
| `سوبس_ترونكات_تري` | `sops.truncate_tree` | دالة |
| `سوبس_تري_مسار_كومب` | `sops.tree_path_comp` | دالة |
| `سوبس_تشيك_روتاتيون_نيديد` | `sops.check_rotation_needed` | دالة |
| `سوبس_تشيك_لاتيست_فيرسيون` | `sops.check_latest_version` | دالة |
| `سوبس_تشيك_ماستير_مفاتيح` | `sops.check_master_keys` | دالة |
| `سوبس_جد_إعداد_فور_ملف` | `sops.find_config_for_file` | دالة |
| `سوبس_جلب_اوس_سيسيون_فور_ينتري` | `sops.get_aws_session_for_entry` | دالة |
| `سوبس_جلب_مفتاح` | `sops.get_key` | دالة |
| `سوبس_جلب_مفتاح_فروم_بجب` | `sops.get_key_from_pgp` | دالة |
| `سوبس_جلب_مفتاح_فروم_كمس` | `sops.get_key_from_kms` | دالة |
| `سوبس_جلب_ملف_هاش` | `sops.get_file_hash` | دالة |
| `سوبس_حدّث_ماستير_مفاتيح` | `sops.update_master_keys` | دالة |
| `سوبس_حمّل_ملف_ينتو_تري` | `sops.load_file_into_tree` | دالة |
| `سوبس_ديتيكت_فيليتيب` | `sops.detect_filetype` | دالة |
| `سوبس_ديكريبت` | `sops.decrypt` | دالة |
| `سوبس_شغّل_يديتور` | `sops.run_editor` | دالة |
| `سوبس_شو_فيرسيون` | `sops.ShowVersion` | دالة |
| `سوبس_ضبط_جبج_يكسيك` | `sops.set_gpg_exec` | دالة |
| `سوبس_فاليدات_سينتاكس` | `sops.validate_syntax` | دالة |
| `سوبس_فيريفي_ور_إنشاء_سوبس_برانتش` | `sops.verify_or_create_sops_branch` | دالة |
| `سوبس_مين` | `sops.main` | دالة |
| `سوبس_والك_اند_ديكريبت` | `sops.walk_and_decrypt` | دالة |
| `سوبس_والك_اند_ينكريبت` | `sops.walk_and_encrypt` | دالة |
| `سوبس_والك_قائمة_اند_ديكريبت` | `sops.walk_list_and_decrypt` | دالة |
| `سوبس_والك_قائمة_اند_ينكريبت` | `sops.walk_list_and_encrypt` | دالة |
| `سوبس_ينكريبت` | `sops.encrypt` | دالة |
| `سوبس_ينكريبت_مفتاح_ويث_بجب` | `sops.encrypt_key_with_pgp` | دالة |
| `سوبس_ينكريبت_مفتاح_ويث_كمس` | `sops.encrypt_key_with_kms` | دالة |
| `سوبس_ينيتياليز_تري` | `sops.initialize_tree` | دالة |
| `سوبس_DESC` | `sops.DESC` | ثابت |
| `سوبس_INPUT_فيرسيون` | `sops.INPUT_VERSION` | ثابت |
| `سوبس_NOW` | `sops.NOW` | ثابت |
| `سوبس_PY2` | `sops.PY2` | ثابت |
| `سوبس_افتراضي_JSON` | `sops.DEFAULT_JSON` | ثابت |
| `سوبس_افتراضي_TEXT` | `sops.DEFAULT_TEXT` | ثابت |
| `سوبس_افتراضي_YAML` | `sops.DEFAULT_YAML` | ثابت |
| `سوبس_افتراضي_إعداد_FILE` | `sops.DEFAULT_CONFIG_FILE` | ثابت |
| `سوبس_افتراضي_إعداد_FILE_سيرتش_DEPTH` | `sops.DEFAULT_CONFIG_FILE_SEARCH_DEPTH` | ثابت |
| `سوبس_افتراضي_ونينكريبتيد_سوفيكس` | `sops.DEFAULT_UNENCRYPTED_SUFFIX` | ثابت |
| `سوبس_فيرسيون` | `sops.VERSION` | ثابت |
| `سوبس_ونينكريبتيد_سوفيكس` | `sops.UNENCRYPTED_SUFFIX` | ثابت |
