# مكتبة http_sfv للغة APL

مكتبة http_sfv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `http_sfv`.

## التثبيت

```
عمار مكتبة تحميل http_sfv
```

أو من داخل مشروعك:

```apl
استورد http_sfv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `http_sfv`، فلازم تكون متسطبة:

```
pip install http_sfv
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 56، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتب_سف_أنواع_توكين` | `http_sfv.types.Token` | دالة |
| `هتب_سف_أنواع_ديسبلي_نص` | `http_sfv.types.DisplayString` | دالة |
| `هتب_سف_بولين_بارس_بولين` | `http_sfv.boolean.parse_boolean` | دالة |
| `هتب_سف_بولين_سير_بولين` | `http_sfv.boolean.ser_boolean` | دالة |
| `هتب_سف_بيتيسيق_بارس_بيتيسيق` | `http_sfv.byteseq.parse_byteseq` | دالة |
| `هتب_سف_بيتيسيق_سير_بيتيسيق` | `http_sfv.byteseq.ser_byteseq` | دالة |
| `هتب_سف_تاريخ_بارس_تاريخ` | `http_sfv.date.parse_date` | دالة |
| `هتب_سف_تاريخ_سير_تاريخ` | `http_sfv.date.ser_date` | دالة |
| `هتب_سف_توكين_بارس_توكين` | `http_sfv.token.parse_token` | دالة |
| `هتب_سف_توكين_سير_توكين` | `http_sfv.token.ser_token` | دالة |
| `هتب_سف_ديسبلي_نص_بارس_ديسبلي_نص` | `http_sfv.display_string.parse_display_string` | دالة |
| `هتب_سف_ديسبلي_نص_سير_ديسبلي_نص` | `http_sfv.display_string.ser_display_string` | دالة |
| `هتب_سف_ديسيمال_بارس_ديسيمال` | `http_sfv.decimal.parse_decimal` | دالة |
| `هتب_سف_ديسيمال_سير_ديسيمال` | `http_sfv.decimal.ser_decimal` | دالة |
| `هتب_سف_ديكتيوناري_ديكتيوناري` | `http_sfv.dictionary.Dictionary` | دالة |
| `هتب_سف_ديكتيوناري_ديكتيوناري_إلى_جسون` | `http_sfv.dictionary.Dictionary.to_json` | دالة |
| `هتب_سف_ديكتيوناري_ديكتيوناري_بارس_كونتينت` | `http_sfv.dictionary.Dictionary.parse_content` | دالة |
| `هتب_سف_ديكتيوناري_ديكتيوناري_فروم_جسون` | `http_sfv.dictionary.Dictionary.from_json` | دالة |
| `هتب_سف_عنصر_باراميتيرس` | `http_sfv.item.Parameters` | دالة |
| `هتب_سف_عنصر_باراميتيرس_إلى_جسون` | `http_sfv.item.Parameters.to_json` | دالة |
| `هتب_سف_عنصر_باراميتيرس_بارس` | `http_sfv.item.Parameters.parse` | دالة |
| `هتب_سف_عنصر_باراميتيرس_فروم_جسون` | `http_sfv.item.Parameters.from_json` | دالة |
| `هتب_سف_عنصر_بارس_بار_عنصر` | `http_sfv.item.parse_bare_item` | دالة |
| `هتب_سف_عنصر_سير_بار_عنصر` | `http_sfv.item.ser_bare_item` | دالة |
| `هتب_سف_عنصر_عنصر` | `http_sfv.item.Item` | دالة |
| `هتب_سف_عنصر_عنصر_إلى_جسون` | `http_sfv.item.Item.to_json` | دالة |
| `هتب_سف_عنصر_عنصر_بارس_كونتينت` | `http_sfv.item.Item.parse_content` | دالة |
| `هتب_سف_عنصر_عنصر_فروم_جسون` | `http_sfv.item.Item.from_json` | دالة |
| `هتب_سف_عنصر_يتيميس` | `http_sfv.item.itemise` | دالة |
| `هتب_سف_عنصر_ينير_قائمة` | `http_sfv.item.InnerList` | دالة |
| `هتب_سف_عنصر_ينير_قائمة_أدرج` | `http_sfv.item.InnerList.insert` | دالة |
| `هتب_سف_عنصر_ينير_قائمة_ألحق` | `http_sfv.item.InnerList.append` | دالة |
| `هتب_سف_عنصر_ينير_قائمة_إلى_جسون` | `http_sfv.item.InnerList.to_json` | دالة |
| `هتب_سف_عنصر_ينير_قائمة_بارس` | `http_sfv.item.InnerList.parse` | دالة |
| `هتب_سف_عنصر_ينير_قائمة_فروم_جسون` | `http_sfv.item.InnerList.from_json` | دالة |
| `هتب_سف_قائمة_بارس_عنصر_ور_ينير_قائمة` | `http_sfv.list.parse_item_or_inner_list` | دالة |
| `هتب_سف_قائمة_قائمة` | `http_sfv.list.List` | دالة |
| `هتب_سف_قائمة_قائمة_أدرج` | `http_sfv.list.List.insert` | دالة |
| `هتب_سف_قائمة_قائمة_ألحق` | `http_sfv.list.List.append` | دالة |
| `هتب_سف_قائمة_قائمة_إلى_جسون` | `http_sfv.list.List.to_json` | دالة |
| `هتب_سف_قائمة_قائمة_بارس_كونتينت` | `http_sfv.list.List.parse_content` | دالة |
| `هتب_سف_قائمة_قائمة_فروم_جسون` | `http_sfv.list.List.from_json` | دالة |
| `هتب_سف_نص_بارس_نص` | `http_sfv.string.parse_string` | دالة |
| `هتب_سف_نص_سير_نص` | `http_sfv.string.ser_string` | دالة |
| `هتب_سف_وتيل_بارس_مفتاح` | `http_sfv.util.parse_key` | دالة |
| `هتب_سف_وتيل_تجاهل_هتب_وس` | `http_sfv.util.discard_http_ows` | دالة |
| `هتب_سف_وتيل_تجاهل_وس` | `http_sfv.util.discard_ows` | دالة |
| `هتب_سف_وتيل_جسون_قيمة_إلى_جسون` | `http_sfv.util_json.value_to_json` | دالة |
| `هتب_سف_وتيل_جسون_قيمة_فروم_جسون` | `http_sfv.util_json.value_from_json` | دالة |
| `هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة` | `http_sfv.util.StructuredFieldValue` | دالة |
| `هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة_بارس` | `http_sfv.util.StructuredFieldValue.parse` | دالة |
| `هتب_سف_وتيل_ستروكتوريد_فيلد_قيمة_بارس_كونتينت` | `http_sfv.util.StructuredFieldValue.parse_content` | دالة |
| `هتب_سف_وتيل_سير_مفتاح` | `http_sfv.util.ser_key` | دالة |
| `هتب_سف_ينتيجير_بارس_رقم` | `http_sfv.integer.parse_number` | دالة |
| `هتب_سف_ينتيجير_بارس_ينتيجير` | `http_sfv.integer.parse_integer` | دالة |
| `هتب_سف_ينتيجير_سير_ينتيجير` | `http_sfv.integer.ser_integer` | دالة |
| `هتب_سف_بولين_ONE` | `http_sfv.boolean.ONE` | ثابت |
| `هتب_سف_بولين_ZERO` | `http_sfv.boolean.ZERO` | ثابت |
| `هتب_سف_بولين_كويستيون` | `http_sfv.boolean.QUESTION` | ثابت |
| `هتب_سف_بيتيسيق_BYTE_ديليميت` | `http_sfv.byteseq.BYTE_DELIMIT` | ثابت |
| `هتب_سف_ديسبلي_نص_بيرسينت` | `http_sfv.display_string.PERCENT` | ثابت |
| `هتب_سف_ديسبلي_نص_دكوت` | `http_sfv.display_string.DQUOTE` | ثابت |
| `هتب_سف_ديسيمال_FRAC_ديجيتس` | `http_sfv.decimal.FRAC_DIGITS` | ثابت |
| `هتب_سف_ديسيمال_INT_ديجيتس` | `http_sfv.decimal.INT_DIGITS` | ثابت |
| `هتب_سف_ديكتيوناري_COMMA` | `http_sfv.dictionary.COMMA` | ثابت |
| `هتب_سف_ديكتيوناري_يكوالس` | `http_sfv.dictionary.EQUALS` | ثابت |
| `هتب_سف_عنصر_BYTE_ديليميت` | `http_sfv.item.BYTE_DELIMIT` | ثابت |
| `هتب_سف_عنصر_PAREN_CLOSE` | `http_sfv.item.PAREN_CLOSE` | ثابت |
| `هتب_سف_عنصر_PAREN_OPEN` | `http_sfv.item.PAREN_OPEN` | ثابت |
| `هتب_سف_عنصر_دكوت` | `http_sfv.item.DQUOTE` | ثابت |
| `هتب_سف_عنصر_سيميكولون` | `http_sfv.item.SEMICOLON` | ثابت |
| `هتب_سف_عنصر_يكوالس` | `http_sfv.item.EQUALS` | ثابت |
| `هتب_سف_قائمة_COMMA` | `http_sfv.list.COMMA` | ثابت |
| `هتب_سف_قائمة_PAREN_OPEN` | `http_sfv.list.PAREN_OPEN` | ثابت |
| `هتب_سف_نص_باكسلاش` | `http_sfv.string.BACKSLASH` | ثابت |
| `هتب_سف_نص_دكوت` | `http_sfv.string.DQUOTE` | ثابت |
| `هتب_سف_وتيل_SPACE` | `http_sfv.util.SPACE` | ثابت |
| `هتب_سف_وتيل_كومبات` | `http_sfv.util.COMPAT` | ثابت |
| `هتب_سف_ينتيجير_MAX_INT` | `http_sfv.integer.MAX_INT` | ثابت |
| `هتب_سف_ينتيجير_MINUS` | `http_sfv.integer.MINUS` | ثابت |
| `هتب_سف_ينتيجير_MIN_INT` | `http_sfv.integer.MIN_INT` | ثابت |
| `هتب_سف_ينتيجير_بيريود` | `http_sfv.integer.PERIOD` | ثابت |
| `هتب_سف_ينتيجير_ديسيمال` | `http_sfv.integer.DECIMAL` | ثابت |
| `هتب_سف_ينتيجير_ينتيجير` | `http_sfv.integer.INTEGER` | ثابت |
