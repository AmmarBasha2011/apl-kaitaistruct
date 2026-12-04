# مكتبة kaitaistruct للغة APL

مكتبة kaitaistruct للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kaitaistruct`.

## التثبيت

```
عمار مكتبة تحميل kaitaistruct
```

أو من داخل مشروعك:

```apl
استورد kaitaistruct
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kaitaistruct`، فلازم تكون متسطبة:

```
pip install kaitaistruct
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 92، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيتيستروكت_اقرأ_اكتب_كيتي_ستروكت` | `kaitaistruct.ReadWriteKaitaiStruct` | دالة |
| `كيتيستروكت_فاليداتيون_جريتير_ثان_خطأ` | `kaitaistruct.ValidationGreaterThanError` | دالة |
| `كيتيستروكت_فاليداتيون_فيليد_خطأ` | `kaitaistruct.ValidationFailedError` | دالة |
| `كيتيستروكت_فاليداتيون_ليس_ثان_خطأ` | `kaitaistruct.ValidationLessThanError` | دالة |
| `كيتيستروكت_فاليداتيون_نوت_أي_من_خطأ` | `kaitaistruct.ValidationNotAnyOfError` | دالة |
| `كيتيستروكت_فاليداتيون_نوت_يكوال_خطأ` | `kaitaistruct.ValidationNotEqualError` | دالة |
| `كيتيستروكت_فاليداتيون_نوت_ين_ينوم_خطأ` | `kaitaistruct.ValidationNotInEnumError` | دالة |
| `كيتيستروكت_فاليداتيون_يكسبر_خطأ` | `kaitaistruct.ValidationExprError` | دالة |
| `كيتيستروكت_كونسيستينسي_خطأ` | `kaitaistruct.ConsistencyError` | دالة |
| `كيتيستروكت_كونسيستينسي_نوت_تشيكيد_خطأ` | `kaitaistruct.ConsistencyNotCheckedError` | دالة |
| `كيتيستروكت_كيتي_تدفق` | `kaitaistruct.KaitaiStream` | دالة |
| `كيتيستروكت_كيتي_تدفق_أضف_تشيلد_تدفق` | `kaitaistruct.KaitaiStream.add_child_stream` | دالة |
| `كيتيستروكت_كيتي_تدفق_أغلق` | `kaitaistruct.KaitaiStream.close` | دالة |
| `كيتيستروكت_كيتي_تدفق_إلى_بيت_اري` | `kaitaistruct.KaitaiStream.to_byte_array` | دالة |
| `كيتيستروكت_كيتي_تدفق_ابحث` | `kaitaistruct.KaitaiStream.seek` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بايتات` | `kaitaistruct.KaitaiStream.read_bytes` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_تيرم` | `kaitaistruct.KaitaiStream.read_bytes_term` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_تيرم_مولتي` | `kaitaistruct.KaitaiStream.read_bytes_term_multi` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_فول` | `kaitaistruct.KaitaiStream.read_bytes_full` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح` | `kaitaistruct.KaitaiStream.read_bits_int` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح_بي` | `kaitaistruct.KaitaiStream.read_bits_int_be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح_لي` | `kaitaistruct.KaitaiStream.read_bits_int_le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_1` | `kaitaistruct.KaitaiStream.read_s1` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_2_بي` | `kaitaistruct.KaitaiStream.read_s2be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_2_لي` | `kaitaistruct.KaitaiStream.read_s2le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_4_بي` | `kaitaistruct.KaitaiStream.read_s4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_4_لي` | `kaitaistruct.KaitaiStream.read_s4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_8_بي` | `kaitaistruct.KaitaiStream.read_s8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_س_8_لي` | `kaitaistruct.KaitaiStream.read_s8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_ف_4_بي` | `kaitaistruct.KaitaiStream.read_f4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_ف_4_لي` | `kaitaistruct.KaitaiStream.read_f4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_ف_8_بي` | `kaitaistruct.KaitaiStream.read_f8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_ف_8_لي` | `kaitaistruct.KaitaiStream.read_f8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_1` | `kaitaistruct.KaitaiStream.read_u1` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_2_بي` | `kaitaistruct.KaitaiStream.read_u2be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_2_لي` | `kaitaistruct.KaitaiStream.read_u2le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_4_بي` | `kaitaistruct.KaitaiStream.read_u4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_4_لي` | `kaitaistruct.KaitaiStream.read_u4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_8_بي` | `kaitaistruct.KaitaiStream.read_u8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اقرأ_و_8_لي` | `kaitaistruct.KaitaiStream.read_u8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_اليجن_إلى_بيت` | `kaitaistruct.KaitaiStream.write_align_to_byte` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_باك_تشيلد_ستريمس` | `kaitaistruct.KaitaiStream.write_back_child_streams` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_بايتات` | `kaitaistruct.KaitaiStream.write_bytes` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_بايتات_حد` | `kaitaistruct.KaitaiStream.write_bytes_limit` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_بيتس_صحيح_بي` | `kaitaistruct.KaitaiStream.write_bits_int_be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_بيتس_صحيح_لي` | `kaitaistruct.KaitaiStream.write_bits_int_le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_1` | `kaitaistruct.KaitaiStream.write_s1` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_2_بي` | `kaitaistruct.KaitaiStream.write_s2be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_2_لي` | `kaitaistruct.KaitaiStream.write_s2le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_4_بي` | `kaitaistruct.KaitaiStream.write_s4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_4_لي` | `kaitaistruct.KaitaiStream.write_s4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_8_بي` | `kaitaistruct.KaitaiStream.write_s8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_س_8_لي` | `kaitaistruct.KaitaiStream.write_s8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_ف_4_بي` | `kaitaistruct.KaitaiStream.write_f4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_ف_4_لي` | `kaitaistruct.KaitaiStream.write_f4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_ف_8_بي` | `kaitaistruct.KaitaiStream.write_f8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_ف_8_لي` | `kaitaistruct.KaitaiStream.write_f8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_1` | `kaitaistruct.KaitaiStream.write_u1` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_2_بي` | `kaitaistruct.KaitaiStream.write_u2be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_2_لي` | `kaitaistruct.KaitaiStream.write_u2le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_4_بي` | `kaitaistruct.KaitaiStream.write_u4be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_4_لي` | `kaitaistruct.KaitaiStream.write_u4le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_8_بي` | `kaitaistruct.KaitaiStream.write_u8be` | دالة |
| `كيتيستروكت_كيتي_تدفق_اكتب_و_8_لي` | `kaitaistruct.KaitaiStream.write_u8le` | دالة |
| `كيتيستروكت_كيتي_تدفق_اليجن_إلى_بيت` | `kaitaistruct.KaitaiStream.align_to_byte` | دالة |
| `كيتيستروكت_كيتي_تدفق_بايتات_تيرمينات` | `kaitaistruct.KaitaiStream.bytes_terminate` | دالة |
| `كيتيستروكت_كيتي_تدفق_بايتات_تيرمينات_مولتي` | `kaitaistruct.KaitaiStream.bytes_terminate_multi` | دالة |
| `كيتيستروكت_كيتي_تدفق_بايتات_ستريب_يمين` | `kaitaistruct.KaitaiStream.bytes_strip_right` | دالة |
| `كيتيستروكت_كيتي_تدفق_بروسيس_دوّر_يسار` | `kaitaistruct.KaitaiStream.process_rotate_left` | دالة |
| `كيتيستروكت_كيتي_تدفق_بروسيس_كسور_كثير` | `kaitaistruct.KaitaiStream.process_xor_many` | دالة |
| `كيتيستروكت_كيتي_تدفق_بروسيس_كسور_واحد` | `kaitaistruct.KaitaiStream.process_xor_one` | دالة |
| `كيتيستروكت_كيتي_تدفق_بوس` | `kaitaistruct.KaitaiStream.pos` | دالة |
| `كيتيستروكت_كيتي_تدفق_بيت_اري_أدنى` | `kaitaistruct.KaitaiStream.byte_array_min` | دالة |
| `كيتيستروكت_كيتي_تدفق_بيت_اري_أقصى` | `kaitaistruct.KaitaiStream.byte_array_max` | دالة |
| `كيتيستروكت_كيتي_تدفق_بيت_اري_فهرس` | `kaitaistruct.KaitaiStream.byte_array_index` | دالة |
| `كيتيستروكت_كيتي_تدفق_بيت_اري_فهرس_من` | `kaitaistruct.KaitaiStream.byte_array_index_of` | دالة |
| `كيتيستروكت_كيتي_تدفق_بيت_فروم_صحيح` | `kaitaistruct.KaitaiStream.byte_from_int` | دالة |
| `كيتيستروكت_كيتي_تدفق_حجم` | `kaitaistruct.KaitaiStream.size` | دالة |
| `كيتيستروكت_كيتي_تدفق_ريسولف_ينوم` | `kaitaistruct.KaitaiStream.resolve_enum` | دالة |
| `كيتيستروكت_كيتي_تدفق_صحيح_فروم_بيت` | `kaitaistruct.KaitaiStream.int_from_byte` | دالة |
| `كيتيستروكت_كيتي_تدفق_هل_يوف` | `kaitaistruct.KaitaiStream.is_eof` | دالة |
| `كيتيستروكت_كيتي_تدفق_ينسور_ثابت_كونتينتس` | `kaitaistruct.KaitaiStream.ensure_fixed_contents` | دالة |
| `كيتيستروكت_كيتي_ستروكت` | `kaitaistruct.KaitaiStruct` | دالة |
| `كيتيستروكت_كيتي_ستروكت_أغلق` | `kaitaistruct.KaitaiStruct.close` | دالة |
| `كيتيستروكت_كيتي_ستروكت_خطأ` | `kaitaistruct.KaitaiStructError` | دالة |
| `كيتيستروكت_كيتي_ستروكت_فروم_بايتات` | `kaitaistruct.KaitaiStruct.from_bytes` | دالة |
| `كيتيستروكت_كيتي_ستروكت_فروم_ملف` | `kaitaistruct.KaitaiStruct.from_file` | دالة |
| `كيتيستروكت_كيتي_ستروكت_فروم_يو` | `kaitaistruct.KaitaiStruct.from_io` | دالة |
| `كيتيستروكت_نهاية_من_تدفق_خطأ` | `kaitaistruct.EndOfStreamError` | دالة |
| `كيتيستروكت_نو_تيرميناتور_فاوند_خطأ` | `kaitaistruct.NoTerminatorFoundError` | دالة |
| `كيتيستروكت_ونديسيديد_ينديانيس_خطأ` | `kaitaistruct.UndecidedEndiannessError` | دالة |
| `كيتيستروكت_ينفاليد_ارجومينت_خطأ` | `kaitaistruct.InvalidArgumentError` | دالة |
| `كيتيستروكت_PY2` | `kaitaistruct.PY2` | ثابت |
| `كيتيستروكت_SEEK_CUR` | `kaitaistruct.SEEK_CUR` | ثابت |
| `كيتيستروكت_SEEK_END` | `kaitaistruct.SEEK_END` | ثابت |
