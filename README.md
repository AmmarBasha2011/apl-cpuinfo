# مكتبة cpuinfo للغة APL

معلومات المعالج. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cpuinfo`.

## التثبيت

```
عمار مكتبة تحميل cpuinfo
```

أو من داخل مشروعك:

```apl
استورد cpuinfo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cpuinfo`، فلازم تكون متسطبة:

```
pip install py-cpuinfo
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 55، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `معالج_معلومات_كبوينفو_ASM` | `cpuinfo.cpuinfo.ASM` | دالة |
| `معالج_معلومات_كبوينفو_ASM_شغّل` | `cpuinfo.cpuinfo.ASM.run` | دالة |
| `معالج_معلومات_كبوينفو_ASM_فري` | `cpuinfo.cpuinfo.ASM.free` | دالة |
| `معالج_معلومات_كبوينفو_ASM_كومبيل` | `cpuinfo.cpuinfo.ASM.compile` | دالة |
| `معالج_معلومات_كبوينفو_CPUID` | `cpuinfo.cpuinfo.CPUID` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_أعلام` | `cpuinfo.cpuinfo.CPUID.get_flags` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_أقصى_يكستينسيون_سوبورت` | `cpuinfo.cpuinfo.CPUID.get_max_extension_support` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_بروسيسور_براند` | `cpuinfo.cpuinfo.CPUID.get_processor_brand` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_تيكس_فونك` | `cpuinfo.cpuinfo.CPUID.get_ticks_func` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_ذاكرة_مؤقتة` | `cpuinfo.cpuinfo.CPUID.get_cache` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_راو_هز` | `cpuinfo.cpuinfo.CPUID.get_raw_hz` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_فيندور_يد` | `cpuinfo.cpuinfo.CPUID.get_vendor_id` | دالة |
| `معالج_معلومات_كبوينفو_CPUID_جلب_معلومات` | `cpuinfo.cpuinfo.CPUID.get_info` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك` | `cpuinfo.cpuinfo.DataSource` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_دميسج_ا` | `cpuinfo.cpuinfo.DataSource.dmesg_a` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_سيستاتوس_ب` | `cpuinfo.cpuinfo.DataSource.sestatus_b` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_سيسكتل_ماتشديب_كبو_هو_كبوفريكوينسي` | `cpuinfo.cpuinfo.DataSource.sysctl_machdep_cpu_hw_cpufrequency` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_سيسينفو_كبو` | `cpuinfo.cpuinfo.DataSource.sysinfo_cpu` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_كات_بروك_كبوينفو` | `cpuinfo.cpuinfo.DataSource.cat_proc_cpuinfo` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_كات_فار_شغّل_دميسج_بوت` | `cpuinfo.cpuinfo.DataSource.cat_var_run_dmesg_boot` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_كبوفريق_معلومات` | `cpuinfo.cpuinfo.DataSource.cpufreq_info` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_كستات_م_كبو_معلومات` | `cpuinfo.cpuinfo.DataSource.kstat_m_cpu_info` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_لسكبو` | `cpuinfo.cpuinfo.DataSource.lscpu` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وميك_كبو` | `cpuinfo.cpuinfo.DataSource.wmic_cpu` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_ارتش_نص_راو` | `cpuinfo.cpuinfo.DataSource.winreg_arch_string_raw` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_بروسيسور_براند` | `cpuinfo.cpuinfo.DataSource.winreg_processor_brand` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_فيتور_بيتس` | `cpuinfo.cpuinfo.DataSource.winreg_feature_bits` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_فيندور_يد_راو` | `cpuinfo.cpuinfo.DataSource.winreg_vendor_id_raw` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_وينريج_هز_اكتوال` | `cpuinfo.cpuinfo.DataSource.winreg_hz_actual` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يبم_با_فيتوريس` | `cpuinfo.cpuinfo.DataSource.ibm_pa_features` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يسينفو_فب` | `cpuinfo.cpuinfo.DataSource.isainfo_vb` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_بروك_كبوينفو` | `cpuinfo.cpuinfo.DataSource.has_proc_cpuinfo` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_دميسج` | `cpuinfo.cpuinfo.DataSource.has_dmesg` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيستاتوس` | `cpuinfo.cpuinfo.DataSource.has_sestatus` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيسكتل` | `cpuinfo.cpuinfo.DataSource.has_sysctl` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_سيسينفو` | `cpuinfo.cpuinfo.DataSource.has_sysinfo` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_فار_شغّل_دميسج_بوت` | `cpuinfo.cpuinfo.DataSource.has_var_run_dmesg_boot` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_كبوفريق_معلومات` | `cpuinfo.cpuinfo.DataSource.has_cpufreq_info` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_كستات` | `cpuinfo.cpuinfo.DataSource.has_kstat` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_لسكبو` | `cpuinfo.cpuinfo.DataSource.has_lscpu` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_وميك` | `cpuinfo.cpuinfo.DataSource.has_wmic` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_يبم_با_فيتوريس` | `cpuinfo.cpuinfo.DataSource.has_ibm_pa_features` | دالة |
| `معالج_معلومات_كبوينفو_بيانات_ساورك_يملك_يسينفو` | `cpuinfo.cpuinfo.DataSource.has_isainfo` | دالة |
| `معالج_معلومات_كبوينفو_تراك` | `cpuinfo.cpuinfo.Trace` | دالة |
| `معالج_معلومات_كبوينفو_تراك_إلى_قاموس` | `cpuinfo.cpuinfo.Trace.to_dict` | دالة |
| `معالج_معلومات_كبوينفو_تراك_اكتب` | `cpuinfo.cpuinfo.Trace.write` | دالة |
| `معالج_معلومات_كبوينفو_تراك_سوكسيس` | `cpuinfo.cpuinfo.Trace.success` | دالة |
| `معالج_معلومات_كبوينفو_تراك_فيل` | `cpuinfo.cpuinfo.Trace.fail` | دالة |
| `معالج_معلومات_كبوينفو_تراك_كوماند_اوتبوت` | `cpuinfo.cpuinfo.Trace.command_output` | دالة |
| `معالج_معلومات_كبوينفو_تراك_كوماند_هيدير` | `cpuinfo.cpuinfo.Trace.command_header` | دالة |
| `معالج_معلومات_كبوينفو_تراك_مفاتيح` | `cpuinfo.cpuinfo.Trace.keys` | دالة |
| `معالج_معلومات_كبوينفو_تراك_هيدير` | `cpuinfo.cpuinfo.Trace.header` | دالة |
| `معالج_معلومات_كبوينفو_جلب_كبو_معلومات` | `cpuinfo.cpuinfo.get_cpu_info` | دالة |
| `معالج_معلومات_كبوينفو_جلب_كبو_معلومات_جسون` | `cpuinfo.cpuinfo.get_cpu_info_json` | دالة |
| `معالج_معلومات_كبوينفو_مين` | `cpuinfo.cpuinfo.main` | دالة |
| `معالج_معلومات_CAN_CALL_CPUID_IN_سوبروسيس` | `cpuinfo.CAN_CALL_CPUID_IN_SUBPROCESS` | ثابت |
| `معالج_معلومات_كبوينفو_CAN_CALL_CPUID_IN_سوبروسيس` | `cpuinfo.cpuinfo.CAN_CALL_CPUID_IN_SUBPROCESS` | ثابت |
| `معالج_معلومات_كبوينفو_فيرسيون_نص` | `cpuinfo.CPUINFO_VERSION_STRING` | ثابت |
| `معالج_معلومات_كبوينفو_كبوينفو_فيرسيون_نص` | `cpuinfo.cpuinfo.CPUINFO_VERSION_STRING` | ثابت |
