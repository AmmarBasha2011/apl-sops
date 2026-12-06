"""مولّد تلقائياً — مكتبة sops لـ APL.

مكتبة sops للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sops، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOPS_FUNCS = {
    "سوبس_A_هل_نيوير_ثان_B": "sops.A_is_newer_than_B",
    "سوبس_أضف_جديد_ماستير_مفاتيح": "sops.add_new_master_keys",
    "سوبس_إلى_بايتات": "sops.to_bytes",
    "سوبس_احذف_ماستير_مفاتيح": "sops.remove_master_keys",
    "سوبس_اكتب_ملف": "sops.write_file",
    "سوبس_بارس_بجب_فب": "sops.parse_pgp_fp",
    "سوبس_بارس_كمس_ارن": "sops.parse_kms_arn",
    "سوبس_بارس_كمس_كونتيكست": "sops.parse_kms_context",
    "سوبس_بانيك": "sops.panic",
    "سوبس_ترونكات_تري": "sops.truncate_tree",
    "سوبس_تري_مسار_كومب": "sops.tree_path_comp",
    "سوبس_تشيك_روتاتيون_نيديد": "sops.check_rotation_needed",
    "سوبس_تشيك_لاتيست_فيرسيون": "sops.check_latest_version",
    "سوبس_تشيك_ماستير_مفاتيح": "sops.check_master_keys",
    "سوبس_جد_إعداد_فور_ملف": "sops.find_config_for_file",
    "سوبس_جلب_اوس_سيسيون_فور_ينتري": "sops.get_aws_session_for_entry",
    "سوبس_جلب_مفتاح": "sops.get_key",
    "سوبس_جلب_مفتاح_فروم_بجب": "sops.get_key_from_pgp",
    "سوبس_جلب_مفتاح_فروم_كمس": "sops.get_key_from_kms",
    "سوبس_جلب_ملف_هاش": "sops.get_file_hash",
    "سوبس_حدّث_ماستير_مفاتيح": "sops.update_master_keys",
    "سوبس_حمّل_ملف_ينتو_تري": "sops.load_file_into_tree",
    "سوبس_ديتيكت_فيليتيب": "sops.detect_filetype",
    "سوبس_ديكريبت": "sops.decrypt",
    "سوبس_شغّل_يديتور": "sops.run_editor",
    "سوبس_شو_فيرسيون": "sops.ShowVersion",
    "سوبس_ضبط_جبج_يكسيك": "sops.set_gpg_exec",
    "سوبس_فاليدات_سينتاكس": "sops.validate_syntax",
    "سوبس_فيريفي_ور_إنشاء_سوبس_برانتش": "sops.verify_or_create_sops_branch",
    "سوبس_مين": "sops.main",
    "سوبس_والك_اند_ديكريبت": "sops.walk_and_decrypt",
    "سوبس_والك_اند_ينكريبت": "sops.walk_and_encrypt",
    "سوبس_والك_قائمة_اند_ديكريبت": "sops.walk_list_and_decrypt",
    "سوبس_والك_قائمة_اند_ينكريبت": "sops.walk_list_and_encrypt",
    "سوبس_ينكريبت": "sops.encrypt",
    "سوبس_ينكريبت_مفتاح_ويث_بجب": "sops.encrypt_key_with_pgp",
    "سوبس_ينكريبت_مفتاح_ويث_كمس": "sops.encrypt_key_with_kms",
    "سوبس_ينيتياليز_تري": "sops.initialize_tree",
}

SOPS_CONSTS = {
    "سوبس_DESC": "sops.DESC",
    "سوبس_INPUT_فيرسيون": "sops.INPUT_VERSION",
    "سوبس_NOW": "sops.NOW",
    "سوبس_PY2": "sops.PY2",
    "سوبس_افتراضي_JSON": "sops.DEFAULT_JSON",
    "سوبس_افتراضي_TEXT": "sops.DEFAULT_TEXT",
    "سوبس_افتراضي_YAML": "sops.DEFAULT_YAML",
    "سوبس_افتراضي_إعداد_FILE": "sops.DEFAULT_CONFIG_FILE",
    "سوبس_افتراضي_إعداد_FILE_سيرتش_DEPTH": "sops.DEFAULT_CONFIG_FILE_SEARCH_DEPTH",
    "سوبس_افتراضي_ونينكريبتيد_سوفيكس": "sops.DEFAULT_UNENCRYPTED_SUFFIX",
    "سوبس_فيرسيون": "sops.VERSION",
    "سوبس_ونينكريبتيد_سوفيكس": "sops.UNENCRYPTED_SUFFIX",
}

IMPORT_MODULES = ['sops']
IMPORT_CHECK = r"(?<![\w.])(?:sops)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOPS_HELP = [
    "# sops - مكتبة sops للغة APL",
]

_SOPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sops_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOPS_CONSTS:
        return SOPS_CONSTS[word]
    if word in SOPS_FUNCS:
        return SOPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOPS_TOKEN.sub(_sops_replace, text)
