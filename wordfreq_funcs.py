"""مولّد تلقائياً — مكتبة wordfreq لـ APL.

مكتبة wordfreq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wordfreq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WORDFREQ_FUNCS = {
    "وردفريق_أرقام_بينفورد_فريق": "wordfreq.numbers.benford_freq",
    "وردفريق_أرقام_ديجيت_فريق": "wordfreq.numbers.digit_freq",
    "وردفريق_أرقام_سماش_أرقام": "wordfreq.numbers.smash_numbers",
    "وردفريق_أرقام_سنة_فريق": "wordfreq.numbers.year_freq",
    "وردفريق_أرقام_يملك_ديجيت_تسلسل": "wordfreq.numbers.has_digit_sequence",
    "وردفريق_افيلابل_لانجواجيس": "wordfreq.available_languages",
    "وردفريق_اقرأ_ك_باك": "wordfreq.read_cBpack",
    "وردفريق_بريبروسيس_احذف_ماركس": "wordfreq.preprocess.remove_marks",
    "وردفريق_بريبروسيس_بريبروسيس_نص": "wordfreq.preprocess.preprocess_text",
    "وردفريق_بريبروسيس_سيديلاس_إلى_كوماس": "wordfreq.preprocess.cedillas_to_commas",
    "وردفريق_بريبروسيس_كاسيفولد_ويث_ي_دوتس": "wordfreq.preprocess.casefold_with_i_dots",
    "وردفريق_بريبروسيس_كوماس_إلى_سيديلاس": "wordfreq.preprocess.commas_to_cedillas",
    "وردفريق_ترانسليتيرات_ترانسليتيرات": "wordfreq.transliterate.transliterate",
    "وردفريق_تشينيس_جيبا_توكينيز": "wordfreq.chinese.jieba_tokenize",
    "وردفريق_تشينيس_سيمبليفي_تشينيس": "wordfreq.chinese.simplify_chinese",
    "وردفريق_تكرار_وردليست": "wordfreq.iter_wordlist",
    "وردفريق_توكينس_توكينيز": "wordfreq.tokens.tokenize",
    "وردفريق_توكينس_سيمبل_توكينيز": "wordfreq.tokens.simple_tokenize",
    "وردفريق_توكينس_لوسي_توكينيز": "wordfreq.tokens.lossy_tokenize",
    "وردفريق_زيبف_إلى_فريق": "wordfreq.zipf_to_freq",
    "وردفريق_زيبف_فريكوينسي": "wordfreq.zipf_frequency",
    "وردفريق_عشوائي_اسي_كلمات": "wordfreq.random_ascii_words",
    "وردفريق_عشوائي_كلمات": "wordfreq.random_words",
    "وردفريق_فريق_إلى_زيبف": "wordfreq.freq_to_zipf",
    "وردفريق_ك_B_إلى_زيبف": "wordfreq.cB_to_zipf",
    "وردفريق_ك_B_إلى_فريق": "wordfreq.cB_to_freq",
    "وردفريق_كلمة_فريكوينسي": "wordfreq.word_frequency",
    "وردفريق_وتيل_بيانات_مسار": "wordfreq.util.data_path",
}

WORDFREQ_CONSTS = {
    "وردفريق_CACHE_SIZE": "wordfreq.CACHE_SIZE",
    "وردفريق_أرقام_NOT_YEAR_PROB": "wordfreq.numbers.NOT_YEAR_PROB",
    "وردفريق_أرقام_YEAR_LOG_PEAK": "wordfreq.numbers.YEAR_LOG_PEAK",
    "وردفريق_أرقام_بلاتيو_WIDTH": "wordfreq.numbers.PLATEAU_WIDTH",
    "وردفريق_أرقام_ريفيرينك_YEAR": "wordfreq.numbers.REFERENCE_YEAR",
    "وردفريق_توكينس_EXTRA_جابانيس_تشاراكتيرس": "wordfreq.tokens.EXTRA_JAPANESE_CHARACTERS",
    "وردفريق_توكينس_سباسيليس_EXPR": "wordfreq.tokens.SPACELESS_EXPR",
    "وردفريق_توكينس_ينيتيال_VOWEL_EXPR": "wordfreq.tokens.INITIAL_VOWEL_EXPR",
    "وردفريق_لانجواج_معلومات_EXTRA_جابانيس_تشاراكتيرس": "wordfreq.language_info.EXTRA_JAPANESE_CHARACTERS",
    "وردفريق_ينفيريد_SPACE_عامل": "wordfreq.INFERRED_SPACE_FACTOR",
}

IMPORT_MODULES = ['wordfreq', 'wordfreq.chinese', 'wordfreq.language_info', 'wordfreq.numbers', 'wordfreq.preprocess', 'wordfreq.tokens', 'wordfreq.transliterate', 'wordfreq.util']
IMPORT_CHECK = r"(?<![\w.])(?:wordfreq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WORDFREQ_HELP = [
    "# wordfreq - مكتبة wordfreq للغة APL",
]

_WORDFREQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wordfreq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WORDFREQ_CONSTS:
        return WORDFREQ_CONSTS[word]
    if word in WORDFREQ_FUNCS:
        return WORDFREQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WORDFREQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WORDFREQ_TOKEN.sub(_wordfreq_replace, text)
