"""مولّد تلقائياً — مكتبة cpuinfo لـ APL.

معلومات المعالج.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cpuinfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPUINFO_FUNCS = {
    "معالج_معلومات_كبوينفو_ASM": "cpuinfo.cpuinfo.ASM",
    "معالج_معلومات_كبوينفو_ASM_شغّل": "cpuinfo.cpuinfo.ASM.run",
    "معالج_معلومات_كبوينفو_ASM_فري": "cpuinfo.cpuinfo.ASM.free",
    "معالج_معلومات_كبوينفو_ASM_كومبيل": "cpuinfo.cpuinfo.ASM.compile",
    "معالج_معلومات_كبوينفو_CPUID": "cpuinfo.cpuinfo.CPUID",
    "معالج_معلومات_كبوينفو_CPUID_جلب_أعلام": "cpuinfo.cpuinfo.CPUID.get_flags",
    "معالج_معلومات_كبوينفو_CPUID_جلب_أقصى_يكستينسيون_سوبورت": "cpuinfo.cpuinfo.CPUID.get_max_extension_support",
    "معالج_معلومات_كبوينفو_CPUID_جلب_بروسيسور_براند": "cpuinfo.cpuinfo.CPUID.get_processor_brand",
    "معالج_معلومات_كبوينفو_CPUID_جلب_تيكس_فونك": "cpuinfo.cpuinfo.CPUID.get_ticks_func",
    "معالج_معلومات_كبوينفو_CPUID_جلب_ذاكرة_مؤقتة": "cpuinfo.cpuinfo.CPUID.get_cache",
    "معالج_معلومات_كبوينفو_CPUID_جلب_راو_هز": "cpuinfo.cpuinfo.CPUID.get_raw_hz",
    "معالج_معلومات_كبوينفو_CPUID_جلب_فيندور_يد": "cpuinfo.cpuinfo.CPUID.get_vendor_id",
    "معالج_معلومات_كبوينفو_CPUID_جلب_معلومات": "cpuinfo.cpuinfo.CPUID.get_info",
    "معالج_معلومات_كبوينفو_بيانات_ساورك": "cpuinfo.cpuinfo.DataSource",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_دميسج_ا": "cpuinfo.cpuinfo.DataSource.dmesg_a",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_سيستاتوس_ب": "cpuinfo.cpuinfo.DataSource.sestatus_b",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_سيسكتل_ماتشديب_كبو_هو_كبوفريكوينسي": "cpuinfo.cpuinfo.DataSource.sysctl_machdep_cpu_hw_cpufrequency",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_سيسينفو_كبو": "cpuinfo.cpuinfo.DataSource.sysinfo_cpu",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_كات_بروك_كبوينفو": "cpuinfo.cpuinfo.DataSource.cat_proc_cpuinfo",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_كات_فار_شغّل_دميسج_بوت": "cpuinfo.cpuinfo.DataSource.cat_var_run_dmesg_boot",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_كبوفريق_معلومات": "cpuinfo.cpuinfo.DataSource.cpufreq_info",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_كستات_م_كبو_معلومات": "cpuinfo.cpuinfo.DataSource.kstat_m_cpu_info",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_لسكبو": "cpuinfo.cpuinfo.DataSource.lscpu",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وميك_كبو": "cpuinfo.cpuinfo.DataSource.wmic_cpu",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_ارتش_نص_راو": "cpuinfo.cpuinfo.DataSource.winreg_arch_string_raw",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_بروسيسور_براند": "cpuinfo.cpuinfo.DataSource.winreg_processor_brand",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_فيتور_بيتس": "cpuinfo.cpuinfo.DataSource.winreg_feature_bits",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_فيندور_يد_راو": "cpuinfo.cpuinfo.DataSource.winreg_vendor_id_raw",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_هز_اكتوال": "cpuinfo.cpuinfo.DataSource.winreg_hz_actual",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يبم_با_فيتوريس": "cpuinfo.cpuinfo.DataSource.ibm_pa_features",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يسينفو_فب": "cpuinfo.cpuinfo.DataSource.isainfo_vb",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_بروك_كبوينفو": "cpuinfo.cpuinfo.DataSource.has_proc_cpuinfo",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_دميسج": "cpuinfo.cpuinfo.DataSource.has_dmesg",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيستاتوس": "cpuinfo.cpuinfo.DataSource.has_sestatus",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيسكتل": "cpuinfo.cpuinfo.DataSource.has_sysctl",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيسينفو": "cpuinfo.cpuinfo.DataSource.has_sysinfo",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_فار_شغّل_دميسج_بوت": "cpuinfo.cpuinfo.DataSource.has_var_run_dmesg_boot",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_كبوفريق_معلومات": "cpuinfo.cpuinfo.DataSource.has_cpufreq_info",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_كستات": "cpuinfo.cpuinfo.DataSource.has_kstat",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_لسكبو": "cpuinfo.cpuinfo.DataSource.has_lscpu",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_وميك": "cpuinfo.cpuinfo.DataSource.has_wmic",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_يبم_با_فيتوريس": "cpuinfo.cpuinfo.DataSource.has_ibm_pa_features",
    "معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_يسينفو": "cpuinfo.cpuinfo.DataSource.has_isainfo",
    "معالج_معلومات_كبوينفو_تراك": "cpuinfo.cpuinfo.Trace",
    "معالج_معلومات_كبوينفو_تراك_إلى_قاموس": "cpuinfo.cpuinfo.Trace.to_dict",
    "معالج_معلومات_كبوينفو_تراك_اكتب": "cpuinfo.cpuinfo.Trace.write",
    "معالج_معلومات_كبوينفو_تراك_سوكسيس": "cpuinfo.cpuinfo.Trace.success",
    "معالج_معلومات_كبوينفو_تراك_فيل": "cpuinfo.cpuinfo.Trace.fail",
    "معالج_معلومات_كبوينفو_تراك_كوماند_اوتبوت": "cpuinfo.cpuinfo.Trace.command_output",
    "معالج_معلومات_كبوينفو_تراك_كوماند_هيدير": "cpuinfo.cpuinfo.Trace.command_header",
    "معالج_معلومات_كبوينفو_تراك_مفاتيح": "cpuinfo.cpuinfo.Trace.keys",
    "معالج_معلومات_كبوينفو_تراك_هيدير": "cpuinfo.cpuinfo.Trace.header",
    "معالج_معلومات_كبوينفو_جلب_كبو_معلومات": "cpuinfo.cpuinfo.get_cpu_info",
    "معالج_معلومات_كبوينفو_جلب_كبو_معلومات_جسون": "cpuinfo.cpuinfo.get_cpu_info_json",
    "معالج_معلومات_كبوينفو_مين": "cpuinfo.cpuinfo.main",
}

CPUINFO_CONSTS = {
    "معالج_معلومات_CAN_CALL_CPUID_IN_سوبروسيس": "cpuinfo.CAN_CALL_CPUID_IN_SUBPROCESS",
    "معالج_معلومات_كبوينفو_CAN_CALL_CPUID_IN_سوبروسيس": "cpuinfo.cpuinfo.CAN_CALL_CPUID_IN_SUBPROCESS",
    "معالج_معلومات_كبوينفو_فيرسيون_نص": "cpuinfo.CPUINFO_VERSION_STRING",
    "معالج_معلومات_كبوينفو_كبوينفو_فيرسيون_نص": "cpuinfo.cpuinfo.CPUINFO_VERSION_STRING",
}

IMPORT_MODULES = ['cpuinfo', 'cpuinfo.cpuinfo']
IMPORT_CHECK = r"(?<![\w.])(?:cpuinfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPUINFO_HELP = [
    "# cpuinfo - معلومات المعالج",
]

_CPUINFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cpuinfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPUINFO_CONSTS:
        return CPUINFO_CONSTS[word]
    if word in CPUINFO_FUNCS:
        return CPUINFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPUINFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPUINFO_TOKEN.sub(_cpuinfo_replace, text)
