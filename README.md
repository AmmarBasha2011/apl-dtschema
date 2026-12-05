# مكتبة dtschema للغة APL

مكتبة dtschema للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dtschema`.

## التثبيت

```
عمار مكتبة تحميل dtschema
```

أو من داخل مشروعك:

```apl
استورد dtschema
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dtschema`، فلازم تكون متسطبة:

```
pip install dtschema
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 85، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دتستشيما_تشيك_كومباتيبل_مين` | `dtschema.check_compatible.main` | دالة |
| `دتستشيما_دتب_2_بي_مين` | `dtschema.dtb2py.main` | دالة |
| `دتستشيما_دتب_بايتات_إلى_نص` | `dtschema.dtb.bytes_to_string` | دالة |
| `دتستشيما_دتب_بروب_قيمة` | `dtschema.dtb.prop_value` | دالة |
| `دتستشيما_دتب_بروسيس_فيكسوبس` | `dtschema.dtb.process_fixups` | دالة |
| `دتستشيما_دتب_بروسيس_لوكال_فيكسوبس` | `dtschema.dtb.process_local_fixups` | دالة |
| `دتستشيما_دتب_جلب_ستريد` | `dtschema.dtb.get_stride` | دالة |
| `دتستشيما_دتب_فاليدات_ستشيما_جمّع` | `dtschema.dtb_validate.schema_group` | دالة |
| `دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_دتب` | `dtschema.dtb_validate.schema_group.check_dtb` | دالة |
| `دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_سوبتري` | `dtschema.dtb_validate.schema_group.check_subtree` | دالة |
| `دتستشيما_دتب_فاليدات_ستشيما_جمّع_تشيك_نود` | `dtschema.dtb_validate.schema_group.check_node` | دالة |
| `دتستشيما_دتب_فاليدات_ستشيما_جمّع_يميت_دياجنوستيك` | `dtschema.dtb_validate.schema_group.emit_diagnostic` | دالة |
| `دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة` | `dtschema.dtb_validate.validation_cache` | دالة |
| `دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة_حمّل` | `dtschema.dtb_validate.validation_cache.load` | دالة |
| `دتستشيما_دتب_فاليدات_فاليداتيون_ذاكرة_مؤقتة_ستور` | `dtschema.dtb_validate.validation_cache.store` | دالة |
| `دتستشيما_دتب_فاليدات_مين` | `dtschema.dtb_validate.main` | دالة |
| `دتستشيما_دتب_فدت_سكان_نود` | `dtschema.dtb.fdt_scan_node` | دالة |
| `دتستشيما_دتب_فدت_ونفلاتين` | `dtschema.dtb.fdt_unflatten` | دالة |
| `دتستشيما_دتب_فيكسوب_ادريسيس` | `dtschema.dtb.fixup_addresses` | دالة |
| `دتستشيما_دتب_فيكسوب_جبيوس` | `dtschema.dtb.fixup_gpios` | دالة |
| `دتستشيما_دتب_فيكسوب_فاندليس` | `dtschema.dtb.fixup_phandles` | دالة |
| `دتستشيما_دتب_فيكسوب_ينتيروبتس` | `dtschema.dtb.fixup_interrupts` | دالة |
| `دتستشيما_دتب_فيكسوب_يومو_طبّق` | `dtschema.dtb.fixup_iommu_map` | دالة |
| `دتستشيما_دتب_نود_بروبس` | `dtschema.dtb.node_props` | دالة |
| `دتستشيما_دوك_فاليدات_تشيك_دوك` | `dtschema.doc_validate.check_doc` | دالة |
| `دتستشيما_دوك_فاليدات_مين` | `dtschema.doc_validate.main` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما` | `dtschema.schema.DTSchema` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_انوتات_خطأ` | `dtschema.schema.DTSchema.annotate_error` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_تشيك_ستشيما_ريفس` | `dtschema.schema.DTSchema.check_schema_refs` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_تكرار_يرورس` | `dtschema.schema.DTSchema.iter_errors` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_ريتريف` | `dtschema.schema.DTSchema.retrieve` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_فيكسوب` | `dtschema.schema.DTSchema.fixup` | دالة |
| `دتستشيما_ستشيما_DT_ستشيما_هل_فاليد` | `dtschema.schema.DTSchema.is_valid` | دالة |
| `دتستشيما_ستشيما_جلب_سطر_كول` | `dtschema.schema.get_line_col` | دالة |
| `دتستشيما_ستشيما_مسار_إلى_وبج` | `dtschema.schema.path_to_obj` | دالة |
| `دتستشيما_سيجينت_هاندلير` | `dtschema.sigint_handler` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور` | `dtschema.validator.DTValidator` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_انوتات_خطأ` | `dtschema.validator.DTValidator.annotate_error` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_كل` | `dtschema.validator.DTValidator.property_get_all` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_نوع` | `dtschema.validator.DTValidator.property_get_type` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_جلب_نوع_ديم` | `dtschema.validator.DTValidator.property_get_type_dim` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_بروبيرتي_يملك_ثابت_ديمينسيونس` | `dtschema.validator.DTValidator.property_has_fixed_dimensions` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_تشيك_دوبليكات_بروبيرتي_أنواع` | `dtschema.validator.DTValidator.check_duplicate_property_types` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_تشيك_ميسينج_بروبيرتي_أنواع` | `dtschema.validator.DTValidator.check_missing_property_types` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_تكرار_يرورس` | `dtschema.validator.DTValidator.iter_errors` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_جلب_وندوكومينتيد_كومباتيبليس` | `dtschema.validator.DTValidator.get_undocumented_compatibles` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_ديكود_دتب` | `dtschema.validator.DTValidator.decode_dtb` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_ريتريف` | `dtschema.validator.DTValidator.retrieve` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_فاليدات` | `dtschema.validator.DTValidator.validate` | دالة |
| `دتستشيما_فاليداتور_DT_فاليداتور_ماك_بروبيرتي_نوع_ذاكرة_مؤقتة` | `dtschema.validator.DTValidator.make_property_type_cache` | دالة |
| `دتستشيما_فاليداتور_بروسيس_ستشيما` | `dtschema.validator.process_schema` | دالة |
| `دتستشيما_فاليداتور_بروسيس_ستشيماس` | `dtschema.validator.process_schemas` | دالة |
| `دتستشيما_فاليداتور_جلب_بروب_أنواع` | `dtschema.validator.get_prop_types` | دالة |
| `دتستشيما_فاليداتور_ماك_كومباتيبل_ستشيما` | `dtschema.validator.make_compatible_schema` | دالة |
| `دتستشيما_فاليداتور_نوع_حجم` | `dtschema.validator.typeSize` | دالة |
| `دتستشيما_فاليداتور_يكستراكت_أنواع` | `dtschema.validator.extract_types` | دالة |
| `دتستشيما_فيكسوبس_أضف_سيليكت_ستشيما` | `dtschema.fixups.add_select_schema` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_ستشيما` | `dtschema.fixups.fixup_schema` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_ستشيما_إلى_201909` | `dtschema.fixups.fixup_schema_to_201909` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_ستشيما_إلى_202012` | `dtschema.fixups.fixup_schema_to_202012` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_سوب_ستشيما` | `dtschema.fixups.fixup_sub_schema` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_فالس` | `dtschema.fixups.fixup_vals` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_نود_بروبس` | `dtschema.fixups.fixup_node_props` | دالة |
| `دتستشيما_فيكسوبس_فيكسوب_ينتيروبتس` | `dtschema.fixups.fixup_interrupts` | دالة |
| `دتستشيما_فيكسوبس_كونفيرت_إلى_قاموس` | `dtschema.fixups.convert_to_dict` | دالة |
| `دتستشيما_فيكسوبس_والك_بروبيرتيس` | `dtschema.fixups.walk_properties` | دالة |
| `دتستشيما_كمب_ستشيما_بروب_جينيراتور` | `dtschema.cmp_schema.prop_generator` | دالة |
| `دتستشيما_كمب_ستشيما_تشيك_جديد_عناصر` | `dtschema.cmp_schema.check_new_items` | دالة |
| `دتستشيما_كمب_ستشيما_تشيك_ديبريكاتيد_بروبيرتي` | `dtschema.cmp_schema.check_deprecated_property` | دالة |
| `دتستشيما_كمب_ستشيما_تشيك_ريكويريد` | `dtschema.cmp_schema.check_required` | دالة |
| `دتستشيما_كمب_ستشيما_تشيك_ريموفيد_بروبيرتي` | `dtschema.cmp_schema.check_removed_property` | دالة |
| `دتستشيما_كمب_ستشيما_ستشيما_جلب_فروم_مسار` | `dtschema.cmp_schema.schema_get_from_path` | دالة |
| `دتستشيما_كمب_ستشيما_مسار_قائمة_إلى_نص` | `dtschema.cmp_schema.path_list_to_str` | دالة |
| `دتستشيما_كمب_ستشيما_مين` | `dtschema.cmp_schema.main` | دالة |
| `دتستشيما_ليب_سيزيد_صحيح` | `dtschema.lib.sized_int` | دالة |
| `دتستشيما_ليب_عنصر_جينيراتور` | `dtschema.lib.item_generator` | دالة |
| `دتستشيما_ليب_فورمات_خطأ` | `dtschema.lib.format_error` | دالة |
| `دتستشيما_ليب_يكستراكت_كومباتيبليس` | `dtschema.lib.extract_compatibles` | دالة |
| `دتستشيما_ليب_يكستراكت_نود_كومباتيبليس` | `dtschema.lib.extract_node_compatibles` | دالة |
| `دتستشيما_مك_ستشيما_مين` | `dtschema.mk_schema.main` | دالة |
| `دتستشيما_يكستراكت_بروبس_مين` | `dtschema.extract_props.main` | دالة |
| `دتستشيما_يكستراكت_كومباتيبليس_عنصر_جينيراتور` | `dtschema.extract_compatibles.item_generator` | دالة |
| `دتستشيما_يكستراكت_كومباتيبليس_مين` | `dtschema.extract_compatibles.main` | دالة |
| `دتستشيما_يكستراكت_يكسامبل_سيجينت_هاندلير` | `dtschema.extract_example.sigint_handler` | دالة |
| `دتستشيما_يكستراكت_يكسامبل_مين` | `dtschema.extract_example.main` | دالة |
| `دتستشيما_دتب_فاليدات_CACHE_DTB_فيلينام` | `dtschema.dtb_validate.CACHE_DTB_FILENAME` | ثابت |
| `دتستشيما_دتب_فاليدات_CACHE_فيرسيون` | `dtschema.dtb_validate.CACHE_VERSION` | ثابت |
