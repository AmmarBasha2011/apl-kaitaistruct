"""مولّد تلقائياً — مكتبة kaitaistruct لـ APL.

مكتبة kaitaistruct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kaitaistruct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KAITAISTRUCT_FUNCS = {
    "كيتيستروكت_اقرأ_اكتب_كيتي_ستروكت": "kaitaistruct.ReadWriteKaitaiStruct",
    "كيتيستروكت_فاليداتيون_جريتير_ثان_خطأ": "kaitaistruct.ValidationGreaterThanError",
    "كيتيستروكت_فاليداتيون_فيليد_خطأ": "kaitaistruct.ValidationFailedError",
    "كيتيستروكت_فاليداتيون_ليس_ثان_خطأ": "kaitaistruct.ValidationLessThanError",
    "كيتيستروكت_فاليداتيون_نوت_أي_من_خطأ": "kaitaistruct.ValidationNotAnyOfError",
    "كيتيستروكت_فاليداتيون_نوت_يكوال_خطأ": "kaitaistruct.ValidationNotEqualError",
    "كيتيستروكت_فاليداتيون_نوت_ين_ينوم_خطأ": "kaitaistruct.ValidationNotInEnumError",
    "كيتيستروكت_فاليداتيون_يكسبر_خطأ": "kaitaistruct.ValidationExprError",
    "كيتيستروكت_كونسيستينسي_خطأ": "kaitaistruct.ConsistencyError",
    "كيتيستروكت_كونسيستينسي_نوت_تشيكيد_خطأ": "kaitaistruct.ConsistencyNotCheckedError",
    "كيتيستروكت_كيتي_تدفق": "kaitaistruct.KaitaiStream",
    "كيتيستروكت_كيتي_تدفق_أضف_تشيلد_تدفق": "kaitaistruct.KaitaiStream.add_child_stream",
    "كيتيستروكت_كيتي_تدفق_أغلق": "kaitaistruct.KaitaiStream.close",
    "كيتيستروكت_كيتي_تدفق_إلى_بيت_اري": "kaitaistruct.KaitaiStream.to_byte_array",
    "كيتيستروكت_كيتي_تدفق_ابحث": "kaitaistruct.KaitaiStream.seek",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بايتات": "kaitaistruct.KaitaiStream.read_bytes",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_تيرم": "kaitaistruct.KaitaiStream.read_bytes_term",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_تيرم_مولتي": "kaitaistruct.KaitaiStream.read_bytes_term_multi",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بايتات_فول": "kaitaistruct.KaitaiStream.read_bytes_full",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح": "kaitaistruct.KaitaiStream.read_bits_int",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح_بي": "kaitaistruct.KaitaiStream.read_bits_int_be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_بيتس_صحيح_لي": "kaitaistruct.KaitaiStream.read_bits_int_le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_1": "kaitaistruct.KaitaiStream.read_s1",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_2_بي": "kaitaistruct.KaitaiStream.read_s2be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_2_لي": "kaitaistruct.KaitaiStream.read_s2le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_4_بي": "kaitaistruct.KaitaiStream.read_s4be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_4_لي": "kaitaistruct.KaitaiStream.read_s4le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_8_بي": "kaitaistruct.KaitaiStream.read_s8be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_س_8_لي": "kaitaistruct.KaitaiStream.read_s8le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_ف_4_بي": "kaitaistruct.KaitaiStream.read_f4be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_ف_4_لي": "kaitaistruct.KaitaiStream.read_f4le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_ف_8_بي": "kaitaistruct.KaitaiStream.read_f8be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_ف_8_لي": "kaitaistruct.KaitaiStream.read_f8le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_1": "kaitaistruct.KaitaiStream.read_u1",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_2_بي": "kaitaistruct.KaitaiStream.read_u2be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_2_لي": "kaitaistruct.KaitaiStream.read_u2le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_4_بي": "kaitaistruct.KaitaiStream.read_u4be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_4_لي": "kaitaistruct.KaitaiStream.read_u4le",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_8_بي": "kaitaistruct.KaitaiStream.read_u8be",
    "كيتيستروكت_كيتي_تدفق_اقرأ_و_8_لي": "kaitaistruct.KaitaiStream.read_u8le",
    "كيتيستروكت_كيتي_تدفق_اكتب_اليجن_إلى_بيت": "kaitaistruct.KaitaiStream.write_align_to_byte",
    "كيتيستروكت_كيتي_تدفق_اكتب_باك_تشيلد_ستريمس": "kaitaistruct.KaitaiStream.write_back_child_streams",
    "كيتيستروكت_كيتي_تدفق_اكتب_بايتات": "kaitaistruct.KaitaiStream.write_bytes",
    "كيتيستروكت_كيتي_تدفق_اكتب_بايتات_حد": "kaitaistruct.KaitaiStream.write_bytes_limit",
    "كيتيستروكت_كيتي_تدفق_اكتب_بيتس_صحيح_بي": "kaitaistruct.KaitaiStream.write_bits_int_be",
    "كيتيستروكت_كيتي_تدفق_اكتب_بيتس_صحيح_لي": "kaitaistruct.KaitaiStream.write_bits_int_le",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_1": "kaitaistruct.KaitaiStream.write_s1",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_2_بي": "kaitaistruct.KaitaiStream.write_s2be",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_2_لي": "kaitaistruct.KaitaiStream.write_s2le",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_4_بي": "kaitaistruct.KaitaiStream.write_s4be",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_4_لي": "kaitaistruct.KaitaiStream.write_s4le",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_8_بي": "kaitaistruct.KaitaiStream.write_s8be",
    "كيتيستروكت_كيتي_تدفق_اكتب_س_8_لي": "kaitaistruct.KaitaiStream.write_s8le",
    "كيتيستروكت_كيتي_تدفق_اكتب_ف_4_بي": "kaitaistruct.KaitaiStream.write_f4be",
    "كيتيستروكت_كيتي_تدفق_اكتب_ف_4_لي": "kaitaistruct.KaitaiStream.write_f4le",
    "كيتيستروكت_كيتي_تدفق_اكتب_ف_8_بي": "kaitaistruct.KaitaiStream.write_f8be",
    "كيتيستروكت_كيتي_تدفق_اكتب_ف_8_لي": "kaitaistruct.KaitaiStream.write_f8le",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_1": "kaitaistruct.KaitaiStream.write_u1",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_2_بي": "kaitaistruct.KaitaiStream.write_u2be",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_2_لي": "kaitaistruct.KaitaiStream.write_u2le",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_4_بي": "kaitaistruct.KaitaiStream.write_u4be",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_4_لي": "kaitaistruct.KaitaiStream.write_u4le",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_8_بي": "kaitaistruct.KaitaiStream.write_u8be",
    "كيتيستروكت_كيتي_تدفق_اكتب_و_8_لي": "kaitaistruct.KaitaiStream.write_u8le",
    "كيتيستروكت_كيتي_تدفق_اليجن_إلى_بيت": "kaitaistruct.KaitaiStream.align_to_byte",
    "كيتيستروكت_كيتي_تدفق_بايتات_تيرمينات": "kaitaistruct.KaitaiStream.bytes_terminate",
    "كيتيستروكت_كيتي_تدفق_بايتات_تيرمينات_مولتي": "kaitaistruct.KaitaiStream.bytes_terminate_multi",
    "كيتيستروكت_كيتي_تدفق_بايتات_ستريب_يمين": "kaitaistruct.KaitaiStream.bytes_strip_right",
    "كيتيستروكت_كيتي_تدفق_بروسيس_دوّر_يسار": "kaitaistruct.KaitaiStream.process_rotate_left",
    "كيتيستروكت_كيتي_تدفق_بروسيس_كسور_كثير": "kaitaistruct.KaitaiStream.process_xor_many",
    "كيتيستروكت_كيتي_تدفق_بروسيس_كسور_واحد": "kaitaistruct.KaitaiStream.process_xor_one",
    "كيتيستروكت_كيتي_تدفق_بوس": "kaitaistruct.KaitaiStream.pos",
    "كيتيستروكت_كيتي_تدفق_بيت_اري_أدنى": "kaitaistruct.KaitaiStream.byte_array_min",
    "كيتيستروكت_كيتي_تدفق_بيت_اري_أقصى": "kaitaistruct.KaitaiStream.byte_array_max",
    "كيتيستروكت_كيتي_تدفق_بيت_اري_فهرس": "kaitaistruct.KaitaiStream.byte_array_index",
    "كيتيستروكت_كيتي_تدفق_بيت_اري_فهرس_من": "kaitaistruct.KaitaiStream.byte_array_index_of",
    "كيتيستروكت_كيتي_تدفق_بيت_فروم_صحيح": "kaitaistruct.KaitaiStream.byte_from_int",
    "كيتيستروكت_كيتي_تدفق_حجم": "kaitaistruct.KaitaiStream.size",
    "كيتيستروكت_كيتي_تدفق_ريسولف_ينوم": "kaitaistruct.KaitaiStream.resolve_enum",
    "كيتيستروكت_كيتي_تدفق_صحيح_فروم_بيت": "kaitaistruct.KaitaiStream.int_from_byte",
    "كيتيستروكت_كيتي_تدفق_هل_يوف": "kaitaistruct.KaitaiStream.is_eof",
    "كيتيستروكت_كيتي_تدفق_ينسور_ثابت_كونتينتس": "kaitaistruct.KaitaiStream.ensure_fixed_contents",
    "كيتيستروكت_كيتي_ستروكت": "kaitaistruct.KaitaiStruct",
    "كيتيستروكت_كيتي_ستروكت_أغلق": "kaitaistruct.KaitaiStruct.close",
    "كيتيستروكت_كيتي_ستروكت_خطأ": "kaitaistruct.KaitaiStructError",
    "كيتيستروكت_كيتي_ستروكت_فروم_بايتات": "kaitaistruct.KaitaiStruct.from_bytes",
    "كيتيستروكت_كيتي_ستروكت_فروم_ملف": "kaitaistruct.KaitaiStruct.from_file",
    "كيتيستروكت_كيتي_ستروكت_فروم_يو": "kaitaistruct.KaitaiStruct.from_io",
    "كيتيستروكت_نهاية_من_تدفق_خطأ": "kaitaistruct.EndOfStreamError",
    "كيتيستروكت_نو_تيرميناتور_فاوند_خطأ": "kaitaistruct.NoTerminatorFoundError",
    "كيتيستروكت_ونديسيديد_ينديانيس_خطأ": "kaitaistruct.UndecidedEndiannessError",
    "كيتيستروكت_ينفاليد_ارجومينت_خطأ": "kaitaistruct.InvalidArgumentError",
}

KAITAISTRUCT_CONSTS = {
    "كيتيستروكت_PY2": "kaitaistruct.PY2",
    "كيتيستروكت_SEEK_CUR": "kaitaistruct.SEEK_CUR",
    "كيتيستروكت_SEEK_END": "kaitaistruct.SEEK_END",
}

IMPORT_MODULES = ['kaitaistruct']
IMPORT_CHECK = r"(?<![\w.])(?:kaitaistruct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KAITAISTRUCT_HELP = [
    "# kaitaistruct - مكتبة kaitaistruct للغة APL",
]

_KAITAISTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kaitaistruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KAITAISTRUCT_CONSTS:
        return KAITAISTRUCT_CONSTS[word]
    if word in KAITAISTRUCT_FUNCS:
        return KAITAISTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KAITAISTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KAITAISTRUCT_TOKEN.sub(_kaitaistruct_replace, text)
