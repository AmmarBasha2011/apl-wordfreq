Last updated: 2026-12-04

# مكتبة wordfreq للغة APL

مكتبة wordfreq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wordfreq`.

## التثبيت

```
عمار مكتبة تحميل wordfreq
```

أو من داخل مشروعك:

```apl
استورد wordfreq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wordfreq`، فلازم تكون متسطبة:

```
pip install wordfreq
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 28، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وردفريق_أرقام_بينفورد_فريق` | `wordfreq.numbers.benford_freq` | دالة |
| `وردفريق_أرقام_ديجيت_فريق` | `wordfreq.numbers.digit_freq` | دالة |
| `وردفريق_أرقام_سماش_أرقام` | `wordfreq.numbers.smash_numbers` | دالة |
| `وردفريق_أرقام_سنة_فريق` | `wordfreq.numbers.year_freq` | دالة |
| `وردفريق_أرقام_يملك_ديجيت_تسلسل` | `wordfreq.numbers.has_digit_sequence` | دالة |
| `وردفريق_افيلابل_لانجواجيس` | `wordfreq.available_languages` | دالة |
| `وردفريق_اقرأ_ك_باك` | `wordfreq.read_cBpack` | دالة |
| `وردفريق_بريبروسيس_احذف_ماركس` | `wordfreq.preprocess.remove_marks` | دالة |
| `وردفريق_بريبروسيس_بريبروسيس_نص` | `wordfreq.preprocess.preprocess_text` | دالة |
| `وردفريق_بريبروسيس_سيديلاس_إلى_كوماس` | `wordfreq.preprocess.cedillas_to_commas` | دالة |
| `وردفريق_بريبروسيس_كاسيفولد_ويث_ي_دوتس` | `wordfreq.preprocess.casefold_with_i_dots` | دالة |
| `وردفريق_بريبروسيس_كوماس_إلى_سيديلاس` | `wordfreq.preprocess.commas_to_cedillas` | دالة |
| `وردفريق_ترانسليتيرات_ترانسليتيرات` | `wordfreq.transliterate.transliterate` | دالة |
| `وردفريق_تشينيس_جيبا_توكينيز` | `wordfreq.chinese.jieba_tokenize` | دالة |
| `وردفريق_تشينيس_سيمبليفي_تشينيس` | `wordfreq.chinese.simplify_chinese` | دالة |
| `وردفريق_تكرار_وردليست` | `wordfreq.iter_wordlist` | دالة |
| `وردفريق_توكينس_توكينيز` | `wordfreq.tokens.tokenize` | دالة |
| `وردفريق_توكينس_سيمبل_توكينيز` | `wordfreq.tokens.simple_tokenize` | دالة |
| `وردفريق_توكينس_لوسي_توكينيز` | `wordfreq.tokens.lossy_tokenize` | دالة |
| `وردفريق_زيبف_إلى_فريق` | `wordfreq.zipf_to_freq` | دالة |
| `وردفريق_زيبف_فريكوينسي` | `wordfreq.zipf_frequency` | دالة |
| `وردفريق_عشوائي_اسي_كلمات` | `wordfreq.random_ascii_words` | دالة |
| `وردفريق_عشوائي_كلمات` | `wordfreq.random_words` | دالة |
| `وردفريق_فريق_إلى_زيبف` | `wordfreq.freq_to_zipf` | دالة |
| `وردفريق_ك_B_إلى_زيبف` | `wordfreq.cB_to_zipf` | دالة |
| `وردفريق_ك_B_إلى_فريق` | `wordfreq.cB_to_freq` | دالة |
| `وردفريق_كلمة_فريكوينسي` | `wordfreq.word_frequency` | دالة |
| `وردفريق_وتيل_بيانات_مسار` | `wordfreq.util.data_path` | دالة |
| `وردفريق_CACHE_SIZE` | `wordfreq.CACHE_SIZE` | ثابت |
| `وردفريق_أرقام_NOT_YEAR_PROB` | `wordfreq.numbers.NOT_YEAR_PROB` | ثابت |
| `وردفريق_أرقام_YEAR_LOG_PEAK` | `wordfreq.numbers.YEAR_LOG_PEAK` | ثابت |
| `وردفريق_أرقام_بلاتيو_WIDTH` | `wordfreq.numbers.PLATEAU_WIDTH` | ثابت |
| `وردفريق_أرقام_ريفيرينك_YEAR` | `wordfreq.numbers.REFERENCE_YEAR` | ثابت |
| `وردفريق_توكينس_EXTRA_جابانيس_تشاراكتيرس` | `wordfreq.tokens.EXTRA_JAPANESE_CHARACTERS` | ثابت |
| `وردفريق_توكينس_سباسيليس_EXPR` | `wordfreq.tokens.SPACELESS_EXPR` | ثابت |
| `وردفريق_توكينس_ينيتيال_VOWEL_EXPR` | `wordfreq.tokens.INITIAL_VOWEL_EXPR` | ثابت |
| `وردفريق_لانجواج_معلومات_EXTRA_جابانيس_تشاراكتيرس` | `wordfreq.language_info.EXTRA_JAPANESE_CHARACTERS` | ثابت |
| `وردفريق_ينفيريد_SPACE_عامل` | `wordfreq.INFERRED_SPACE_FACTOR` | ثابت |
