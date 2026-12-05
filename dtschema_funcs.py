"""مولّد تلقائياً — مكتبة dtschema لـ APL.

مكتبة dtschema للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dtschema، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DTSCHEMA_FUNCS = {
    "دتستشيما_تشيك_كومباتيبل_مين": "dtschema.check_compatible.main",
    "دتستشيما_دتب_2_بي_مين": "dtschema.dtb2py.main",
    "دتستشيما_دتب_بايتات_إلى_نص": "dtschema.dtb.bytes_to_string",
    "دتستشيما_دتب_بروب_قيمة": "dtschema.dtb.prop_value",
    "دتستشيما_دتب_بروسيس_فيكسوبس": "dtschema.dtb.process_fixups",
    "دتستشيما_دتب_بروسيس_لوكال_فيكسوبس": "dtschema.dtb.process_local_fixups",
    "دتستشيما_دتب_جلب_ستريد": "dtschema.dtb.get_stride",
    "دتستشيما_دتب_فاليدات_ستشيما_جمّع": "dtschema.dtb_validate.schema_group",
    "دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_دتب": "dtschema.dtb_validate.schema_group.check_dtb",
    "دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_سوبتري": "dtschema.dtb_validate.schema_group.check_subtree",
    "دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_نود": "dtschema.dtb_validate.schema_group.check_node",
    "دتستشيما_دتب_فاليدات_ستشيما_جمّع_يميت_دياجنوستيك": "dtschema.dtb_validate.schema_group.emit_diagnostic",
    "دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة": "dtschema.dtb_validate.validation_cache",
    "دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة_حمّل": "dtschema.dtb_validate.validation_cache.load",
    "دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة_ستور": "dtschema.dtb_validate.validation_cache.store",
    "دتستشيما_دتب_فاليدات_مين": "dtschema.dtb_validate.main",
    "دتستشيما_دتب_فدت_سكان_نود": "dtschema.dtb.fdt_scan_node",
    "دتستشيما_دتب_فدت_ونفلاتين": "dtschema.dtb.fdt_unflatten",
    "دتستشيما_دتب_فيكسوب_ادريسيس": "dtschema.dtb.fixup_addresses",
    "دتستشيما_دتب_فيكسوب_جبيوس": "dtschema.dtb.fixup_gpios",
    "دتستشيما_دتب_فيكسوب_فاندليس": "dtschema.dtb.fixup_phandles",
    "دتستشيما_دتب_فيكسوب_ينتيروبتس": "dtschema.dtb.fixup_interrupts",
    "دتستشيما_دتب_فيكسوب_يومو_طبّق": "dtschema.dtb.fixup_iommu_map",
    "دتستشيما_دتب_نود_بروبس": "dtschema.dtb.node_props",
    "دتستشيما_دوك_فاليدات_تشيك_دوك": "dtschema.doc_validate.check_doc",
    "دتستشيما_دوك_فاليدات_مين": "dtschema.doc_validate.main",
    "دتستشيما_ستشيما_DT_ستشيما": "dtschema.schema.DTSchema",
    "دتستشيما_ستشيما_DT_ستشيما_انوتات_خطأ": "dtschema.schema.DTSchema.annotate_error",
    "دتستشيما_ستشيما_DT_ستشيما_تشيك_ستشيما_ريفس": "dtschema.schema.DTSchema.check_schema_refs",
    "دتستشيما_ستشيما_DT_ستشيما_تكرار_يرورس": "dtschema.schema.DTSchema.iter_errors",
    "دتستشيما_ستشيما_DT_ستشيما_ريتريف": "dtschema.schema.DTSchema.retrieve",
    "دتستشيما_ستشيما_DT_ستشيما_فيكسوب": "dtschema.schema.DTSchema.fixup",
    "دتستشيما_ستشيما_DT_ستشيما_هل_فاليد": "dtschema.schema.DTSchema.is_valid",
    "دتستشيما_ستشيما_جلب_سطر_كول": "dtschema.schema.get_line_col",
    "دتستشيما_ستشيما_مسار_إلى_وبج": "dtschema.schema.path_to_obj",
    "دتستشيما_سيجينت_هاندلير": "dtschema.sigint_handler",
    "دتستشيما_فاليداتور_DT_فاليداتور": "dtschema.validator.DTValidator",
    "دتستشيما_فاليداتور_DT_فاليداتور_انوتات_خطأ": "dtschema.validator.DTValidator.annotate_error",
    "دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_كل": "dtschema.validator.DTValidator.property_get_all",
    "دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_نوع": "dtschema.validator.DTValidator.property_get_type",
    "دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_نوع_ديم": "dtschema.validator.DTValidator.property_get_type_dim",
    "دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_يملك_ثابت_ديمينسيونس": "dtschema.validator.DTValidator.property_has_fixed_dimensions",
    "دتستشيما_فاليداتور_DT_فاليداتور_تشيك_دوبليكات_بروبيرتي_أنواع": "dtschema.validator.DTValidator.check_duplicate_property_types",
    "دتستشيما_فاليداتور_DT_فاليداتور_تشيك_ميسينج_بروبيرتي_أنواع": "dtschema.validator.DTValidator.check_missing_property_types",
    "دتستشيما_فاليداتور_DT_فاليداتور_تكرار_يرورس": "dtschema.validator.DTValidator.iter_errors",
    "دتستشيما_فاليداتور_DT_فاليداتور_جلب_وندوكومينتيد_كومباتيبليس": "dtschema.validator.DTValidator.get_undocumented_compatibles",
    "دتستشيما_فاليداتور_DT_فاليداتور_ديكود_دتب": "dtschema.validator.DTValidator.decode_dtb",
    "دتستشيما_فاليداتور_DT_فاليداتور_ريتريف": "dtschema.validator.DTValidator.retrieve",
    "دتستشيما_فاليداتور_DT_فاليداتور_فاليدات": "dtschema.validator.DTValidator.validate",
    "دتستشيما_فاليداتور_DT_فاليداتور_ماك_بروبيرتي_نوع_ذاكرة_مؤقتة": "dtschema.validator.DTValidator.make_property_type_cache",
    "دتستشيما_فاليداتور_بروسيس_ستشيما": "dtschema.validator.process_schema",
    "دتستشيما_فاليداتور_بروسيس_ستشيماس": "dtschema.validator.process_schemas",
    "دتستشيما_فاليداتور_جلب_بروب_أنواع": "dtschema.validator.get_prop_types",
    "دتستشيما_فاليداتور_ماك_كومباتيبل_ستشيما": "dtschema.validator.make_compatible_schema",
    "دتستشيما_فاليداتور_نوع_حجم": "dtschema.validator.typeSize",
    "دتستشيما_فاليداتور_يكستراكت_أنواع": "dtschema.validator.extract_types",
    "دتستشيما_فيكسوبس_أضف_سيليكت_ستشيما": "dtschema.fixups.add_select_schema",
    "دتستشيما_فيكسوبس_فيكسوب_ستشيما": "dtschema.fixups.fixup_schema",
    "دتستشيما_فيكسوبس_فيكسوب_ستشيما_إلى_201909": "dtschema.fixups.fixup_schema_to_201909",
    "دتستشيما_فيكسوبس_فيكسوب_ستشيما_إلى_202012": "dtschema.fixups.fixup_schema_to_202012",
    "دتستشيما_فيكسوبس_فيكسوب_سوب_ستشيما": "dtschema.fixups.fixup_sub_schema",
    "دتستشيما_فيكسوبس_فيكسوب_فالس": "dtschema.fixups.fixup_vals",
    "دتستشيما_فيكسوبس_فيكسوب_نود_بروبس": "dtschema.fixups.fixup_node_props",
    "دتستشيما_فيكسوبس_فيكسوب_ينتيروبتس": "dtschema.fixups.fixup_interrupts",
    "دتستشيما_فيكسوبس_كونفيرت_إلى_قاموس": "dtschema.fixups.convert_to_dict",
    "دتستشيما_فيكسوبس_والك_بروبيرتيس": "dtschema.fixups.walk_properties",
    "دتستشيما_كمب_ستشيما_بروب_جينيراتور": "dtschema.cmp_schema.prop_generator",
    "دتستشيما_كمب_ستشيما_تشيك_جديد_عناصر": "dtschema.cmp_schema.check_new_items",
    "دتستشيما_كمب_ستشيما_تشيك_ديبريكاتيد_بروبيرتي": "dtschema.cmp_schema.check_deprecated_property",
    "دتستشيما_كمب_ستشيما_تشيك_ريكويريد": "dtschema.cmp_schema.check_required",
    "دتستشيما_كمب_ستشيما_تشيك_ريموفيد_بروبيرتي": "dtschema.cmp_schema.check_removed_property",
    "دتستشيما_كمب_ستشيما_ستشيما_جلب_فروم_مسار": "dtschema.cmp_schema.schema_get_from_path",
    "دتستشيما_كمب_ستشيما_مسار_قائمة_إلى_نص": "dtschema.cmp_schema.path_list_to_str",
    "دتستشيما_كمب_ستشيما_مين": "dtschema.cmp_schema.main",
    "دتستشيما_ليب_سيزيد_صحيح": "dtschema.lib.sized_int",
    "دتستشيما_ليب_عنصر_جينيراتور": "dtschema.lib.item_generator",
    "دتستشيما_ليب_فورمات_خطأ": "dtschema.lib.format_error",
    "دتستشيما_ليب_يكستراكت_كومباتيبليس": "dtschema.lib.extract_compatibles",
    "دتستشيما_ليب_يكستراكت_نود_كومباتيبليس": "dtschema.lib.extract_node_compatibles",
    "دتستشيما_مك_ستشيما_مين": "dtschema.mk_schema.main",
    "دتستشيما_يكستراكت_بروبس_مين": "dtschema.extract_props.main",
    "دتستشيما_يكستراكت_كومباتيبليس_عنصر_جينيراتور": "dtschema.extract_compatibles.item_generator",
    "دتستشيما_يكستراكت_كومباتيبليس_مين": "dtschema.extract_compatibles.main",
    "دتستشيما_يكستراكت_يكسامبل_سيجينت_هاندلير": "dtschema.extract_example.sigint_handler",
    "دتستشيما_يكستراكت_يكسامبل_مين": "dtschema.extract_example.main",
}

DTSCHEMA_CONSTS = {
    "دتستشيما_دتب_فاليدات_CACHE_DTB_فيلينام": "dtschema.dtb_validate.CACHE_DTB_FILENAME",
    "دتستشيما_دتب_فاليدات_CACHE_فيرسيون": "dtschema.dtb_validate.CACHE_VERSION",
}

IMPORT_MODULES = ['dtschema', 'dtschema.check_compatible', 'dtschema.cmp_schema', 'dtschema.doc_validate', 'dtschema.dtb', 'dtschema.dtb2py', 'dtschema.dtb_validate', 'dtschema.extract_compatibles', 'dtschema.extract_example', 'dtschema.extract_props', 'dtschema.fixups', 'dtschema.lib', 'dtschema.mk_schema', 'dtschema.schema', 'dtschema.validator']
IMPORT_CHECK = r"(?<![\w.])(?:dtschema)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DTSCHEMA_HELP = [
    "# dtschema - مكتبة dtschema للغة APL",
]

_DTSCHEMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dtschema_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DTSCHEMA_CONSTS:
        return DTSCHEMA_CONSTS[word]
    if word in DTSCHEMA_FUNCS:
        return DTSCHEMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DTSCHEMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DTSCHEMA_TOKEN.sub(_dtschema_replace, text)
