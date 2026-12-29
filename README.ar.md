<div align="center" dir="rtl">

# XXD Panel All｜فهرس الأساليب

**مدخل واحد إلى 514 أسلوباً للصور: أرِه الصورة وقل له الغرض، فيختار الأساليب ويقارنها ويعالج الدفعات عنك.**

<a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <strong>العربية</strong>

</div>

<div dir="rtl">

<table>
  <tr>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · خط أسود رفيع مرتجف · تلوين بفرشاة شبه جافة · رسم مجلة قديمة"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · خط ذكي وأخرق"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · أرواح النيون"></a></td>
  </tr>
</table>

## ما هذا

لوحات XXD Panel مهارات ذكاء اصطناعي تعيد رسم الصور ملصقاتٍ ورسوماً وخلفيات، لكل رقم أسلوب مستقل، وعددها حتى الآن 514. و`xxd-panel-all` هو مدخلها الرئيسي، ويعمل مع Claude Code وCodex وغيرهما من الوكلاء الداعمين للمهارات:

- **يختار لك:** أعطه صورة أو موضوعاً فيقترح أسلوباً أو ثلاثة من الأساليب المثبّتة لديك، مع سبب ملاءمة كل منها.
- **يقارن:** يصنع الصورة نفسها بعدة أساليب لتراها جنباً إلى جنب.
- **يعالج الدفعات:** أعطه مجلداً: أسلوب واحد للجميع، أو الأسلوب الأنسب لكل صورة.
- **لا يرسم بنفسه:** مهارات الأساليب المرقّمة هي التي تصنع الصور. الفهرس يختار ويسلّم فقط، ولا يمزج الأساليب.

## ابدأ في ثلاث خطوات

**1. ثبّت الفهرس وبعض الأساليب التي تعجبك.** يمكنه وصف الأساليب غير المثبّتة واقتراحها، لكن الصور لا تُصنع إلا بالأساليب المثبّتة:

```bash
npx skills add https://github.com/nevertoday/xxd-panel-all --skill xxd-panel-all
npx skills add https://github.com/nevertoday/xxd-panel-001 --skill xxd-panel-001
```

عدة أساليب دفعة واحدة:

```bash
for n in 001 062 350; do npx skills add https://github.com/nevertoday/xxd-panel-$n --skill xxd-panel-$n; done
```

ثم أعد تشغيل جلسة الوكيل.

**2. تأكد أن وكيلك يستطيع توليد الصور.** لا تحتوي هذه المهارة على نموذج صور خاص بها، بل تستخدم قدرة وكيلك على توليد الصور، ويُفضَّل GPT Image 2.

- يعمل Codex مباشرة عندما يكون توليد الصور المدمج مفعّلاً.
- أما Claude Code والوكلاء الذين لا يملكون توليد صور مدمجاً فيحتاجون إلى واجهة صور متوافقة مع OpenAI، ويستغرق الإعداد نحو خمس دقائق: راجع [إعداد توليد الصور](#إعداد-توليد-الصور).

لست متأكداً؟ جرّب مباشرة. إذا تعذّر التوليد فستتوقف المهارة وتخبرك قبل أن تبدأ أي عمل.

**3. أرسل صورة وقل جملة واحدة:**

> استخدم xxd-panel-all لاقتراح ثلاثة أساليب تناسب هذه الصورة مع السبب.

بعد أن تختار، تُسلَّم الصورة إلى مهارة ذلك الأسلوب، فتسألك عن التخطيط والنسبة والنص. تُحفظ النتائج في `~/Desktop/xxd/xxd-panel-NNN/`.

## قلها ببساطة

لا حاجة إلى حفظ المعاملات. قل ما تريد:

| تريد | قل |
|---|---|
| اقتراح | أي أسلوب يناسب هذه الصورة؟ اقترح ثلاثة مع السبب |
| البحث بالإحساس | هل توجد أساليب بخطوط سوداء وفراغ كثير؟ |
| البحث بالغرض | أي الأساليب تناسب خلفية هاتف؟ |
| رقم محدد | استخدم 062 لهذه الصورة |
| مقارنة | اصنع واحدة بكل من 001 و062 و350 لأقارن |
| مجلد بأسلوب واحد | حوّل هذا المجلد كله إلى مقارنات علوية سفلية بالأسلوب 014 |
| مجلد بمطابقة تلقائية | اختر الأسلوب الأنسب لكل صورة في هذا المجلد |
| مثل المرة السابقة | استخدم إعداداتي السابقة |

## كل الأساليب

المجموع 514. كل صورة نموذج مقارنة جانبية واحد من ذلك الأسلوب (الصورة يساراً والتصميم يميناً). انقر عليها لفتح مستودع الأسلوب ورؤية مزيد من النماذج وطريقة الاستخدام.

<!-- xxd-soldier-roster:start -->

<details open>
<summary><strong>001–050</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · خط أسود رفيع مرتجف · تلوين بفرشاة شبه جافة · رسم مجلة قديمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-001"><strong>001</strong> · خط أسود رفيع مرتجف · تلوين بفرشاة شبه جافة · رسم مجلة قديمة</a><br><sub>يحوّل الصورة إلى رسم توضيحي يدوي بطابع قديم، خفيف وذي ملمس ورقي، فيه بساطة غير مصقولة وطرافة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-002"><img src="./assets/roster/002.jpg" alt="XXD Panel 002 · حروف ملونة مائلة · فرك جاف بالباستيل · صفحة كتاب مصوّر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-002"><strong>002</strong> · حروف ملونة مائلة · فرك جاف بالباستيل · صفحة كتاب مصوّر</a><br><sub>يحوّل الصورة إلى رسم تحريري عتيق بلمسة من هندسة باوهاوس وخطوط خارجية مرتعشة وإزاحة كما في الطباعة القديمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-003"><img src="./assets/roster/003.jpg" alt="XXD Panel 003 · سلك أسود شائك · رسم بخطوط متصلة · مطوية عرض مسرحي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-003"><strong>003</strong> · سلك أسود شائك · رسم بخطوط متصلة · مطوية عرض مسرحي</a><br><sub>يختزل ما في الصورة من اتجاه وترابط وضغط وانفراج إلى خطوط سوداء متصلة، هادئة ومشدودة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-004"><img src="./assets/roster/004.jpg" alt="XXD Panel 004 · نصف صورة ملونة · رسم خطي أحادي اللون · دليل معرض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-004"><strong>004</strong> · نصف صورة ملونة · رسم خطي أحادي اللون · دليل معرض</a><br><sub>يختزل مشهداً حقيقياً من مدينة أو مكان إلى ملصق رسم خطي جدير بالاقتناء، بخطوط دقيقة موحّدة السمك ومنظور هندسي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-005"><img src="./assets/roster/005.jpg" alt="XXD Panel 005 · نافذة في عتمة · طباعة متراكبة بالشاشة الحريرية · كتاب حكايات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-005"><strong>005</strong> · نافذة في عتمة · طباعة متراكبة بالشاشة الحريرية · كتاب حكايات</a><br><sub>يختزل الصورة في مطبوعة فنية بروح الحكايات، تحيط بمشهدها مساحات داكنة كبيرة، وتومض ألوان زاهية في المواضع المهمة فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-006"><img src="./assets/roster/006.jpg" alt="XXD Panel 006 · خطوط رفيعة على ورق خشن · تلوين مسطح بالأكريليك · حافظة كتاب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-006"><strong>006</strong> · خطوط رفيعة على ورق خشن · تلوين مسطح بالأكريليك · حافظة كتاب</a><br><sub>يختزل الصورة في موضوع صغير واحد وسط مساحة واسعة من بياض الورق، كغلاف كتاب فني.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-007"><img src="./assets/roster/007.jpg" alt="XXD Panel 007 · كتابة سوداء رفيعة على ورق أبيض · تفكيك أجزاء · مفكرة ميدانية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-007"><strong>007</strong> · كتابة سوداء رفيعة على ورق أبيض · تفكيك أجزاء · مفكرة ميدانية</a><br><sub>يفكّك الصورة إلى صفحة ملاحظات لرصد الحياة اليومية تترابط فيها رسوم صغيرة ومقاطع عرضية وعبارات قصيرة بخط اليد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-008"><img src="./assets/roster/008.jpg" alt="XXD Panel 008 · جسور باستيل مقوسة · إسقاط متساوي القياس · مرحلة ألغاز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-008"><strong>008</strong> · جسور باستيل مقوسة · إسقاط متساوي القياس · مرحلة ألغاز</a><br><sub>يحوّل أشخاص الصورة وقصتها إلى فضاء مستحيل مشرق وهادئ بألوان الباستيل، يشبه Monument Valley.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-009"><img src="./assets/roster/009.jpg" alt="XXD Panel 009 · صورة ظلية على ورق عاجي · تلاشي نقاط الهافتون · طبعة مرقمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-009"><strong>009</strong> · صورة ظلية على ورق عاجي · تلاشي نقاط الهافتون · طبعة مرقمة</a><br><sub>يضغط الصورة في نقطة ارتكاز صغيرة جداً على مساحة واسعة من الورق، بنقاط هافتون تتدرّج من الكثيفة إلى المتناثرة لتوحي بالمسافة والعمق الجوي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-010"><img src="./assets/roster/010.jpg" alt="XXD Panel 010 · صورة ظلية مفرّغة بالأبيض · فرك شمعي جاف · فاتحة فصل لكتاب أطفال" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-010"><strong>010</strong> · صورة ظلية مفرّغة بالأبيض · فرك شمعي جاف · فاتحة فصل لكتاب أطفال</a><br><sub>يختصر اللقطة الفوتوغرافية في صورة ظلية بأسلوب كتب الأطفال، مرسومة بقلم شمعي أسود سميك على ورق شبه أبيض، بالأسود والأبيض فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-011"><img src="./assets/roster/011.jpg" alt="XXD Panel 011 · خطوط سوداء منسابة · تلوين جزئي بلمسات لونية · مقدمة فيلم فني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-011"><strong>011</strong> · خطوط سوداء منسابة · تلوين جزئي بلمسات لونية · مقدمة فيلم فني</a><br><sub>يختزل الصورة في خط أسود رفيع متصل يمكن تأمله على مهل، ولا يُبقي سوى لمسة لونية واحدة لها معنى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-012"><img src="./assets/roster/012.jpg" alt="XXD Panel 012 · تظليل خطي كثيف بلون واحد · تكوين شبكي هندسي · مخطط مساحي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-012"><strong>012</strong> · تظليل خطي كثيف بلون واحد · تكوين شبكي هندسي · مخطط مساحي</a><br><sub>يتشكّل موضوع الصورة وسط تظليل خطي كثيف بلون واحد، وتنتشر من أطرافه نحو الخارج خطوط رفيعة بنظام هندسي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-013"><img src="./assets/roster/013.jpg" alt="XXD Panel 013 · ألوان مائية بحواف مسننة · تخطيط بشبكة ضمنية · تذكرة سفر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-013"><strong>013</strong> · ألوان مائية بحواف مسننة · تخطيط بشبكة ضمنية · تذكرة سفر</a><br><sub>يضع الصورة في تذكرة تجمع بين الألوان المائية يساراً وكعب التذكرة يميناً، كتذكار سفر محفوظ بعناية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-014"><img src="./assets/roster/014.jpg" alt="XXD Panel 014 · حروف ضخمة مطوية · طي ورق ثلاثي الأبعاد · مجسم معرض مصغر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-014"><strong>014</strong> · حروف ضخمة مطوية · طي ورق ثلاثي الأبعاد · مجسم معرض مصغر</a><br><sub>يعيد بناء الصورة على هيئة منحوتة معاصرة من الورق المطوي تظهر فيها الثنيات والحواف المقطوعة وألياف الورق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-015"><img src="./assets/roster/015.jpg" alt="XXD Panel 015 · كتل هندسية مسطحة · تنسيق تحريري · كتالوج معرض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-015"><strong>015</strong> · كتل هندسية مسطحة · تنسيق تحريري · كتالوج معرض</a><br><sub>يفكّك الصورة وينتقي عناصرها، ويعيد تركيبها في كتل هندسية قليلة مع ملاحظات تحريرية صغيرة متقنة، كصفحة من كتاب فني.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-016"><img src="./assets/roster/016.jpg" alt="XXD Panel 016 · دوامة نقاط · طباعة بالشاشة الحريرية بلون واحد · خريطة طقس" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-016"><strong>016</strong> · دوامة نقاط · طباعة بالشاشة الحريرية بلون واحد · خريطة طقس</a><br><sub>يختزل ما يحدث فعلاً في الصورة إلى عنصر رئيسي صغير جداً وحركة واحدة تدور حوله.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-017"><img src="./assets/roster/017.jpg" alt="XXD Panel 017 · خط يدوي أسود سميك · تلوين مسطح بألوان صافية · كتيب تجوال" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-017"><strong>017</strong> · خط يدوي أسود سميك · تلوين مسطح بألوان صافية · كتيب تجوال</a><br><sub>يحوّل الصورة إلى رسم توضيحي تحريري كوري ببساطة طفولية، بخطوط خارجية سوداء خشنة وتلوين مسطح بألوان صافية ومشرقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-018"><img src="./assets/roster/018.jpg" alt="XXD Panel 018 · طبقات لونية مطفأة · قص ورقي متعدد الطبقات · مسرح واجهة عرض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-018"><strong>018</strong> · طبقات لونية مطفأة · قص ورقي متعدد الطبقات · مسرح واجهة عرض</a><br><sub>يعيد تشكيل الصورة بقص ورقي يدوي متعدد الطبقات: عنصر رئيسي مقصوص واحد، وبضع طبقات أمامية ووسطى وخلفية، ونصوص صغيرة دقيقة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-019"><img src="./assets/roster/019.jpg" alt="XXD Panel 019 · عنوان كبير عريض · تلوين مسطح محدود الألوان · ملصق دعائي قديم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-019"><strong>019</strong> · عنوان كبير عريض · تلوين مسطح محدود الألوان · ملصق دعائي قديم</a><br><sub>يعيد بناء موضوع الصورة وعلاقات عناصرها في رسم توضيحي غرافيكي بطابع حداثي قديم، بحيث يبقى الموضوع قابلاً للتعرف عليه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-020"><img src="./assets/roster/020.jpg" alt="XXD Panel 020 · جزيرة طلاء مائلة · تلوين سميك بسكين الألوان · ورق خشن بارز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-020"><strong>020</strong> · جزيرة طلاء مائلة · تلوين سميك بسكين الألوان · ورق خشن بارز</a><br><sub>يحوّل موضوع الصورة وحكايتها إلى مشهد مصغّر مجسّم ينمو داخل كتلة طلاء سميك ويبدو ملموساً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-021"><img src="./assets/roster/021.jpg" alt="XXD Panel 021 · حبر وكتلة سوداء · تكوين يخترق الإطار · بطاقة لقطة سينمائية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-021"><strong>021</strong> · حبر وكتلة سوداء · تكوين يخترق الإطار · بطاقة لقطة سينمائية</a><br><sub>يطلّ موضوع الصورة من مستطيل أسود خالص، في رسم بخطوط سوداء مرتعشة وأشكال سالبة بيضاء، بالأبيض والأسود والرمادي فقط.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-022"><img src="./assets/roster/022.jpg" alt="XXD Panel 022 · مربع أسود خالص · تكوين يخترق الإطار · رسم أصلي لعمود صحفي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-022"><strong>022</strong> · مربع أسود خالص · تكوين يخترق الإطار · رسم أصلي لعمود صحفي</a><br><sub>يدع موضوع الصورة يخترق إطار مستطيل أسود خالص برسم خطي انسيابي، ولا يلوّن إلا أهم جزء منه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-023"><img src="./assets/roster/023.jpg" alt="XXD Panel 023 · نافذة مزخرفة وظلال أغصان · تركيز ناعم منتشر · جدار حديقة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-023"><strong>023</strong> · نافذة مزخرفة وظلال أغصان · تركيز ناعم منتشر · جدار حديقة</a><br><sub>يضع صورتك في نافذة صينية تُختار بحسب الموضوع، كأن ضوء الشمس يسقط عبر مشبّكها على جدار فاتح.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-024"><img src="./assets/roster/024.jpg" alt="XXD Panel 024 · شريط ضيق فاتح · تكوين يخترق الإطار · كتالوج علامة تجارية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-024"><strong>024</strong> · شريط ضيق فاتح · تكوين يخترق الإطار · كتالوج علامة تجارية</a><br><sub>تخترق العناصر الواقعية في الصورة نافذة هندسية ضيقة وطويلة بلون فاتح، فيتكوّن ملصق تجاري راقٍ وبالغ البساطة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-025"><img src="./assets/roster/025.jpg" alt="XXD Panel 025 · صورة ظلية باستيل · تفريغ الشكل والأرضية · تذكرة معرض فني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-025"><strong>025</strong> · صورة ظلية باستيل · تفريغ الشكل والأرضية · تذكرة معرض فني</a><br><sub>يحوّل الصورة إلى مطبوعة بالشاشة الحريرية ذات ألوان باستيل مطفأة، ترى فيها الموضوع أولاً ثم تكتشف في النظرة الثانية مشهداً آخر مخفياً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-026"><img src="./assets/roster/026.jpg" alt="XXD Panel 026 · كتل رملية بارزة · نقش بارز خفيف · ملصق معرض فني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-026"><strong>026</strong> · كتل رملية بارزة · نقش بارز خفيف · ملصق معرض فني</a><br><sub>يحوّل تفاصيل الصورة إلى نظام هندسي هادئ ولطيف، يظلّ التعرّف عليها سهلاً من النظرة الأولى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-027"><img src="./assets/roster/027.jpg" alt="XXD Panel 027 · أبيض بنقش خافت · نحت نافر ضحل ورقي · مظروف تذكاري مذهّب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-027"><strong>027</strong> · أبيض بنقش خافت · نحت نافر ضحل ورقي · مظروف تذكاري مذهّب</a><br><sub>يحوّل الصورة بالكبس إلى نحت نافر ضحل بطابع المتاحف الشرقية على ورق عاجي سميك، مع لمسة ذهب مطفأ في المواضع المهمة فقط.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-028"><img src="./assets/roster/028.jpg" alt="XXD Panel 028 · قاعدة مربعة سميكة · إسقاط متساوي القياس · مجسم مكتبي مصغر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-028"><strong>028</strong> · قاعدة مربعة سميكة · إسقاط متساوي القياس · مجسم مكتبي مصغر</a><br><sub>يضع صورتك على الورق في هيئة نموذج مصغر مرسوم بألوانها نفسها وبإسقاط متساوي القياس، كمجسم معماري صغير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-029"><img src="./assets/roster/029.jpg" alt="XXD Panel 029 · ورق خشن وتحديد عاجي · باستيل شمعي · ورقة تجربة ألوان بمرسم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-029"><strong>029</strong> · ورق خشن وتحديد عاجي · باستيل شمعي · ورقة تجربة ألوان بمرسم</a><br><sub>يحوّل الصورة إلى رسم يدوي غير متكلّف بالباستيل الشمعي فوق كتلة لونية أفقية منخفضة التشبع، مع عبارة قصيرة بخط يد عفوي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-030"><img src="./assets/roster/030.jpg" alt="XXD Panel 030 · زهور وأغصان جافة · تكوين يخترق الإطار · ورقة عينات نباتية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-030"><strong>030</strong> · زهور وأغصان جافة · تكوين يخترق الإطار · ورقة عينات نباتية</a><br><sub>يعيد تركيب موضوع الصورة من أوراق شجر وبتلات وأغصان وثمار وبذور وسيقان عشب ولحاء، كلها حقيقية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-031"><img src="./assets/roster/031.jpg" alt="XXD Panel 031 · قرص حبر متقطع · طباعة شاشة حريرية بفرشاة جافة · طبعة ورق قطني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-031"><strong>031</strong> · قرص حبر متقطع · طباعة شاشة حريرية بفرشاة جافة · طبعة ورق قطني</a><br><sub>يفهم المغزى وراء الصورة أولاً، ثم يختزله في عنصر محوري واحد منضبط هندسياً، بملمس خشن كطبعات الحفر على الخشب.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-032"><img src="./assets/roster/032.jpg" alt="XXD Panel 032 · حروف بصور ظلية · دمج الحرف والصورة · بطانة علبة مجوهرات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-032"><strong>032</strong> · حروف بصور ظلية · دمج الحرف والصورة · بطانة علبة مجوهرات</a><br><sub>يدمج السمة الأبرز في موضوع صورتك داخل بنية حروف علامة كتابية مخصصة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-033"><img src="./assets/roster/033.jpg" alt="XXD Panel 033 · عنوان ضخم يتراكب مع الموضوع · كولاج الورق الممزق · عدد خاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-033"><strong>033</strong> · عنوان ضخم يتراكب مع الموضوع · كولاج الورق الممزق · عدد خاص</a><br><sub>يحوّل صورة واحدة إلى كولاج عصري لغلاف مجلة بألوان زاهية وغنية وطبقات واضحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-034"><img src="./assets/roster/034.jpg" alt="XXD Panel 034 · ختم بحبر متقطع · طباعة متراكبة بألوان طباعة خاصة · بطاقة رصد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-034"><strong>034</strong> · ختم بحبر متقطع · طباعة متراكبة بألوان طباعة خاصة · بطاقة رصد</a><br><sub>يختزل الصورة في ختم مطاطي صغير متعدد الألوان، وبجانبه ملاحظة ميدانية هادئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-035"><img src="./assets/roster/035.jpg" alt="XXD Panel 035 · مكعبات بلاستيكية زاهية · تركيب الفوكسلات · علبة مجسم فني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-035"><strong>035</strong> · مكعبات بلاستيكية زاهية · تركيب الفوكسلات · علبة مجسم فني</a><br><sub>يحوّل موضوع الصورة إلى مجسم واحد من مكعبات الفوكسل، زاهي الألوان وقابل للاقتناء، يمكن التعرّف عليه من النظرة الأولى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-036"><img src="./assets/roster/036.jpg" alt="XXD Panel 036 · ألوان مائية خفيفة · رسم بخط متصل · بطاقة محل زهور" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-036"><strong>036</strong> · ألوان مائية خفيفة · رسم بخط متصل · بطاقة محل زهور</a><br><sub>يرسم العلاقة في الصورة ببضعة خطوط متصلة رفيعة، ويدع الألوان الشفافة تنساب ببطء على الورق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-037"><img src="./assets/roster/037.jpg" alt="XXD Panel 037 · حافة بيضاء وخطوط ذهبية · تعبئة بالمينا · دبوس حقيبة قماشية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-037"><strong>037</strong> · حافة بيضاء وخطوط ذهبية · تعبئة بالمينا · دبوس حقيبة قماشية</a><br><sub>يحوّل صورة من رحلتك إلى شارة مينا قابلة للاقتناء بزخارف ذهبية انسيابية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-038"><img src="./assets/roster/038.jpg" alt="XXD Panel 038 · رقع المربعات المنسّلة · تطريز الرقع اليدوي · منديل قطن وكتان" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-038"><strong>038</strong> · رقع المربعات المنسّلة · تطريز الرقع اليدوي · منديل قطن وكتان</a><br><sub>يخيط الصورة وشعورها الخفي لصنع لوحة رقع يدوية دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-039"><img src="./assets/roster/039.jpg" alt="XXD Panel 039 · خيط طويل ممتدّ · غرز طويلة وقصيرة · طارة تطريز بالحرير" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-039"><strong>039</strong> · خيط طويل ممتدّ · غرز طويلة وقصيرة · طارة تطريز بالحرير</a><br><sub>يختار من صورتك العنصر الوحيد الأجدر بالاحتفاظ به، ويطرّزه وسط لمعان حريري متموّج.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-040"><img src="./assets/roster/040.jpg" alt="XXD Panel 040 · شخصيات عصوية · دمج صورة برسم يدوي · كاريكاتير بكادر واحد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-040"><strong>040</strong> · شخصيات عصوية · دمج صورة برسم يدوي · كاريكاتير بكادر واحد</a><br><sub>يُبقي العنصر الواقعي الأجدر بالتذكّر في الصورة، ويدع بضع شخصيات عصوية بخطوط سوداء تمثّل حوله مشهداً صغيراً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-041"><img src="./assets/roster/041.jpg" alt="XXD Panel 041 · كتل كريمية · إعادة بناء متساوية القياس · دفتر مخترع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-041"><strong>041</strong> · كتل كريمية · إعادة بناء متساوية القياس · دفتر مخترع</a><br><sub>يجمع موضوع صورتك واستعارة مستمدة من مضمونها في لوحة دراسة صافية متساوية القياس.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-042"><img src="./assets/roster/042.jpg" alt="XXD Panel 042 · طبقات معلقة · تفكيك متساوي القياس · لوحة ملونة من كتاب مجلد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-042"><strong>042</strong> · طبقات معلقة · تفكيك متساوي القياس · لوحة ملونة من كتاب مجلد</a><br><sub>يفكّك موضوع الصورة إلى طبقات وفق بنيته الحقيقية، ويرسمه لوحةً دراسيةً بالألوان المائية يمكن إعادة تركيب الأصل فيها.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-043"><img src="./assets/roster/043.jpg" alt="XXD Panel 043 · رغوة صابون بيضاء · تصوير مسطح مباشر · حوض تحميض بغرفة مظلمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-043"><strong>043</strong> · رغوة صابون بيضاء · تصوير مسطح مباشر · حوض تحميض بغرفة مظلمة</a><br><sub>يعيد رسم موضوع الصورة برغوة صابون بيضاء حقيقية على سطح داكن رطب ومستوٍ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-044"><img src="./assets/roster/044.jpg" alt="XXD Panel 044 · صورة ظلية بورق ذهب مجعّد · دمغ مسطح · بطاقة مشروبات سوداء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-044"><strong>044</strong> · صورة ظلية بورق ذهب مجعّد · دمغ مسطح · بطاقة مشروبات سوداء</a><br><sub>يدمغ الشكل الأساسي لموضوع صورتك ليشكّل طبقة رقيقة من الذهب الخالص على أرضية داكنة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-045"><img src="./assets/roster/045.jpg" alt="XXD Panel 045 · كتل باستيل مستديرة الزوايا · إسقاط متساوي القياس · مجسم مصغر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-045"><strong>045</strong> · كتل باستيل مستديرة الزوايا · إسقاط متساوي القياس · مجسم مصغر</a><br><sub>يعيد بناء موضوع صورتك على هيئة منحوتة من مكعبات مستديرة الزوايا تغري باللمس، ذات ألوان ناعمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-046"><img src="./assets/roster/046.jpg" alt="XXD Panel 046 · جزيرة مشمسة · تلوين سميك بسكين الألوان · كعكة مزينة بالكريمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-046"><strong>046</strong> · جزيرة مشمسة · تلوين سميك بسكين الألوان · كعكة مزينة بالكريمة</a><br><sub>يعيد بناء صورتك في هيئة منظر مصغّر مشرق وحيوي بتلوين سميك تكاد تلمس كثافة طلائه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-047"><img src="./assets/roster/047.jpg" alt="XXD Panel 047 · جزيرة طلاء بارزة · إسقاط متساوي القياس · مجسم معالم مصغر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-047"><strong>047</strong> · جزيرة طلاء بارزة · إسقاط متساوي القياس · مجسم معالم مصغر</a><br><sub>يحوّل موضوع صورتك إلى مجسم مصغر دقيق بإسقاط متساوي القياس، يقف داخل مساحة لونية حية من الطلاء السميك.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-048"><img src="./assets/roster/048.jpg" alt="XXD Panel 048 · دفتر البنية الشفافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-048"><strong>048</strong> · دفتر البنية الشفافة</a><br><sub>يجعل موضوع صورتك شبه شفاف ويرسم منطق بنيته في مخطط صافٍ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-049"><img src="./assets/roster/049.jpg" alt="XXD Panel 049 · أثر الحفر الخشبي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-049"><strong>049</strong> · أثر الحفر الخشبي</a><br><sub>يحفر أكثر ما يؤثر في صورتك في طبعة خشبية منعشة ناعمة محدودة الألوان.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-050"><img src="./assets/roster/050.jpg" alt="XXD Panel 050 · بطاقة بريدية للسفر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-050"><strong>050</strong> · بطاقة بريدية للسفر</a><br><sub>يحوّل كل صورة إلى ملصق سفر بسيط خاص بها بلون أزرق هوائي.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>051–100</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-051"><img src="./assets/roster/051.jpg" alt="XXD Panel 051 · جزيرة مصغّرة يدوية الصنع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-051"><strong>051</strong> · جزيرة مصغّرة يدوية الصنع</a><br><sub>يحوّل موضوع صورتك إلى مجسّم ورقي مصغّر مصنوع يدوياً، خفيف ويغري باللمس.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-052"><img src="./assets/roster/052.jpg" alt="XXD Panel 052 · جزيرة مصغّرة من فن الورق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-052"><strong>052</strong> · جزيرة مصغّرة من فن الورق</a><br><sub>يحوّل العالم في صورتك إلى عالم ورقي مصغّر مصنوع يدوياً يطفو بهدوء على خط منظر واحد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-053"><img src="./assets/roster/053.jpg" alt="XXD Panel 053 · سجل القلم والألوان الخفيفة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-053"><strong>053</strong> · سجل القلم والألوان الخفيفة</a><br><sub>يدوّن صورتك بخطوط قلم مُلاحِظة وبضع لمسات لونية خفيفة، ويتوقف في الموضع المناسب تماماً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-054"><img src="./assets/roster/054.jpg" alt="XXD Panel 054 · ألبوم ملصقات الذكريات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-054"><strong>054</strong> · ألبوم ملصقات الذكريات</a><br><sub>يقسم ذكرى واحدة إلى صورة رئيسية وستة ملصقات غير متساوية الحجم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-055"><img src="./assets/roster/055.jpg" alt="XXD Panel 055 · حقل الذاكرة المرسوم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-055"><strong>055</strong> · حقل الذاكرة المرسوم</a><br><sub>يرسم شعاع ضوء وحركة وعلاقة مكانية من صورتك في لوحة واحدة رقيقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-056"><img src="./assets/roster/056.jpg" alt="XXD Panel 056 · لوحة الذاكرة بالفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-056"><strong>056</strong> · لوحة الذاكرة بالفراغ</a><br><sub>يُبقي صورة جوهرية واحدة من صورتك ويعيد رسمها في فراغ شاسع بضربات عفوية وقفزات لونية بين الدافئ والبارد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-057"><img src="./assets/roster/057.jpg" alt="XXD Panel 057 · حقل الذاكرة الهندسي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-057"><strong>057</strong> · حقل الذاكرة الهندسي</a><br><sub>يعيد بناء صورتك كولاجاً حديثاً هادئاً دافئاً من كتل هندسية وفسيفساء منتظمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-058"><img src="./assets/roster/058.jpg" alt="XXD Panel 058 · مشهد مفاهيمي شاعري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-058"><strong>058</strong> · مشهد مفاهيمي شاعري</a><br><sub>يقرأ ما تلمّح إليه صورتك ويبنيه بهندسة صارمة في منظر مفاهيمي شاعري.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-059"><img src="./assets/roster/059.jpg" alt="XXD Panel 059 · كتاب الخرافات المرسوم يدويًا" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-059"><strong>059</strong> · كتاب الخرافات المرسوم يدويًا</a><br><sub>يرسم الحكاية التي لا تقولها صورتك صفحةً من كتاب خرافات دافئ طفولي وذكي بهدوء.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-060"><img src="./assets/roster/060.jpg" alt="XXD Panel 060 · قصيدة زِن بسيطة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-060"><strong>060</strong> · قصيدة زِن بسيطة</a><br><sub>يختزل صورتك في شكل إلى ثلاثة أشكال سوداء وفراغ شاسع، تأملاً بصرياً هادئاً يبقى صداه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-061"><img src="./assets/roster/061.jpg" alt="XXD Panel 061 · دفتر الذاكرة البصرية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-061"><strong>061</strong> · دفتر الذاكرة البصرية</a><br><sub>يعيد تنظيم صورتك في بضع شذرات ذاكرة متناثرة يتردد بعضها في بعض على الصفحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · خط ذكي وأخرق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-062"><strong>062</strong> · خط ذكي وأخرق</a><br><sub>يرسم اللحظة الأجدر بالتذكّر في صورتك بخطوط سوداء عفوية ولون واحد مأخوذ من الصورة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-063"><img src="./assets/roster/063.jpg" alt="XXD Panel 063 · دفتر الاستعارة البكسلية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-063"><strong>063</strong> · دفتر الاستعارة البكسلية</a><br><sub>يعيد بناء صورتك استعارةً هادئة من محيط بكسلي كبير وبضع كتل لونية ناعمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-064"><img src="./assets/roster/064.jpg" alt="XXD Panel 064 · صفحة كولاج مستقلة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-064"><strong>064</strong> · صفحة كولاج مستقلة</a><br><sub>يحوّل الصورة إلى صفحة كولاج هادئة ناقصة من ورق قديم، كأنها من أرشيف شخصي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-065"><img src="./assets/roster/065.jpg" alt="XXD Panel 065 · دفتر تحريري بخطين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-065"><strong>065</strong> · دفتر تحريري بخطين</a><br><sub>يرسم صورتك بهيكل من الخط الأسود ولونين من الصورة ينزاحان كطباعة قديمة بلونين.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-066"><img src="./assets/roster/066.jpg" alt="XXD Panel 066 · خط السرد البريء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-066"><strong>066</strong> · خط السرد البريء</a><br><sub>يعيد سرد الحركة والعلاقة في صورتك حكايةً طفولية صغيرة بخطوط سوداء مرتخية وألوان مسطّحة ناعمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-067"><img src="./assets/roster/067.jpg" alt="XXD Panel 067 · رسم الفكاهة اليومية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-067"><strong>067</strong> · رسم الفكاهة اليومية</a><br><sub>يدوّن لحظة طريفة من صورتك صفحةً في دفتر ملاحظات شخصي، مرسومة بالحبر الأحمر والأزرق فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-068"><img src="./assets/roster/068.jpg" alt="XXD Panel 068 · ألبوم الرسم الحر الشرقي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-068"><strong>068</strong> · ألبوم الرسم الحر الشرقي</a><br><sub>يعيد رسم صورتك بالطريقة الشرقية، بخطوط حبر حرّة وألوان مائية خفيفة ومساحات بيضاء واسعة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-069"><img src="./assets/roster/069.jpg" alt="XXD Panel 069 · نافذة اللطخات الزاهية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-069"><strong>069</strong> · نافذة اللطخات الزاهية</a><br><sub>يرسم بضع ضربات فرشاة عريضة نافذةً ملوّنة، ويترك العنصر الرئيسي في صورتك يخرج منها بألوان مشرقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-070"><img src="./assets/roster/070.jpg" alt="XXD Panel 070 · جزيرة مريحة بطلاء سميك" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-070"><strong>070</strong> · جزيرة مريحة بطلاء سميك</a><br><sub>يرسم العنصر الرئيسي في صورتك جزيرةً صغيرة مشرقة تستقر وسط مساحة واسعة من الأبيض الدافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-071"><img src="./assets/roster/071.jpg" alt="XXD Panel 071 · دفتر الشعر الباستيلي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-071"><strong>071</strong> · دفتر الشعر الباستيلي</a><br><sub>يحوّل صورتك إلى بضع شذرات ذكرى بألوان الباستيل تطفو على ورق قريب من الأبيض، مع قصيدة بخط يد مرتخٍ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-072"><img src="./assets/roster/072.jpg" alt="XXD Panel 072 · دفتر الألوان الزاهية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-072"><strong>072</strong> · دفتر الألوان الزاهية</a><br><sub>يجرّد صورتك إلى هندسة مشرقة من الزجاج المصنفر، واضحة في مواضع وضبابية في أخرى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-073"><img src="./assets/roster/073.jpg" alt="XXD Panel 073 · دفتر المدينة الهندسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-073"><strong>073</strong> · دفتر المدينة الهندسية</a><br><sub>يعيد بناء صورتك نموذجاً معمارياً مصغّراً متساوي القياس، مقطوعاً ومحاطاً بالسقالات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-074"><img src="./assets/roster/074.jpg" alt="XXD Panel 074 · دفتر أيقونات المزاج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-074"><strong>074</strong> · دفتر أيقونات المزاج</a><br><sub>يختزل العنصر الرئيسي ومزاج صورتك في أيقونة واحدة مربعة مستديرة الزوايا، أمامية مطفأة اللمعان ومتعددة الطبقات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-075"><img src="./assets/roster/075.jpg" alt="XXD Panel 075 · رسم بأقلام شمعية داكنة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-075"><strong>075</strong> · رسم بأقلام شمعية داكنة</a><br><sub>يترك الأثر الأجدر بالتذكّر من صورتك بقلم شمعي داكن على ورق يدوي بلون الأبيض المائل إلى الكريم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-076"><img src="./assets/roster/076.jpg" alt="XXD Panel 076 · أقلام شمعية بألوان الماكارون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-076"><strong>076</strong> · أقلام شمعية بألوان الماكارون</a><br><sub>يرسم صورتك ذكرى سفر دافئة بقلم شمعي داكن خشن وألوان ماكرون مشرقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-077"><img src="./assets/roster/077.jpg" alt="XXD Panel 077 · رسم مجلة السفر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-077"><strong>077</strong> · رسم مجلة السفر</a><br><sub>يحوّل صورتك إلى صفحة مجلة سفر من طبقات ورق مقصوص بظلال ناعمة ونص إنجليزي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-078"><img src="./assets/roster/078.jpg" alt="XXD Panel 078 · دفتر مطبوع برقائق الذهب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-078"><strong>078</strong> · دفتر مطبوع برقائق الذهب</a><br><sub>يرسم المحيط الأساسي لصورتك بخط رفيع ويضغطه عميقاً في ورق قطني عاجي برقائق ذهب الشامبانيا.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-079"><img src="./assets/roster/079.jpg" alt="XXD Panel 079 · دفتر القلم والألوان الخفيفة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-079"><strong>079</strong> · دفتر القلم والألوان الخفيفة</a><br><sub>يرسم صورتك مخطّطاً ميدانياً نصف مكتمل من خطوط هندسية وحبر حرّ وبضع لمسات مائية خفيفة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-080"><img src="./assets/roster/080.jpg" alt="XXD Panel 080 · حقل الغواش العضوي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-080"><strong>080</strong> · حقل الغواش العضوي</a><br><sub>يضع مزاج صورتك واستعارة صغيرة منها في فراغ واسع، بأشكال عضوية ناعمة وغواش بألوان نباتية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-081"><img src="./assets/roster/081.jpg" alt="XXD Panel 081 · ألبوم ذكريات بالخيوط الملونة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-081"><strong>081</strong> · ألبوم ذكريات بالخيوط الملونة</a><br><sub>يرسم صورتك بخطوط متساوية السماكة من لونين إلى أربعة من ألوانها، كملصق تذكاري شخصي بألوان طباعة محدودة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-082"><img src="./assets/roster/082.jpg" alt="XXD Panel 082 · ألوان مائية تقفز من الورق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-082"><strong>082</strong> · ألوان مائية تقفز من الورق</a><br><sub>يجعل العنصر الرئيسي الوحيد في صورتك ينهض من بقعة ألوان مائية حرّة عالماً صغيراً مجسّماً بسيطاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-083"><img src="./assets/roster/083.jpg" alt="XXD Panel 083 · دفتر الشخصيات القبيحة الظريفة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-083"><strong>083</strong> · دفتر الشخصيات القبيحة الظريفة</a><br><sub>يُبقي عنصراً واحداً من صورتك ويرسم أطرف ما في شخصيته قبيحاً وأخرق عن قصد، لكنه يُعرف من النظرة الأولى.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-084"><img src="./assets/roster/084.jpg" alt="XXD Panel 084 · دفتر التنقيط والخط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-084"><strong>084</strong> · دفتر التنقيط والخط</a><br><sub>يرسم صورتك خاطرةً مدينية هادئة بخطوط هندسية رفيعة ونقاط متفاوتة الكثافة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-085"><img src="./assets/roster/085.jpg" alt="XXD Panel 085 · دفتر المجسمات اليدوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-085"><strong>085</strong> · دفتر المجسمات اليدوية</a><br><sub>يبني صورتك خشبة مسرح يدوية صغيرة من الصلصال واللبّاد والورق المقصوص والخيوط، وسط فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-086"><img src="./assets/roster/086.jpg" alt="XXD Panel 086 · دفتر المطبوعات بالفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-086"><strong>086</strong> · دفتر المطبوعات بالفراغ</a><br><sub>يُبقي من صورتك ثلاث إلى خمس معلومات أساسية ويطبعها طباعةً حريرية محدودة الألوان يقودها الفراغ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-087"><img src="./assets/roster/087.jpg" alt="XXD Panel 087 · خريطة العلاقات بالخيط الأحمر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-087"><strong>087</strong> · خريطة العلاقات بالخيط الأحمر</a><br><sub>يفكّك صورتك إلى دبابيس ويربطها بخيط قرمزي في خريطة تُظهر كيف تترابط أجزاؤها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-088"><img src="./assets/roster/088.jpg" alt="XXD Panel 088 · قصيدة تشكيل الحروف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-088"><strong>088</strong> · قصيدة تشكيل الحروف</a><br><sub>يبني العنصر الرئيسي في صورتك من الكلمات وعلامات الترقيم والنقاط: صورة من بعيد، وحروف كلها عن قرب.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-089"><img src="./assets/roster/089.jpg" alt="XXD Panel 089 · دفتر مشاهد الحياة الصغيرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-089"><strong>089</strong> · دفتر مشاهد الحياة الصغيرة</a><br><sub>يفكّك صورتك إلى مشهد رئيسي واحد وشذرات يومية صغيرة، مرتّبة كصفحة يوميات شخصية مسترخية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-090"><img src="./assets/roster/090.jpg" alt="XXD Panel 090 · خريطة التفكير البصري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-090"><strong>090</strong> · خريطة التفكير البصري</a><br><sub>بدلاً من رسم ما في صورتك، يرسم العلاقات والمعاني الكامنة خلفها خريطةً للتفكير البصري.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-091"><img src="./assets/roster/091.jpg" alt="XXD Panel 091 · ألبوم السفر بالخط الأزرق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-091"><strong>091</strong> · ألبوم السفر بالخط الأزرق</a><br><sub>يرسم صورتك بقلم أزرق واحد مخطّطاً من رحلة، يتوقف حين يكون قد رأى ما يكفي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-092"><img src="./assets/roster/092.jpg" alt="XXD Panel 092 · دفتر الرسم الخطي التعبيري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-092"><strong>092</strong> · دفتر الرسم الخطي التعبيري</a><br><sub>يحوّل الصورة إلى رسم بالقلم بالأبيض والأسود من خطوط محيطية حرة وتظليل متراكب وفراغ واسع.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-093"><img src="./assets/roster/093.jpg" alt="XXD Panel 093 · لوحة هندسية حديثة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-093"><strong>093</strong> · لوحة هندسية حديثة</a><br><sub>يختصر الصورة في كتل لونية هندسية حداثية زاهية ومطفأة اللمعان، بحواف فيها أثر اليد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-094"><img src="./assets/roster/094.jpg" alt="XXD Panel 094 · كتاب كلاسيكي بلونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-094"><strong>094</strong> · كتاب كلاسيكي بلونين</a><br><sub>يحوّل الصورة إلى لوحة من كتاب قديم بخطوط حبر رفيعة ولون خاص واحد وورق واسع الفراغ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-095"><img src="./assets/roster/095.jpg" alt="XXD Panel 095 · دفتر الرسوم التوضيحية بالأحمر والأسود" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-095"><strong>095</strong> · دفتر الرسوم التوضيحية بالأحمر والأسود</a><br><sub>يشرح ما في الصورة بخطوط تقنية سوداء ولون أحمر خاص وبضعة مخططات صغيرة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-096"><img src="./assets/roster/096.jpg" alt="XXD Panel 096 · بطاقة المراسلات الشعبية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-096"><strong>096</strong> · بطاقة المراسلات الشعبية</a><br><sub>يحوّل الصورة إلى بطاقة QSL قديمة تبدو كأنها طُبعت على آلة كاتبة ونُسخت وأُرسلت فعلاً بالبريد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-097"><img src="./assets/roster/097.jpg" alt="XXD Panel 097 · بطاقة تعليمات رجعية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-097"><strong>097</strong> · بطاقة تعليمات رجعية</a><br><sub>يختصر الصورة في رسم توضيحي بلونين، مفيد وطريف قليلاً، كبطاقة تعليمات قديمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-098"><img src="./assets/roster/098.jpg" alt="XXD Panel 098 · كتاب ألوان مائية ساذج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-098"><strong>098</strong> · كتاب ألوان مائية ساذج</a><br><sub>يعيد سرد الصورة كصفحة من كتاب مصوّر، زاهية ومرتخية وغير مكتملة عن قصد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-099"><img src="./assets/roster/099.jpg" alt="XXD Panel 099 · تميمة المحارف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-099"><strong>099</strong> · تميمة المحارف</a><br><sub>يعيد تصميم بطل صورتك كتميمة سهلة التذكر، أمام سطر واحد من حروف عملاقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-100"><img src="./assets/roster/100.jpg" alt="XXD Panel 100 · لوحة سردية من الفنون الشعبية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-100"><strong>100</strong> · لوحة سردية من الفنون الشعبية</a><br><sub>يحوّل الصورة إلى حكاية شعبية صغيرة ساذجة، بحبيبات الطباشير الشمعي وروح الحياة اليومية.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>101–150</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-101"><img src="./assets/roster/101.jpg" alt="XXD Panel 101 · دفتر ذكريات من تسع خانات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-101"><strong>101</strong> · دفتر ذكريات من تسع خانات</a><br><sub>يقسّم صورة واحدة إلى تسع ذكريات صغيرة مرسومة بخربشات، مرتبة كصفحة من مذكرات شخصية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-102"><img src="./assets/roster/102.jpg" alt="XXD Panel 102 · مجلة هندسة السكينة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-102"><strong>102</strong> · مجلة هندسة السكينة</a><br><sub>يقطّر الصورة في شكل هندسي واحد هادئ وصافٍ، فيه حيوية خافتة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-103"><img src="./assets/roster/103.jpg" alt="XXD Panel 103 · تركيب تجريدي نابض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-103"><strong>103</strong> · تركيب تجريدي نابض</a><br><sub>يفكك الصورة إلى كتل لونية زاهية وخطوط يدوية خشنة، ثم يعيد تركيبها لوحةً تجريدية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-104"><img src="./assets/roster/104.jpg" alt="XXD Panel 104 · سجلّ النقاط وروح الزِن" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-104"><strong>104</strong> · سجلّ النقاط وروح الزِن</a><br><sub>يقطّر الصورة في شكل من نقاط الطباعة النصفية وبضعة خطوط ملونة وفراغ هادئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-105"><img src="./assets/roster/105.jpg" alt="XXD Panel 105 · مختارات الفراغ الشعري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-105"><strong>105</strong> · مختارات الفراغ الشعري</a><br><sub>يختار أجمل لحظة واحدة في الصورة ويحوّلها إلى كولاج ورقي هادئ شديد البساطة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-106"><img src="./assets/roster/106.jpg" alt="XXD Panel 106 · ذاكرة البكسل الناعمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-106"><strong>106</strong> · ذاكرة البكسل الناعمة</a><br><sub>يجرّد الصورة حتى لا يبقى منها إلا شكلان أو ثلاثة، ثم يستعيدها بكسلات باستيلية ناعمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-107"><img src="./assets/roster/107.jpg" alt="XXD Panel 107 · شِعر الكلمات المصوّرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-107"><strong>107</strong> · شِعر الكلمات المصوّرة</a><br><sub>يرسم أزهار الصورة ونوافذها وطرقها ورياحها صوراً صغيرة تحل محل الكلمات في قصيدة قصيرة تُقرأ فعلاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-108"><img src="./assets/roster/108.jpg" alt="XXD Panel 108 · سجل القصّ الورقي للفن الشعبي الجديد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-108"><strong>108</strong> · سجل القصّ الورقي للفن الشعبي الجديد</a><br><sub>يقص أوضح أشكال الصورة كولاجاً هادئاً من الورق الملون بنكهة الفن الشعبي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-109"><img src="./assets/roster/109.jpg" alt="XXD Panel 109 · سجل التفكيك الهندسي الناعم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-109"><strong>109</strong> · سجل التفكيك الهندسي الناعم</a><br><sub>يفكك الصورة إلى بضع كتل كبيرة كاملة، ثم يعيد تركيب هيئة معروفة بألوان ناعمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-110"><img src="./assets/roster/110.jpg" alt="XXD Panel 110 · أطلس المشاهد اليومية اليابانية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-110"><strong>110</strong> · أطلس المشاهد اليومية اليابانية</a><br><sub>يرتّب الأشياء الصغيرة الجديرة بالتذكر في الصورة على خريطة يومية فيها مسارات ومساحة للتنفس.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-111"><img src="./assets/roster/111.jpg" alt="XXD Panel 111 · سجلّ الكولاج النسيجي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-111"><strong>111</strong> · سجلّ الكولاج النسيجي</a><br><sub>يخيط أكثر علاقة جديرة بالتذكر في الصورة كولاجاً صغيراً دافئاً من القماش.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-112"><img src="./assets/roster/112.jpg" alt="XXD Panel 112 · سجلّ الورق والخط الذهبي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-112"><strong>112</strong> · سجلّ الورق والخط الذهبي</a><br><sub>شريط واحد غير منتظم من لون الورق يحمل ذكرى صغيرة هادئة فيها لمحة من الذهب.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-113"><img src="./assets/roster/113.jpg" alt="XXD Panel 113 · كولاج بكسلي من شظايا الصدف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-113"><strong>113</strong> · كولاج بكسلي من شظايا الصدف</a><br><sub>يبني عنصر الصورة من أقل من مئتي قطعة صدفية مربعة تتبعثر ببطء في الفراغ الأبيض.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-114"><img src="./assets/roster/114.jpg" alt="XXD Panel 114 · خربشات باستيل سكراب بوك عتيقة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-114"><strong>114</strong> · خربشات باستيل سكراب بوك عتيقة</a><br><sub>يعيد رسم الصورة ككولاج خربشات باستيلية من دفتر قصاصات، على ورق يتنفس.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-115"><img src="./assets/roster/115.jpg" alt="XXD Panel 115 · سجلّ كولاج الختم الباستيلي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-115"><strong>115</strong> · سجلّ كولاج الختم الباستيلي</a><br><sub>يرسم الذكرى الجوهرية في الصورة كختم صغير من خربشات الباستيل على ورق عتيق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-116"><img src="./assets/roster/116.jpg" alt="XXD Panel 116 · سجلّ خربشات الباستيل على الورق الفاتح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-116"><strong>116</strong> · سجلّ خربشات الباستيل على الورق الفاتح</a><br><sub>يترك المحيط الواضح للصورة على ورق شديد الفتوح بطباشير شمعي ملون خشن الحبيبات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-117"><img src="./assets/roster/117.jpg" alt="XXD Panel 117 · سجلّ الخطوط الرفيعة والباستيل والفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-117"><strong>117</strong> · سجلّ الخطوط الرفيعة والباستيل والفراغ</a><br><sub>يأخذ مرساة بصرية واحدة من الصورة ويعيد تكوينها بخطوط رفيعة وألوان باهتة وفراغ كثير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-118"><img src="./assets/roster/118.jpg" alt="XXD Panel 118 · سجلّ اسكتشات الغرافيت والفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-118"><strong>118</strong> · سجلّ اسكتشات الغرافيت والفراغ</a><br><sub>يحتفظ بالعلاقات الجديرة بالتذكر في الصورة، ثم يعيد تكوينها بقلم الرصاص والفراغ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-119"><img src="./assets/roster/119.jpg" alt="XXD Panel 119 · سجلّ النسيج المخيط يدوياً والفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-119"><strong>119</strong> · سجلّ النسيج المخيط يدوياً والفراغ</a><br><sub>يترك لبضع قطع قماش وبعض الغرز أن تحمل أدفأ ذكرى في الصورة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-120"><img src="./assets/roster/120.jpg" alt="XXD Panel 120 · سجل الاسكتش المعماري المفاهيمي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-120"><strong>120</strong> · سجل الاسكتش المعماري المفاهيمي</a><br><sub>يحوّل ذاكرة المكان في الصورة إلى اسكتش معماري مفاهيمي يتسع للفراغ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-121"><img src="./assets/roster/121.jpg" alt="XXD Panel 121 · مدونة تنسيق رسومات الحياة اليومية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-121"><strong>121</strong> · مدونة تنسيق رسومات الحياة اليومية</a><br><sub>يحوّل شعوراً يومياً صغيراً إلى رسم لأسلوب الحياة واسع الفراغ، تتعاون فيه الصورة والكلمات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-122"><img src="./assets/roster/122.jpg" alt="XXD Panel 122 · دفتر الهافتون الأحادي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-122"><strong>122</strong> · دفتر الهافتون الأحادي</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى طبعة صغيرة بنقاط سوداء ورمادية مع سطر واحد بخط يد أحمر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-123"><img src="./assets/roster/123.jpg" alt="XXD Panel 123 · قلم أحمر وأزرق بخطوط زاوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-123"><strong>123</strong> · قلم أحمر وأزرق بخطوط زاوية</a><br><sub>يعيد رسم العنصر الرئيسي في صورتك بقلمين ملوّنين أحمر وأزرق وخطوط حادة الزوايا مع فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-124"><img src="./assets/roster/124.jpg" alt="XXD Panel 124 · فراغ كولاج القماش" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-124"><strong>124</strong> · فراغ كولاج القماش</a><br><sub>يركّب العنصر الرئيسي في صورتك من قطع قماش كبيرة وبضع غرز، كلوحة رقع دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-125"><img src="./assets/roster/125.jpg" alt="XXD Panel 125 · فراغ الكرايون العفوي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-125"><strong>125</strong> · فراغ الكرايون العفوي</a><br><sub>يرسم العنصر الرئيسي في صورتك بأقلام الكرايون والباستيل الزيتي بأسلوب طفولي، كختم صغير في كتاب مصوّر مع لمسة لون زاهية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-126"><img src="./assets/roster/126.jpg" alt="XXD Panel 126 · كولاج مصغّر شاعري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-126"><strong>126</strong> · كولاج مصغّر شاعري</a><br><sub>يصغّر صورتك إلى كولاج بحجم طابع بريدي من الألوان المائية والورق الممزّق على ورقة يدوية واسعة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-127"><img src="./assets/roster/127.jpg" alt="XXD Panel 127 · كولاج معماري بوسائط مختلطة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-127"><strong>127</strong> · كولاج معماري بوسائط مختلطة</a><br><sub>يحوّل صورتك إلى كولاج صغير يشبه ورقة دراسة معمارية، مع بضعة خطوط إنشائية وملاحظات بخط اليد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-128"><img src="./assets/roster/128.jpg" alt="XXD Panel 128 · رحلة ميدالية المينا" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-128"><strong>128</strong> · رحلة ميدالية المينا</a><br><sub>يضغط صورتك داخل ميدالية تذكارية مستديرة من المينا مع بضعة أسطر بخط مذيّل أنيق، كملصق سفر بسيط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-129"><img src="./assets/roster/129.jpg" alt="XXD Panel 129 · الفراغ الشرقي المنتشر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-129"><strong>129</strong> · الفراغ الشرقي المنتشر</a><br><sub>يحوّل صورتك إلى رمز ظلّي شرقي بجوار كتلة لونية كبيرة ذات حواف ناعمة متوهجة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-130"><img src="./assets/roster/130.jpg" alt="XXD Panel 130 · كولاج هندسي حاد الأوجه" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-130"><strong>130</strong> · كولاج هندسي حاد الأوجه</a><br><sub>يقطّع العنصر الرئيسي في صورتك إلى مسطّحات هندسية حادة الحواف بالأسود والأبيض والرمادي مع لون بارز أو لونين.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-131"><img src="./assets/roster/131.jpg" alt="XXD Panel 131 · كولاج الصور والخربشات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-131"><strong>131</strong> · كولاج الصور والخربشات</a><br><sub>يقصّ صورتك إلى مجموعة صغيرة من القطع على ورق أبيض، ثم يضيف أُطراً سوداء خشنة وبعض الخربشات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-132"><img src="./assets/roster/132.jpg" alt="XXD Panel 132 · رحلة بالقلم والغسلات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-132"><strong>132</strong> · رحلة بالقلم والغسلات</a><br><sub>يرسم صورتك بخطوط قلم مرتعشة وبضع غسلات لونية دافئة، كرسم مدينة سريع بحجم طابع بريدي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-133"><img src="./assets/roster/133.jpg" alt="XXD Panel 133 · تنقيط وطباعة شفافة متراكبة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-133"><strong>133</strong> · تنقيط وطباعة شفافة متراكبة</a><br><sub>يبني العنصر الرئيسي في صورتك من طبقات شفافة بحبر واحد تزداد عمقاً حيث تتراكب، مع تنقيط دقيق يجسّم الحجم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-134"><img src="./assets/roster/134.jpg" alt="XXD Panel 134 · حكاية كتاب مصور ومجال لوني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-134"><strong>134</strong> · حكاية كتاب مصور ومجال لوني</a><br><sub>فراغ واسع في الأعلى، وعنصر صغير يروي حكاية في الوسط، وشريط عريض من الألوان الممتزجة في الأسفل، كصفحة من كتاب مصوّر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-135"><img src="./assets/roster/135.jpg" alt="XXD Panel 135 · مجلة شارع بألوان موضعية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-135"><strong>135</strong> · مجلة شارع بألوان موضعية</a><br><sub>يحوّل صورتك إلى ملصق بروح مجلات الشارع بخطوط يدوية خشنة وبضعة ألوان موضعية متصادمة وحبيبات طباعة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-136"><img src="./assets/roster/136.jpg" alt="XXD Panel 136 · فراغ سريالي شاعري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-136"><strong>136</strong> · فراغ سريالي شاعري</a><br><sub>يعيد كتابة صورتك لوحةً صغيرة على القماش بأسلوب سريالي عفوي، تقوم على فكرة واحدة عبثية لكنها في محلّها.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-137"><img src="./assets/roster/137.jpg" alt="XXD Panel 137 · كولاج الحفر والملمس" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-137"><strong>137</strong> · كولاج الحفر والملمس</a><br><sub>يرسم عنصراً ضئيلاً بخطوط حفر رفيعة، ثم يضع فوقه كتلة أو كتلتين لونيتين مطبوعتين بخشونة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-138"><img src="./assets/roster/138.jpg" alt="XXD Panel 138 · نحت ورقي شرقي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-138"><strong>138</strong> · نحت ورقي شرقي</a><br><sub>يطوي الورق اليدوي ويضغطه ويقصّه ليصنع من صورتك نقشاً بارزاً ضحلاً صغيراً على صفحة بيضاء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-139"><img src="./assets/roster/139.jpg" alt="XXD Panel 139 · حقول خطية بترميز النص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-139"><strong>139</strong> · حقول خطية بترميز النص</a><br><sub>يرمّز صورتك في حقل صغير من خطوط أفقية وعمودية بالغة الرقة: تجريد من بعيد، وملامح خافتة من قريب.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-140"><img src="./assets/roster/140.jpg" alt="XXD Panel 140 · جزيرة بصرية بوسائط جافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-140"><strong>140</strong> · جزيرة بصرية بوسائط جافة</a><br><sub>يختزل صورتك في جزيرة صغيرة مرسومة بالغواش والباستيل الزيتي وسط صفحة بيضاء، كذكرى محفوظة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-141"><img src="./assets/roster/141.jpg" alt="XXD Panel 141 · خطوط يدوية بسيطة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-141"><strong>141</strong> · خطوط يدوية بسيطة</a><br><sub>يرسم العنصر الرئيسي في صورتك ببضعة خطوط يدوية رفيعة مرتعشة قليلاً، ويحيط به فراغ شبه كامل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-142"><img src="./assets/roster/142.jpg" alt="XXD Panel 142 · أقنعة حروف وصور ممتدة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-142"><strong>142</strong> · أقنعة حروف وصور ممتدة</a><br><sub>يستخرج كلمة واحدة من صورتك ويضع العنصر داخل حروف ممدودة ومستطالة، فيصير النص والصورة شيئاً واحداً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-143"><img src="./assets/roster/143.jpg" alt="XXD Panel 143 · كلمات ملونة ترسم محيط الشكل · رسوم حروفية · لوحة بإطار زجاجي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-143"><strong>143</strong> · كلمات ملونة ترسم محيط الشكل · رسوم حروفية · لوحة بإطار زجاجي</a><br><sub>تشكّل موضوع الصورة بكلمات مستخلصة منها ترسم محيط الشكل والنور والظل: صورة من بعيد، وكلها كلمات عن قرب.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-144"><img src="./assets/roster/144.jpg" alt="XXD Panel 144 · خط هندسي بتفريغ أبيض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-144"><strong>144</strong> · خط هندسي بتفريغ أبيض</a><br><sub>يعيد رسم العنصر الرئيسي في صورتك بخطوط رفيعة فوق كتلة لونية هندسية واحدة: مفرّغ بالأبيض داخلها، وخطاً من جديد خارجها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-145"><img src="./assets/roster/145.jpg" alt="XXD Panel 145 · طباعة عتيقة بألوان موضعية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-145"><strong>145</strong> · طباعة عتيقة بألوان موضعية</a><br><sub>يطبع صورتك مشهداً صغيراً عتيقاً بتظليل محفور وتنقيط وهافتون، بطبقات من بضعة ألوان موضعية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-146"><img src="./assets/roster/146.jpg" alt="XXD Panel 146 · رسم تاريخ طبيعي لوشاح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-146"><strong>146</strong> · رسم تاريخ طبيعي لوشاح</a><br><sub>يرسم العنصر الرئيسي في صورتك زخرفةً من علم التاريخ الطبيعي بخطوط محفورة دقيقة وبضعة ألوان مسطّحة زاهية، كطبعة وشاح حريري.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-147"><img src="./assets/roster/147.jpg" alt="XXD Panel 147 · تغليف البنتو الغذائي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-147"><strong>147</strong> · تغليف البنتو الغذائي</a><br><sub>يستبدل كل ما في صورتك بالطعام، ويعبّئه في علبة أطعمة جاهزة شفافة من متجر صغير، ويصوّره من الأعلى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-148"><img src="./assets/roster/148.jpg" alt="XXD Panel 148 · كولاج اليوميات البصرية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-148"><strong>148</strong> · كولاج اليوميات البصرية</a><br><sub>يحوّل صورتك إلى صفحة يوميات شخصية من قطع الصور والأوراق اللاصقة والشريط والتذاكر وخط اليد، مع فراغ واسع.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-149"><img src="./assets/roster/149.jpg" alt="XXD Panel 149 · فن مسطح بملمس يدوي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-149"><strong>149</strong> · فن مسطح بملمس يدوي</a><br><sub>يعيد بناء العنصر الرئيسي في صورتك من كتل لونية كبيرة بحبيبات الورق وملمس الباستيل، ككولاج من الورق المقصوص.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-150"><img src="./assets/roster/150.jpg" alt="XXD Panel 150 · قصاصات ورقية رجعية حديثة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-150"><strong>150</strong> · قصاصات ورقية رجعية حديثة</a><br><sub>يقصّ صورتك إلى ظلال وأشكال هندسية وعضوية من الورق الملوّن، ككولاج صغير بروح الحداثة في منتصف القرن.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>151–200</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-151"><img src="./assets/roster/151.jpg" alt="XXD Panel 151 · رسم يدوي فطري مسطح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-151"><strong>151</strong> · رسم يدوي فطري مسطح</a><br><sub>يرسم أكثر جزء مميز في صورتك فقط، بكتل لونية مسطّحة وخطوط يدوية متمايلة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-152"><img src="./assets/roster/152.jpg" alt="XXD Panel 152 · فن ورقي بقاعدة لونية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-152"><strong>152</strong> · فن ورقي بقاعدة لونية</a><br><sub>يقصّ العنصر الرئيسي في صورتك إلى قطع ورق قليلة ويضعها على شريط لوني صلب في الأسفل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-153"><img src="./assets/roster/153.jpg" alt="XXD Panel 153 · خربشات يوميات أحادية اللون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-153"><strong>153</strong> · خربشات يوميات أحادية اللون</a><br><sub>يرسم بطل صورتك كأنه خُطّ بقلم أخضر واحد على ورق مربعات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-154"><img src="./assets/roster/154.jpg" alt="XXD Panel 154 · بكسل رجعي وفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-154"><strong>154</strong> · بكسل رجعي وفراغ</a><br><sub>يحوّل بطل صورتك إلى رسم بكسل رجعي صغير بأسلوب 16-بت تحيط به مساحة فارغة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-155"><img src="./assets/roster/155.jpg" alt="XXD Panel 155 · منظور النقطة الواحدة بألوان مخففة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-155"><strong>155</strong> · منظور النقطة الواحدة بألوان مخففة</a><br><sub>يرسم صورتك بخطوط قلم بمنظور النقطة الواحدة، مع غسلة ألوان مائية باهتة جداً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-156"><img src="./assets/roster/156.jpg" alt="XXD Panel 156 · رسم بلونين وانزياح طباعي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-156"><strong>156</strong> · رسم بلونين وانزياح طباعي</a><br><sub>يطبع بطل صورتك بحبرين فقط، في رسم صغير بأسلوب الريزوغراف مع انزياح طباعي خفيف.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-157"><img src="./assets/roster/157.jpg" alt="XXD Panel 157 · طبعات أثرية بالحبر والفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-157"><strong>157</strong> · طبعات أثرية بالحبر والفراغ</a><br><sub>يحوّل بطل صورتك إلى طبعة حبر عن نقش حجري قديم، متآكلة ومتقطعة، على ورقة واسعة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-158"><img src="./assets/roster/158.jpg" alt="XXD Panel 158 · كولاج بخامات مختلطة على الورق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-158"><strong>158</strong> · كولاج بخامات مختلطة على الورق</a><br><sub>يبني بطل صورتك من صفحات كتب ممزقة وقصاصات صحف وخطوط قلم رصاص حرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-159"><img src="./assets/roster/159.jpg" alt="XXD Panel 159 · ملصق تجريبي بالحروف والنقاط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-159"><strong>159</strong> · ملصق تجريبي بالحروف والنقاط</a><br><sub>يعيد بناء بطل صورتك من حروف ومصفوفة نقطية وتنقيط نصفي، مع عنوان نقطي متشابك معه.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-160"><img src="./assets/roster/160.jpg" alt="XXD Panel 160 · خطوط حبر حرة وألوان مائية خفيفة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-160"><strong>160</strong> · خطوط حبر حرة وألوان مائية خفيفة</a><br><sub>يرسم بطل صورتك بخطوط حبر حرة كالاسكتش مع لمسات قليلة من الألوان المائية الشفافة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-161"><img src="./assets/roster/161.jpg" alt="XXD Panel 161 · حقل لوني مرسوم يتجاوز الإطار" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-161"><strong>161</strong> · حقل لوني مرسوم يتجاوز الإطار</a><br><sub>يرسم بالفرشاة مستطيلاً لونياً صغيراً على ورق أبيض كلوحة ثانية، ويخرج العنصر قليلاً عن حافته.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-162"><img src="./assets/roster/162.jpg" alt="XXD Panel 162 · رسم قصصي على قصاصة ورق بيضاء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-162"><strong>162</strong> · رسم قصصي على قصاصة ورق بيضاء</a><br><sub>يرسم بطل صورتك كشخصية من كتاب أطفال بملمس أقلام الشمع، فوق قصاصة ورق بيضاء مقصوصة باليد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-163"><img src="./assets/roster/163.jpg" alt="XXD Panel 163 · تكوين ختم مركزي بمساحات لونية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-163"><strong>163</strong> · تكوين ختم مركزي بمساحات لونية</a><br><sub>يختزل بطل صورتك في شعار صغير من ألوان مسطّحة نظيفة، موضوع في المنتصف تماماً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-164"><img src="./assets/roster/164.jpg" alt="XXD Panel 164 · مشهد مصغر بالحبر والخطوط المعمارية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-164"><strong>164</strong> · مشهد مصغر بالحبر والخطوط المعمارية</a><br><sub>يحوّل صورتك إلى مشهد معماري صغير في منظر طبيعي بالحبر الباهت، مرسوم كاسكتش مهندس مع لمسة برتقالية واحدة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-165"><img src="./assets/roster/165.jpg" alt="XXD Panel 165 · كولاج يكشف المشهد عبر شق ورقي مركزي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-165"><strong>165</strong> · كولاج يكشف المشهد عبر شق ورقي مركزي</a><br><sub>يمزّق فتحة في منتصف ورقة فاتحة، ويظهر بطل صورتك داخلها بكتل لونية هندسية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-166"><img src="./assets/roster/166.jpg" alt="XXD Panel 166 · ديوراما متساوية القياس بنحت بارز ضحل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-166"><strong>166</strong> · ديوراما متساوية القياس بنحت بارز ضحل</a><br><sub>يبني بطل صورتك في مجسّم مصغّر بمنظور متساوي القياس، يرتفع طبقات كنحت بارز ضحل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-167"><img src="./assets/roster/167.jpg" alt="XXD Panel 167 · موجة مركزية بملمس حبر بارز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-167"><strong>167</strong> · موجة مركزية بملمس حبر بارز</a><br><sub>يضع بطل صورتك على موجة مجرّدة في المنتصف، مطبوعة كأنها بحبر سميك بارز.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-168"><img src="./assets/roster/168.jpg" alt="XXD Panel 168 · حقل مرسوم بطبقات مع حفظ بياض الورق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-168"><strong>168</strong> · حقل مرسوم بطبقات مع حفظ بياض الورق</a><br><sub>يرسم بالفرشاة حقلاً لونياً دافئاً بطبقات على ورق أبيض، ويكون بطل صورتك هو البياض الذي تُرك بلا لون.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-169"><img src="./assets/roster/169.jpg" alt="XXD Panel 169 · رسم صغير بالحبر والمغرة الدافئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-169"><strong>169</strong> · رسم صغير بالحبر والمغرة الدافئة</a><br><sub>يرسم بطل صورتك اسكتشاً صغيراً معزولاً بالحبر وغسلة مغرة، ويتوقف عند رسم الجزء المهم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-170"><img src="./assets/roster/170.jpg" alt="XXD Panel 170 · رسم صغير بخامات جافة بالأسود والأحمر الصدئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-170"><strong>170</strong> · رسم صغير بخامات جافة بالأسود والأحمر الصدئ</a><br><sub>يرسم بطل صورتك رسماً صغيراً جداً بضربات قليلة خشنة بأقلام الشمع، بالأسود الفحمي وقليل من الأحمر الصدئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-171"><img src="./assets/roster/171.jpg" alt="XXD Panel 171 · هيكل رأسي ومشاهد متناثرة دقيقة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-171"><strong>171</strong> · هيكل رأسي ومشاهد متناثرة دقيقة</a><br><sub>يرفع بضعة خطوط رأسية باهتة في بياض دافئ واسع، وينثر أشخاص صورتك وأشياءها كجزر صغيرة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-172"><img src="./assets/roster/172.jpg" alt="XXD Panel 172 · موضوع مركزي وطبقات هندسية شفافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-172"><strong>172</strong> · موضوع مركزي وطبقات هندسية شفافة</a><br><sub>يضع بطل صورتك صغيراً في المنتصف تماماً، وخلفه أشكال هندسية شفافة باهتة تطفو بهدوء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-173"><img src="./assets/roster/173.jpg" alt="XXD Panel 173 · مشهد مصغر من الورق والنص بلون العاج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-173"><strong>173</strong> · مشهد مصغر من الورق والنص بلون العاج</a><br><sub>يختزل صورتك في مشهد ورقي صغير مبني من صفحات كتب قديمة ونصوص، يطفو في بياض دافئ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-174"><img src="./assets/roster/174.jpg" alt="XXD Panel 174 · تجمع ملصقات مرسومة بخطوط عفوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-174"><strong>174</strong> · تجمع ملصقات مرسومة بخطوط عفوية</a><br><sub>يقسم بطل صورتك إلى ملصقات مرسومة يدوياً بخطوط عريضة، ثم يجمعها في المنتصف لتصير شكلاً واحداً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-175"><img src="./assets/roster/175.jpg" alt="XXD Panel 175 · مشهد ورقي عاجي بإضاءة كهرمانية خلفية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-175"><strong>175</strong> · مشهد ورقي عاجي بإضاءة كهرمانية خلفية</a><br><sub>يحوّل صورتك إلى منحوتة ورقية عاجية صغيرة متعددة الطبقات، يتسلل بين طبقاتها ضوء كهرماني دافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-176"><img src="./assets/roster/176.jpg" alt="XXD Panel 176 · مخطط طقسي مرسوم يدوياً بنحت ضحل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-176"><strong>176</strong> · مخطط طقسي مرسوم يدوياً بنحت ضحل</a><br><sub>يُجلس بطل صورتك في قلب مخطط طقسي دقيق مرسوم بخطوط رفيعة، يرتفع طبقات وينفتح نحو الخارج.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-177"><img src="./assets/roster/177.jpg" alt="XXD Panel 177 · جزيرة مصغرة بطباعة خطية وحدود غير منتظمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-177"><strong>177</strong> · جزيرة مصغرة بطباعة خطية وحدود غير منتظمة</a><br><sub>يضغط قلب صورتك في جزيرة صغيرة واحدة غير منتظمة الشكل بأسلوب الطباعة، بالكحلي الحبري والزيتوني الرمادي ونقطة من القرمزي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-178"><img src="./assets/roster/178.jpg" alt="XXD Panel 178 · علامة حبر في دفتر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-178"><strong>178</strong> · علامة حبر في دفتر</a><br><sub>يختزل صورتك في علامة صغيرة واحدة مخربشة بحبر قديم، كرسمة سريعة في زاوية دفتر يوميات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-179"><img src="./assets/roster/179.jpg" alt="XXD Panel 179 · عرض مشاهد مصغرة على شريط عائم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-179"><strong>179</strong> · عرض مشاهد مصغرة على شريط عائم</a><br><sub>يحوّل قلب صورتك إلى بضع قطع عرض مصغّرة متباعدة على شريط عاجي عائم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-180"><img src="./assets/roster/180.jpg" alt="XXD Panel 180 · ختم سفر دائري بطابع عتيق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-180"><strong>180</strong> · ختم سفر دائري بطابع عتيق</a><br><sub>يحفر بطل صورتك وتلميحاً أو تلميحين من مكانه في ختم تذكاري دائري عتيق على ورق عاجي قديم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-181"><img src="./assets/roster/181.jpg" alt="XXD Panel 181 · مشهد بالحبر والألوان الأدبية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-181"><strong>181</strong> · مشهد بالحبر والألوان الأدبية</a><br><sub>يرسم صورتك لوحة أدبية صغيرة على طريقة رسامي الأدباء الصينيين، الحبر عمادها واللون الخفيف سندها، مع فراغ وفير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-182"><img src="./assets/roster/182.jpg" alt="XXD Panel 182 · مشهد رسومي بكسلي مصغر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-182"><strong>182</strong> · مشهد رسومي بكسلي مصغر</a><br><sub>يختزل العنصر الرئيسي في الصورة إلى رسم بكسلي صغير حاد الحواف يستقر بهدوء وسط فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-183"><img src="./assets/roster/183.jpg" alt="XXD Panel 183 · تكوين عضوي أخضر في الزاوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-183"><strong>183</strong> · تكوين عضوي أخضر في الزاوية</a><br><sub>يختزل عنصر الصورة في مجموعة صغيرة من الأشكال الطبيعية في إحدى الزوايا، يثبّتها أخضر داكن فوق أرضية كريمية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-184"><img src="./assets/roster/184.jpg" alt="XXD Panel 184 · مشهد يومي مرسوم داخل مربع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-184"><strong>184</strong> · مشهد يومي مرسوم داخل مربع</a><br><sub>يجمع تفاصيل الحياة اليومية في الصورة داخل مشهد مربع صغير، مرسوم بخطوط حرة وأقلام ملونة وألوان مائية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-185"><img src="./assets/roster/185.jpg" alt="XXD Panel 185 · ملصق أحادي اللون بلمسة فاتحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-185"><strong>185</strong> · ملصق أحادي اللون بلمسة فاتحة</a><br><sub>يرسم عنصر الصورة ملصقاً صغيراً بالأبيض والأسود مرسوماً باليد، مع لمسة لون فاتح واحدة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-186"><img src="./assets/roster/186.jpg" alt="XXD Panel 186 · شبكة ذكريات هندسية من تسع خلايا" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-186"><strong>186</strong> · شبكة ذكريات هندسية من تسع خلايا</a><br><sub>يقسّم الصورة إلى تسع شذرات من الذاكرة ويرتبها في شبكة من كتل لونية هندسية مسطحة وناعمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-187"><img src="./assets/roster/187.jpg" alt="XXD Panel 187 · كولاج أرشيفي بحروف كبيرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-187"><strong>187</strong> · كولاج أرشيفي بحروف كبيرة</a><br><sub>يحوّل عنصر الصورة إلى كولاج أرشيفي من شرائح فوتوغرافية وخطوط هندسية فوق حروف ضخمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-188"><img src="./assets/roster/188.jpg" alt="XXD Panel 188 · أرشيف معماري بدرجات ذهبية دافئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-188"><strong>188</strong> · أرشيف معماري بدرجات ذهبية دافئة</a><br><sub>يصغّر عنصر الصورة إلى عيّنة معمارية صغيرة فوق فراغ بلون الورق القديم، مع عنوان بلون الذهب الرملي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-189"><img src="./assets/roster/189.jpg" alt="XXD Panel 189 · مشهد علبة كبريت بإطار مزدوج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-189"><strong>189</strong> · مشهد علبة كبريت بإطار مزدوج</a><br><sub>يرسم الصورة لوحةً صغيرة على ملصق علبة كبريت قديمة، بإطار مزدوج وعمود جانبي ضيق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-190"><img src="./assets/roster/190.jpg" alt="XXD Panel 190 · باستيل عفوي بارد بلمسات دافئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-190"><strong>190</strong> · باستيل عفوي بارد بلمسات دافئة</a><br><sub>يرسم الصورة لوحةً صغيرة عفوية بالباستيل في درجات رمادية باردة، مع لمسة دافئة واحدة فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-191"><img src="./assets/roster/191.jpg" alt="XXD Panel 191 · مساحة باستيل مستطيلة بحواف ناعمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-191"><strong>191</strong> · مساحة باستيل مستطيلة بحواف ناعمة</a><br><sub>يرسم الصورة داخل مستطيل صغير من ألوان الباستيل بحواف متآكلة، يطفو وسط فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-192"><img src="./assets/roster/192.jpg" alt="XXD Panel 192 · رسم صغير بألوان قديمة محدودة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-192"><strong>192</strong> · رسم صغير بألوان قديمة محدودة</a><br><sub>يختزل الصورة في رسم صغير من ظلال وكتل لونية، مطبوع على الورق بلونين إلى أربعة ألوان عتيقة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-193"><img src="./assets/roster/193.jpg" alt="XXD Panel 193 · ألوان مائية هادئة على قاعدة منخفضة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-193"><strong>193</strong> · ألوان مائية هادئة على قاعدة منخفضة</a><br><sub>يرسم الصورة مجموعة صغيرة من أشكال مائية هادئة فوق قاعدة فاتحة منخفضة، مع ورق خالٍ واسع حولها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-194"><img src="./assets/roster/194.jpg" alt="XXD Panel 194 · نموذج محوري مشرق على قاعدة موقع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-194"><strong>194</strong> · نموذج محوري مشرق على قاعدة موقع</a><br><sub>يحوّل عنصر الصورة إلى نموذج كتلي محوري زاهي الألوان ينمو من قاعدة موقع مسطحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-195"><img src="./assets/roster/195.jpg" alt="XXD Panel 195 · مونتاج أرشيفي بلمسة مضيئة واحدة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-195"><strong>195</strong> · مونتاج أرشيفي بلمسة مضيئة واحدة</a><br><sub>يعيد تحرير الصورة في مونتاج أرشيفي بالأبيض والأسود والرمادي الدافئ، لا يحتفظ منها إلا بلون زاهٍ واحد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-196"><img src="./assets/roster/196.jpg" alt="XXD Panel 196 · مشهد أشخاص هندسي من الأعلى" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-196"><strong>196</strong> · مشهد أشخاص هندسي من الأعلى</a><br><sub>ينظر إلى الأشخاص في الصورة من الأعلى ويعيد رسمهم أشكالاً هندسية مسطحة من دوائر وكبسولات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-197"><img src="./assets/roster/197.jpg" alt="XXD Panel 197 · عالم داخل قفص بأسلوب الفن الشعبي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-197"><strong>197</strong> · عالم داخل قفص بأسلوب الفن الشعبي</a><br><sub>يضع موضوع الصورة داخل قفص ويرسمه عالماً صغيراً بأسلوب فن شعبي مسطح ودافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-198"><img src="./assets/roster/198.jpg" alt="XXD Panel 198 · كولاج أزياء عائم بألوان محدودة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-198"><strong>198</strong> · كولاج أزياء عائم بألوان محدودة</a><br><sub>يرسم عنصر الصورة رسماً مفاهيمياً للأزياء عديم الوزن، مطبوعاً بالكولاج والنقاط النصفية وألوان قليلة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-199"><img src="./assets/roster/199.jpg" alt="XXD Panel 199 · كولاج أزياء مصغر مشرق وواسع الفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-199"><strong>199</strong> · كولاج أزياء مصغر مشرق وواسع الفراغ</a><br><sub>يصغّر عنصر الصورة إلى بضع شخصيات صغيرة طافية بأسلوب رسوم الأزياء، وسط أبيض دافئ مشرق وواسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-200"><img src="./assets/roster/200.jpg" alt="XXD Panel 200 · مشهد خطي أحادي بالرمادي المزرق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-200"><strong>200</strong> · مشهد خطي أحادي بالرمادي المزرق</a><br><sub>يرسم الصورة مشهداً خطياً صغيراً فيه آثار الاسكتش، بخطوط مسترخية بلون رمادي مزرق واحد.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>201–250</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-201"><img src="./assets/roster/201.jpg" alt="XXD Panel 201 · مجسم يدوي مصغر بدرجات كريمية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-201"><strong>201</strong> · مجسم يدوي مصغر بدرجات كريمية</a><br><sub>يحوّل عنصر الصورة إلى مجسم مصغر مصنوع يدوياً بدرجات كريمية، يستقر بهدوء وسط فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-202"><img src="./assets/roster/202.jpg" alt="XXD Panel 202 · رسم خطي هندسي بمحاور إنشائية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-202"><strong>202</strong> · رسم خطي هندسي بمحاور إنشائية</a><br><sub>يستخرج من الصورة بضعة خطوط إنشائية، ثم يعلّق عليها العنصر رسماً خطياً هندسياً بالرمادي المزرق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-203"><img src="./assets/roster/203.jpg" alt="XXD Panel 203 · بطاقة فنية بمشهد ذي طلاء كثيف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-203"><strong>203</strong> · بطاقة فنية بمشهد ذي طلاء كثيف</a><br><sub>يرسم الصورة مشهداً صغيراً بطلاء زيتي كثيف وسط فراغ واسع، كأنها بطاقة بريدية فنية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-204"><img src="./assets/roster/204.jpg" alt="XXD Panel 204 · مشهد ذاكرة ضوئية ناعم التركيز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-204"><strong>204</strong> · مشهد ذاكرة ضوئية ناعم التركيز</a><br><sub>يحوّل عنصر الصورة إلى بقعة صغيرة من ضوء ناعم التركيز وظل ضبابي، كذكرى خلّفها الضوء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-205"><img src="./assets/roster/205.jpg" alt="XXD Panel 205 · كولاج صور وخطوط بأشكال عضوية دافئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-205"><strong>205</strong> · كولاج صور وخطوط بأشكال عضوية دافئة</a><br><sub>يقتطع الصورة في شكل عضوي مستدير، ويضع فوقها خطوطاً يدوية رفيعة، مع درجات دافئة ولمسة من لون التيراكوتا.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-206"><img src="./assets/roster/206.jpg" alt="XXD Panel 206 · مشهد ورقي طبقي بألوان ناعمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-206"><strong>206</strong> · مشهد ورقي طبقي بألوان ناعمة</a><br><sub>يبني عنصر الصورة مشهداً صغيراً بنقش بارز خفيف من طبقات الورق، بألوان ورقية ناعمة وفراغ واسع.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-207"><img src="./assets/roster/207.jpg" alt="XXD Panel 207 · صفحة كولاج بوسائط مختلطة وأزرق فاتح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-207"><strong>207</strong> · صفحة كولاج بوسائط مختلطة وأزرق فاتح</a><br><sub>يحوّل الصورة إلى كولاج صغير في الوسط من صورة ورسم خطي، كصفحة مُدرجة في مجلة على أزرق فاتح وأبيض.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-208"><img src="./assets/roster/208.jpg" alt="XXD Panel 208 · تكوين تجريدي حداثي بالأزرق والوردي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-208"><strong>208</strong> · تكوين تجريدي حداثي بالأزرق والوردي</a><br><sub>يختزل الصورة في تكوين تجريدي حداثي صغير من كتل زرقاء ووردية وملامس خطية سوداء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-209"><img src="./assets/roster/209.jpg" alt="XXD Panel 209 · أرشيف صور ورقي بسيط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-209"><strong>209</strong> · أرشيف صور ورقي بسيط</a><br><sub>يصغّر الصورة إلى صورة صغيرة على صفحة ورقية مع تعليقات أرشيفية قليلة، كصفحة من كتاب صور محفوظ بعناية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-210"><img src="./assets/roster/210.jpg" alt="XXD Panel 210 · كولاج تصويري مفاهيمي خفيف وبارد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-210"><strong>210</strong> · كولاج تصويري مفاهيمي خفيف وبارد</a><br><sub>يصغّر عنصر الصورة إلى قطعة كولاج فوتوغرافي صغيرة، مع خطوط يدوية زرقاء باردة وفقاعات كلام صغيرة ورموز.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-211"><img src="./assets/roster/211.jpg" alt="XXD Panel 211 · مشهد هندسي بألوان مستمدة من المعنى" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-211"><strong>211</strong> · مشهد هندسي بألوان مستمدة من المعنى</a><br><sub>يختزل الصورة في رسم صغير من كتل لونية هندسية، تُختار ألوانه بحسب ماهية العنصر وخامته وموسمه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-212"><img src="./assets/roster/212.jpg" alt="XXD Panel 212 · دراسة شكل نحتية شبه أحادية اللون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-212"><strong>212</strong> · دراسة شكل نحتية شبه أحادية اللون</a><br><sub>يحوّل العنصر الرئيسي في الصورة إلى نموذج مفاهيمي أبيض صغير في مساحة فارغة واسعة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-213"><img src="./assets/roster/213.jpg" alt="XXD Panel 213 · رسم مفاهيمي بارد على ورق دافئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-213"><strong>213</strong> · رسم مفاهيمي بارد على ورق دافئ</a><br><sub>يكثّف مزاج الصورة وعلاقاتها في رسم خطي صغير بلون بارد واحد على ورق قديم دافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-214"><img src="./assets/roster/214.jpg" alt="XXD Panel 214 · رسم قصاصات خشن بألوان الأشياء الأصلية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-214"><strong>214</strong> · رسم قصاصات خشن بألوان الأشياء الأصلية</a><br><sub>يحوّل الصورة إلى رسم صغير من قصاصات ورق خشنة بألوانها الحقيقية على صفحة بيضاء واسعة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-215"><img src="./assets/roster/215.jpg" alt="XXD Panel 215 · رسم محوري رمادي بلمسة مغرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-215"><strong>215</strong> · رسم محوري رمادي بلمسة مغرة</a><br><sub>يرسم العنصر الرئيسي في الصورة مخططاً محورياً دقيقاً صغيراً بالأبيض والرمادي مع لمسة مغرة واحدة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-216"><img src="./assets/roster/216.jpg" alt="XXD Panel 216 · جزيرة مطبوعة صغيرة في فراغ واسع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-216"><strong>216</strong> · جزيرة مطبوعة صغيرة في فراغ واسع</a><br><sub>يضغط الصورة في كتلة مطبوعة صغيرة جداً بلون واحد على مساحة واسعة من ورق دافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-217"><img src="./assets/roster/217.jpg" alt="XXD Panel 217 · كولاج رقمي مشرق متعدد الوسائط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-217"><strong>217</strong> · كولاج رقمي مشرق متعدد الوسائط</a><br><sub>يقصّ العنصر الرئيسي من الصورة ويبني حوله كولاجاً مشرقاً بأسلوب المجلات من رسوم عفوية وقصاصات ورق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-218"><img src="./assets/roster/218.jpg" alt="XXD Panel 218 · رسوم كتاب مصور مبسطة من اللباد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-218"><strong>218</strong> · رسوم كتاب مصور مبسطة من اللباد</a><br><sub>يبسّط الصورة إلى مشهد صغير من كتاب مصوّر ثم يصنعه من لباد الإبرة اليدوي الناعم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-219"><img src="./assets/roster/219.jpg" alt="XXD Panel 219 · رسوم يوميات سفر بلمسات أقلام ملونة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-219"><strong>219</strong> · رسوم يوميات سفر بلمسات أقلام ملونة</a><br><sub>يحوّل الصورة إلى رسم سريع بالحبر الأسود في دفتر سفر مع لمسات قليلة بالأقلام الملونة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-220"><img src="./assets/roster/220.jpg" alt="XXD Panel 220 · رسوم عفوية صغيرة بخطوط مستديرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-220"><strong>220</strong> · رسوم عفوية صغيرة بخطوط مستديرة</a><br><sub>يحوّل الصورة إلى رسم عفوي لطيف بخطوط مستديرة حرّة وألوان موضوعة في أماكن قليلة فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-221"><img src="./assets/roster/221.jpg" alt="XXD Panel 221 · طبعة صينية جديدة بألوان موضعية وفراغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-221"><strong>221</strong> · طبعة صينية جديدة بألوان موضعية وفراغ</a><br><sub>يكثّف الصورة في طبعة صينية جديدة صغيرة كالختم بألوان موضعية، يحيط بها فراغ شرقي واسع.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-222"><img src="./assets/roster/222.jpg" alt="XXD Panel 222 · تركيب حروفي معماري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-222"><strong>222</strong> · تركيب حروفي معماري</a><br><sub>يحوّل العنصر الرئيسي في الصورة إلى معلم صغير ملوّن مبني من الحروف والكتل الهندسية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-223"><img src="./assets/roster/223.jpg" alt="XXD Panel 223 · أطلس منمنمات محفورة عتيق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-223"><strong>223</strong> · أطلس منمنمات محفورة عتيق</a><br><sub>يفكك الصورة إلى مجموعة من رسوم محفورة صغيرة منفصلة، كأنها صفحة من دليل علمي قديم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-224"><img src="./assets/roster/224.jpg" alt="XXD Panel 224 · إعادة تركيب من شظايا الخزف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-224"><strong>224</strong> · إعادة تركيب من شظايا الخزف</a><br><sub>يعيد بناء العنصر الرئيسي في الصورة من شظايا الخزف الصيني، مع الإبقاء على الفجوات والشقوق ومساحة بيضاء واسعة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-225"><img src="./assets/roster/225.jpg" alt="XXD Panel 225 · كولاج يدوي من أدوات المكتب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-225"><strong>225</strong> · كولاج يدوي من أدوات المكتب</a><br><sub>يعيد سرد الصورة صفحةً من يوميات بصرية مصنوعة من ورق الملاحظات والمشابك والشريط اللاصق وقصاصات الورق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-226"><img src="./assets/roster/226.jpg" alt="XXD Panel 226 · نقش بارز على كعكة مزيّنة بالسكر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-226"><strong>226</strong> · نقش بارز على كعكة مزيّنة بالسكر</a><br><sub>يحوّل العنصر الرئيسي ومشهده في الصورة إلى نقش بارز صغير مستدير غير لامع على كعكة مزيّنة بالسكر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-227"><img src="./assets/roster/227.jpg" alt="XXD Panel 227 · شارة مهمة مطرّزة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-227"><strong>227</strong> · شارة مهمة مطرّزة</a><br><sub>يكثّف الصورة في شارة مهمة واحدة مطرّزة آلياً بحافة ملفوفة وحروف بغرزة الساتان ورمز قصير.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-228"><img src="./assets/roster/228.jpg" alt="XXD Panel 228 · غرض ورقي من صنع فنان" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-228"><strong>228</strong> · غرض ورقي من صنع فنان</a><br><sub>يعيد صنع الصورة قطعةً ورقية يدوية كالتي تجدها في مكتبة مستقلة: قصّ ورق عفوي وبضعة ألوان موضعية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-229"><img src="./assets/roster/229.jpg" alt="XXD Panel 229 · منمنمة شعبية حديثة هادئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-229"><strong>229</strong> · منمنمة شعبية حديثة هادئة</a><br><sub>يكثّف روح الصورة في رسم شعبي حديث صغير مستدير الأشكال بألوان الباستيل، هادئ ومفعم بالحنين.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-230"><img src="./assets/roster/230.jpg" alt="XXD Panel 230 · خطوط أفقية كثيفة بلون واحد · عكس الشكل والأرضية · نشرة توعوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-230"><strong>230</strong> · خطوط أفقية كثيفة بلون واحد · عكس الشكل والأرضية · نشرة توعوية</a><br><sub>تترك الخطوط القصيرة الكثيفة المرسومة باليد العنصر الرئيسي صورةً ظليةً بيضاء ضخمةً، ولا يقف بجانبه إلا شخص صغير جداً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-231"><img src="./assets/roster/231.jpg" alt="XXD Panel 231 · رسم يدوي بروح السذاجة الجديدة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-231"><strong>231</strong> · رسم يدوي بروح السذاجة الجديدة</a><br><sub>يحوّل الصورة إلى رسم ملوّن صغير حرّ بخطوط مرتعشة وقلم تحديد وأقلام ملونة، مع فراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-232"><img src="./assets/roster/232.jpg" alt="XXD Panel 232 · مشهد شعبي حديث بطبقات أفقية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-232"><strong>232</strong> · مشهد شعبي حديث بطبقات أفقية</a><br><sub>يضغط الصورة في أشرطة أفقية هادئة من المكان، ولا يظهر الشخص إلا علامة ترقيم صغيرة جداً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-233"><img src="./assets/roster/233.jpg" alt="XXD Panel 233 · معلّقة جدارية من الغزل المعقود" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-233"><strong>233</strong> · معلّقة جدارية من الغزل المعقود</a><br><sub>يعيد صنع الصورة بضع قطع جدارية صغيرة زاهية من الغزل المعقود الحلقي، متناثرة على خلفية سادة فاتحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-234"><img src="./assets/roster/234.jpg" alt="XXD Panel 234 · صورة رئيسية تحريرية رقمية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-234"><strong>234</strong> · صورة رئيسية تحريرية رقمية</a><br><sub>يحوّل الصورة إلى صورة رئيسية شابة بروح التحرير الرقمي: ألوان مسطّحة ووحدات مستديرة الزوايا وخطوط رفيعة وفراغ واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-235"><img src="./assets/roster/235.jpg" alt="XXD Panel 235 · شارة طبخ بكسلية بلون النعناع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-235"><strong>235</strong> · شارة طبخ بكسلية بلون النعناع</a><br><sub>يحوّل الصورة إلى شارة طبخ بكسلية في حلم بلون النعناع: مركز واضح يتلاشى في الأبيض.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-236"><img src="./assets/roster/236.jpg" alt="XXD Panel 236 · رمز هندسي بالأبيض والأسود" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-236"><strong>236</strong> · رمز هندسي بالأبيض والأسود</a><br><sub>يضغط الصورة في رمز هندسي صغير جداً بالأبيض والأسود في وسط مساحة بيضاء متصلة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-237"><img src="./assets/roster/237.jpg" alt="XXD Panel 237 · كولاج ملصقات Y2K" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-237"><strong>237</strong> · كولاج ملصقات Y2K</a><br><sub>يقسّم العنصر الواحد إلى ملصقات بحواف بيضاء متناثرة على صفحة زين بنفسجية رمادية باهتة بروح نيو Y2K.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-238"><img src="./assets/roster/238.jpg" alt="XXD Panel 238 · منمنمة من كتاب مصوّر قوطي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-238"><strong>238</strong> · منمنمة من كتاب مصوّر قوطي</a><br><sub>يحوّل الصورة إلى هيئة صغيرة هشة داكنة قليلاً من كتاب مصوّر بالغواش، على ورق شبه فارغ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-239"><img src="./assets/roster/239.jpg" alt="XXD Panel 239 · ملصق بألوان موضعية وطباعة منزاحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-239"><strong>239</strong> · ملصق بألوان موضعية وطباعة منزاحة</a><br><sub>يحوّل الصورة إلى ملصق تجريبي مطبوع بألوان موضعية: الحرف صورة، ونقاط شبكية، وانزياح، وورق دافئ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-240"><img src="./assets/roster/240.jpg" alt="XXD Panel 240 · يوميات بصرية بأقلام الشمع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-240"><strong>240</strong> · يوميات بصرية بأقلام الشمع</a><br><sub>يحوّل الصورة إلى صفحة غير مكتملة من يوميات بأقلام الشمع: عنصر صغير وألوان ترابية دافئة وورق فارغ كثير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-241"><img src="./assets/roster/241.jpg" alt="XXD Panel 241 · دراسة عيّنة شعرية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-241"><strong>241</strong> · دراسة عيّنة شعرية</a><br><sub>يجعل العنصر صفحة عيّنة شعرية: جزء منه صورة دقيقة بالأبيض والأسود، والجزء الناقص خط هش مرسوم في الأبيض المفتوح.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-242"><img src="./assets/roster/242.jpg" alt="XXD Panel 242 · رسم التميمة الساذجة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-242"><strong>242</strong> · رسم التميمة الساذجة</a><br><sub>يحوّل شيئاً عادياً في صورتك إلى تميمة ساذجة في وسط اللوحة: ظلّ ملوّن بألوان الحلوى على أرضية داكنة مطفأة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-243"><img src="./assets/roster/243.jpg" alt="XXD Panel 243 · مخطوطة القلم الأزرق على الورق المسطّر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-243"><strong>243</strong> · مخطوطة القلم الأزرق على الورق المسطّر</a><br><sub>يرسم صورتك صفحةً بقلم حبر جاف أزرق على ورق دفتر مسطّر، بتظليل كثيف ومتفرق ومراحل رسم ظاهرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-244"><img src="./assets/roster/244.jpg" alt="XXD Panel 244 · دفتر القلم المتوقف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-244"><strong>244</strong> · دفتر القلم المتوقف</a><br><sub>يحوّل صورتك إلى خطّ سريع في دفتر خاص: عنصر صغير وحبر متقطع ولمسات قليلة من ألوان مائية رقيقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-245"><img src="./assets/roster/245.jpg" alt="XXD Panel 245 · فراغ الذاكرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-245"><strong>245</strong> · فراغ الذاكرة</a><br><sub>يحوّل صورتك إلى صفحة هادئة من الذاكرة: عنصر صغير مستدير مبسّط وسط مساحة واسعة من الورق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-246"><img src="./assets/roster/246.jpg" alt="XXD Panel 246 · كولاج البنائية الجديدة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-246"><strong>246</strong> · كولاج البنائية الجديدة</a><br><sub>يحوّل عنصراً واحداً من صورتك إلى ملصق مفاهيمي من كتل لونية هندسية وخطوط بنائية وفراغ أبيض واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-247"><img src="./assets/roster/247.jpg" alt="XXD Panel 247 · كتاب الحكايات الناعم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-247"><strong>247</strong> · كتاب الحكايات الناعم</a><br><sub>يحوّل صورة واحدة من لقطتك إلى مشهد صغير من كتاب أطفال بالأقلام الملوّنة والألوان المائية وسط فراغ أبيض واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-248"><img src="./assets/roster/248.jpg" alt="XXD Panel 248 · دفتر رحلات قديم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-248"><strong>248</strong> · دفتر رحلات قديم</a><br><sub>لا يرسم كل ما في صورتك بل الانطباع الذي تتركه: صفحة من دفتر رحلات بحبر خفيف وألوان مائية فاتحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-249"><img src="./assets/roster/249.jpg" alt="XXD Panel 249 · بكسل الأجواء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-249"><strong>249</strong> · بكسل الأجواء</a><br><sub>يضغط لحظة من صورتك في مربع هادئ من عالم ألعاب قديم: دقة منخفضة وكتل لونية ناعمة ومساحات مفتوحة واسعة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-250"><img src="./assets/roster/250.jpg" alt="XXD Panel 250 · قصيدة الهندسة المعمارية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-250"><strong>250</strong> · قصيدة الهندسة المعمارية</a><br><sub>يحوّل المشهد في صورتك إلى خطوط معمارية مجرّدة ومساحات لونية هندسية وفراغ هادئ.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>251–300</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-251"><img src="./assets/roster/251.jpg" alt="XXD Panel 251 · أرشيف الحياة البكسلي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-251"><strong>251</strong> · أرشيف الحياة البكسلي</a><br><sub>يضغط عنصر صورتك في رمز حياة بكسلي على شبكة، كعيّنة طبيعية حفظتها حضارة من المستقبل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-252"><img src="./assets/roster/252.jpg" alt="XXD Panel 252 · ملصق السكينة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-252"><strong>252</strong> · ملصق السكينة</a><br><sub>يحوّل عنصر صورتك إلى ملصق صغير مستدير ناعم لدفتر اليوميات، وسط فراغ أبيض هادئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-253"><img src="./assets/roster/253.jpg" alt="XXD Panel 253 · المفتاح المسطّح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-253"><strong>253</strong> · المفتاح المسطّح</a><br><sub>يختصر موضوع صورتك في رمز مسطّح واحد من ألوان صافية، كمفتاح بصري يحمل حكاية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-254"><img src="./assets/roster/254.jpg" alt="XXD Panel 254 · الأرشيف الهندسي الشرقي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-254"><strong>254</strong> · الأرشيف الهندسي الشرقي</a><br><sub>يفكّك عنصر صورتك إلى شرائح هندسية شفافة تطفو في فراغ شاسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-255"><img src="./assets/roster/255.jpg" alt="XXD Panel 255 · طابع تذكار السفر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-255"><strong>255</strong> · طابع تذكار السفر</a><br><sub>يحفظ لحظة من صورتك داخل طابع صغير لتذكار سفر، يحيط به فراغ واسع من الورق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-256"><img src="./assets/roster/256.jpg" alt="XXD Panel 256 · الفن الشعبي الفطري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-256"><strong>256</strong> · الفن الشعبي الفطري</a><br><sub>يحوّل صورتك إلى لوحة شعبية فطرية صغيرة في الوسط: عنصر واحد وشعور واحد ولمسة من ورق الذهب.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-257"><img src="./assets/roster/257.jpg" alt="XXD Panel 257 · الخط الواحد الصامت" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-257"><strong>257</strong> · الخط الواحد الصامت</a><br><sub>يختزل عنصر صورتك في خط واحد رفيع جداً غير منتظم قليلاً، يطفو في فراغ أبيض واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-258"><img src="./assets/roster/258.jpg" alt="XXD Panel 258 · حلم الكريمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-258"><strong>258</strong> · حلم الكريمة</a><br><sub>يعيد تشكيل عنصر صورتك منحوتةً صغيرة جداً ناعمة كالكريمة، تطفو في فضاء مفتوح بلون الكريم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-259"><img src="./assets/roster/259.jpg" alt="XXD Panel 259 · مخطوطة شعرية كلاسيكية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-259"><strong>259</strong> · مخطوطة شعرية كلاسيكية</a><br><sub>يرسم عنصر صورتك صفحةً من مخطوطة شعرية كلاسيكية بحبر غير متقن، كأن فناناً أعاد رسمها من الذاكرة بعد سنوات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-260"><img src="./assets/roster/260.jpg" alt="XXD Panel 260 · ذاكرة هندسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-260"><strong>260</strong> · ذاكرة هندسية</a><br><sub>يحوّل صورتك إلى خريطة ذاكرة من رموز هندسية، بعنصر صغير وفراغ أبيض واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-261"><img src="./assets/roster/261.jpg" alt="XXD Panel 261 · ذاكرة الطباشير الشمعي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-261"><strong>261</strong> · ذاكرة الطباشير الشمعي</a><br><sub>لا يرسم المكان نفسه بل الإحساس الذي تركه: ذكرى صغيرة بالأقلام الملوّنة والباستيل الشمعي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-262"><img src="./assets/roster/262.jpg" alt="XXD Panel 262 · أثر الفيلم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-262"><strong>262</strong> · أثر الفيلم</a><br><sub>يحفظ عنصر صورتك لقطةً باهتة من فيلم قديم، تطفو بهدوء في فراغ أبيض واسع.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-263"><img src="./assets/roster/263.jpg" alt="XXD Panel 263 · الختم التذكاري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-263"><strong>263</strong> · الختم التذكاري</a><br><sub>يضغط عنصر صورتك في ختم تذكاري صغير، كتذكار ثقافي محفوظ بعناية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-264"><img src="./assets/roster/264.jpg" alt="XXD Panel 264 · مسحات ألوان شمع مائلة · رسم سريع غير مكتمل · دفتر خربشات خاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-264"><strong>264</strong> · مسحات ألوان شمع مائلة · رسم سريع غير مكتمل · دفتر خربشات خاص</a><br><sub>يحوّل الصورة إلى رسم خطي فطري على صفحة من دفتر خربشات خاص: غير مكتمل، لكنه يفيض بالمشاعر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-265"><img src="./assets/roster/265.jpg" alt="XXD Panel 265 · الشعار النباتي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-265"><strong>265</strong> · الشعار النباتي</a><br><sub>يحوّل عنصر صورتك إلى شعار صغير تحتضنه الزهور والأوراق، كعلامة شخصية محفوظة منذ سنوات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-266"><img src="./assets/roster/266.jpg" alt="XXD Panel 266 · العلامة الرمزية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-266"><strong>266</strong> · العلامة الرمزية</a><br><sub>يستخلص من عنصر صورتك رمزاً بسيطاً صغيراً، كعلامة مؤسسة ثقافية أو علامة تجارية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-267"><img src="./assets/roster/267.jpg" alt="XXD Panel 267 · الشارة القماشية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-267"><strong>267</strong> · الشارة القماشية</a><br><sub>يصنع من عنصر صورتك شارة قماشية صغيرة: قماش الجينز، غرز الخياطة، الرقع، وحافة منسّلة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-268"><img src="./assets/roster/268.jpg" alt="XXD Panel 268 · الرمز الهادئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-268"><strong>268</strong> · الرمز الهادئ</a><br><sub>يضغط عنصر صورتك في علامة صغيرة جداً هادئة، كختم في مجموعة مقتنيات خاصة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-269"><img src="./assets/roster/269.jpg" alt="XXD Panel 269 · دفتر التجارب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-269"><strong>269</strong> · دفتر التجارب</a><br><sub>يحوّل عنصر صورتك إلى رمز مفاهيمي صغير في دفتر مختبر: خط حبر ونقاط هافتون وكتل لونية قليلة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-270"><img src="./assets/roster/270.jpg" alt="XXD Panel 270 · الطوطم الشرقي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-270"><strong>270</strong> · الطوطم الشرقي</a><br><sub>يستخلص من عنصر صورتك طوطماً صغيراً كالختم الشرقي، صغيراً مهيباً وسط فراغ أبيض واسع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-271"><img src="./assets/roster/271.jpg" alt="XXD Panel 271 · الشعار الخاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-271"><strong>271</strong> · الشعار الخاص</a><br><sub>يحوّل عنصر صورتك إلى شعار شخصي صغير بروح الطباعة الشعبية: خط خارجي واحد وبضعة ألوان خاصة وحبر على ورق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-272"><img src="./assets/roster/272.jpg" alt="XXD Panel 272 · الروح أحادية اللون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-272"><strong>272</strong> · الروح أحادية اللون</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى شخصية صغيرة مرسومة باليد بالأبيض والأسود، فيها شيء من المزاج والطبع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-273"><img src="./assets/roster/273.jpg" alt="XXD Panel 273 · شعار الآرت نوفو" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-273"><strong>273</strong> · شعار الآرت نوفو</a><br><sub>يختصر العنصر الرئيسي في صورتك في شعار بخطوط رفيعة على طراز الآرت نوفو، بلون واحد بارز فقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-274"><img src="./assets/roster/274.jpg" alt="XXD Panel 274 · طباشير الليل الملوّن" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-274"><strong>274</strong> · طباشير الليل الملوّن</a><br><sub>يرسم العنصر الرئيسي في صورتك علامةً صغيرة بخطوط طباشير ملوّنة كأنها تتوهج على ورق أسود.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-275"><img src="./assets/roster/275.jpg" alt="XXD Panel 275 · الشارة الساذجة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-275"><strong>275</strong> · الشارة الساذجة</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى شارة صغيرة مصنوعة باليد، مستديرة وفيها شيء من الخرق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-276"><img src="./assets/roster/276.jpg" alt="XXD Panel 276 · أرشيف المكان" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-276"><strong>276</strong> · أرشيف المكان</a><br><sub>يفكك البنية في صورتك ويرصّها في دراسة مكانية غير مكتملة بخطوط رفيعة جداً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-277"><img src="./assets/roster/277.jpg" alt="XXD Panel 277 · العلامة الهندسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-277"><strong>277</strong> · العلامة الهندسية</a><br><sub>يختصر العنصر الرئيسي في صورتك في رمز حداثي صغير مبني من ظلال هندسية وألوان مسطحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-278"><img src="./assets/roster/278.jpg" alt="XXD Panel 278 · الظل الثقافي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-278"><strong>278</strong> · الظل الثقافي</a><br><sub>يقصّ العنصر الرئيسي في صورتك ختماً صغيراً من بقع لونية هندسية كقصاصات الورق، بطابع الطباعة الحريرية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-279"><img src="./assets/roster/279.jpg" alt="XXD Panel 279 · جينات النظام" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-279"><strong>279</strong> · جينات النظام</a><br><sub>يضغط العنصر الرئيسي في صورتك في علامة مجرّدة ما بعد رقمية من وحدات هندسية وخطوط رفيعة ورقم صغير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-280"><img src="./assets/roster/280.jpg" alt="XXD Panel 280 · عيّنة البكسل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-280"><strong>280</strong> · عيّنة البكسل</a><br><sub>يختصر العنصر الرئيسي في صورتك في شارة بكسل صغيرة منخفضة الدقة على صفحة أرشيف، بلون إشارة واحد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-281"><img src="./assets/roster/281.jpg" alt="XXD Panel 281 · الرسم التصويري الحي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-281"><strong>281</strong> · الرسم التصويري الحي</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى رمز تصويري صغير مسطح داكن، جامد الملامح لكن فيه لمحة حياة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-282"><img src="./assets/roster/282.jpg" alt="XXD Panel 282 · العضوي بتركيز ناعم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-282"><strong>282</strong> · العضوي بتركيز ناعم</a><br><sub>يليّن العنصر الرئيسي في صورتك ليصير علامة مجرّدة صغيرة من طبقات شفافة وألوان باستيل حليبية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-283"><img src="./assets/roster/283.jpg" alt="XXD Panel 283 · شارة العصر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-283"><strong>283</strong> · شارة العصر</a><br><sub>يصدر العنصر الرئيسي في صورتك شارةً تبدو كأن مؤسسة من عصر الفضاء أصدرتها رسمياً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-284"><img src="./assets/roster/284.jpg" alt="XXD Panel 284 · شعار الحضارة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-284"><strong>284</strong> · شعار الحضارة</a><br><sub>يضع العنصر الرئيسي في صورتك داخل إطار هندسي ويطبعه نُصباً مصغّراً بألوان باردة ودافئة متصادمة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-285"><img src="./assets/roster/285.jpg" alt="XXD Panel 285 · الوسام العلمي التذكاري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-285"><strong>285</strong> · الوسام العلمي التذكاري</a><br><sub>يطبع العنصر الرئيسي في صورتك وساماً تذكارياً يشبه الطابع، بخط خارجي عريض وحبر منقّط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-286"><img src="./assets/roster/286.jpg" alt="XXD Panel 286 · طوطم الباستيل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-286"><strong>286</strong> · طوطم الباستيل</a><br><sub>يحوّل أجدر صورة بالبقاء في لقطتك إلى طوطم صغير بألوان الباستيل، خفيف وفيه شيء من الغرابة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-287"><img src="./assets/roster/287.jpg" alt="XXD Panel 287 · ملاحظة صغيرة على الورق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-287"><strong>287</strong> · ملاحظة صغيرة على الورق</a><br><sub>يترك العنصر الرئيسي في صورتك كائناً صغيراً جداً مرسوماً باليد على صفحة واسعة فارغة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-288"><img src="./assets/roster/288.jpg" alt="XXD Panel 288 · شعار المخطوطة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-288"><strong>288</strong> · شعار المخطوطة</a><br><sub>يختصر العنصر الرئيسي في صورتك في شعار بحثي صغير بخطوط محفورة رفيعة على ألوان الرق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-289"><img src="./assets/roster/289.jpg" alt="XXD Panel 289 · علامة الفن الشعبي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-289"><strong>289</strong> · علامة الفن الشعبي</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى رمز شعبي ساذج صغير كأنه مطبوع باليد، مع تكبير سمته الأبرز.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-290"><img src="./assets/roster/290.jpg" alt="XXD Panel 290 · رمز الكتاب المصوّر القديم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-290"><strong>290</strong> · رمز الكتاب المصوّر القديم</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى رمز شعبي صغير من كتاب مصوّر قديم، بخطوط مرتعشة وألوان باهتة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-291"><img src="./assets/roster/291.jpg" alt="XXD Panel 291 · الطوطم الحنون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-291"><strong>291</strong> · الطوطم الحنون</a><br><sub>يختصر العنصر الرئيسي في صورتك في طوطم صغير مستدير ناعم، كعلامة شخصية من حكاية خرافية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-292"><img src="./assets/roster/292.jpg" alt="XXD Panel 292 · روح دفتر اليوميات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-292"><strong>292</strong> · روح دفتر اليوميات</a><br><sub>يترك العنصر الرئيسي في صورتك أيقونة عاطفية صغيرة تبدو كأنها رُسمت بسرعة من الذاكرة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-293"><img src="./assets/roster/293.jpg" alt="XXD Panel 293 · الختم الشعري الصغير" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-293"><strong>293</strong> · الختم الشعري الصغير</a><br><sub>يطبع العنصر الرئيسي في صورتك ختماً شعرياً صغيراً على ورق قديم، فيه شيء من الخرق وتعبير ضئيل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-294"><img src="./assets/roster/294.jpg" alt="XXD Panel 294 · الرمز الخاص الضئيل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-294"><strong>294</strong> · الرمز الخاص الضئيل</a><br><sub>لا يُبقي من صورتك إلا رمزاً خاصاً ضئيلاً بالأبيض والأسود، على صفحة يكاد الفراغ يملؤها كلها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-295"><img src="./assets/roster/295.jpg" alt="XXD Panel 295 · الرمز الدافئ الأخرق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-295"><strong>295</strong> · الرمز الدافئ الأخرق</a><br><sub>يختصر العنصر الرئيسي في صورتك في رمز خاص مستدير مختل التوازن قليلاً، دافئ وفيه شيء من الخرق.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-296"><img src="./assets/roster/296.jpg" alt="XXD Panel 296 · أثر الإيماءة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-296"><strong>296</strong> · أثر الإيماءة</a><br><sub>يترك العنصر الرئيسي في صورتك أثراً واحداً من الفحم أو الحبر فيه سرعة واتجاه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-297"><img src="./assets/roster/297.jpg" alt="XXD Panel 297 · آثار فحم متقطعة · الإغلاق الجشطلتي · بطاقة مرفقة بالقطعة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-297"><strong>297</strong> · آثار فحم متقطعة · الإغلاق الجشطلتي · بطاقة مرفقة بالقطعة</a><br><sub>يختزل موضوع الصورة إلى شفرة بصرية بخطوط خارجية متقطعة، يكملها المشاهد بنفسه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-298"><img src="./assets/roster/298.jpg" alt="XXD Panel 298 · علامة الفحم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-298"><strong>298</strong> · علامة الفحم</a><br><sub>يختصر العنصر الرئيسي في صورتك في علامة صغيرة شبه مجرّدة تركها الفحم والغرافيت والحبر.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-299"><img src="./assets/roster/299.jpg" alt="XXD Panel 299 · بقايا النسخ الضوئي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-299"><strong>299</strong> · بقايا النسخ الضوئي</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى أثر بالأبيض والأسود كأنه نُسخ مرات كثيرة فلا يُستعاد كاملاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-300"><img src="./assets/roster/300.jpg" alt="XXD Panel 300 · الختم الثنائي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-300"><strong>300</strong> · الختم الثنائي</a><br><sub>لا يستعمل إلا الأسود الخالص والأبيض الخالص ليقتطع العنصر الرئيسي من الفراغ ختماً صغيراً يتلاشى.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>301–350</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-301"><img src="./assets/roster/301.jpg" alt="XXD Panel 301 · الأثر الرقمي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-301"><strong>301</strong> · الأثر الرقمي</a><br><sub>يحوّل أقوى سمة في صورتك إلى طوطم رقمي مجهول بالأبيض والأسود، كأنه بقي على حاسوب قديم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-302"><img src="./assets/roster/302.jpg" alt="XXD Panel 302 · شعار شعبي جديد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-302"><strong>302</strong> · شعار شعبي جديد</a><br><sub>يحتفظ بصورتك ويختصر عنصرها الرئيسي في شعار يدوي صغير دافئ فيه شيء من الطرافة الساذجة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-303"><img src="./assets/roster/303.jpg" alt="XXD Panel 303 · رمز هندسي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-303"><strong>303</strong> · رمز هندسي</a><br><sub>يحتفظ بصورتك ويجرّد عنصرها في علامة هندسية تقف بذاتها حتى من دون الصورة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-304"><img src="./assets/roster/304.jpg" alt="XXD Panel 304 · طوطم بنائي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-304"><strong>304</strong> · طوطم بنائي</a><br><sub>يحتفظ بصورتك ويكثّف روح عنصرها في طوطم مجرّد يتجاذب فيه العضوي والهندسي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-305"><img src="./assets/roster/305.jpg" alt="XXD Panel 305 · طوطم الورق المقصوص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-305"><strong>305</strong> · طوطم الورق المقصوص</a><br><sub>يحتفظ بصورتك ويقصّ عنصرها في رمز شعبي مطبوع بالشاشة الحريرية يبقى مقروءاً حتى بحجم صغير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-306"><img src="./assets/roster/306.jpg" alt="XXD Panel 306 · صورة ظلية شعبية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-306"><strong>306</strong> · صورة ظلية شعبية</a><br><sub>يحتفظ بصورتك ولا يترك على صفحة فارغة واسعة إلا صورة ظلية شعبية صغيرة جداً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-307"><img src="./assets/roster/307.jpg" alt="XXD Panel 307 · مذكرة منزلية صغيرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-307"><strong>307</strong> · مذكرة منزلية صغيرة</a><br><sub>يحتفظ بصورتك ويحوّل لحظة عالقة في الذاكرة إلى رمز منزلي صغير دافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-308"><img src="./assets/roster/308.jpg" alt="XXD Panel 308 · شارة الورق المقصوص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-308"><strong>308</strong> · شارة الورق المقصوص</a><br><sub>يحتفظ بصورتك ويقصّ عنصرها في شارة ورقية ثقافية كأنها تذكار من مكان بعينه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-309"><img src="./assets/roster/309.jpg" alt="XXD Panel 309 · شارة بلمسة مضافة · تورية بصرية · ختم قاع وعاء خزفي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-309"><strong>309</strong> · شارة بلمسة مضافة · تورية بصرية · ختم قاع وعاء خزفي</a><br><sub>يحتفظ بالصورة الأصلية ويختزل موضوعها في شارة صغيرة لا يُعدَّل فيها إلا موضع واحد، فلا يظهر معنى جديد إلا عند النظرة الثانية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-310"><img src="./assets/roster/310.jpg" alt="XXD Panel 310 · حقل الروح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-310"><strong>310</strong> · حقل الروح</a><br><sub>يحتفظ بصورتك ويلفّ نقطة مضيئة صغيرة جداً بشكل عضوي كبير ليُظهر الإحساس الكامن وراءها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-311"><img src="./assets/roster/311.jpg" alt="XXD Panel 311 · رمز تصويري من كتاب قديم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-311"><strong>311</strong> · رمز تصويري من كتاب قديم</a><br><sub>يحتفظ بصورتك ويختصر عنصرها في رمز تصويري صغير كأنه نقش من كتاب قديم أو ختم يدوي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-312"><img src="./assets/roster/312.jpg" alt="XXD Panel 312 · ذاكرة كتاب الأطفال" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-312"><strong>312</strong> · ذاكرة كتاب الأطفال</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى ختم ذكرى هادئ يطفو كما في كتاب أطفال قديم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-313"><img src="./assets/roster/313.jpg" alt="XXD Panel 313 · ختم المذكرات الخاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-313"><strong>313</strong> · ختم المذكرات الخاص</a><br><sub>يحتفظ بصورتك ويترك عنصرها رمزاً شخصياً كأنه رُسم مرات كثيرة في دفتر خاص.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-314"><img src="./assets/roster/314.jpg" alt="XXD Panel 314 · ختم ذكريات الطفولة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-314"><strong>314</strong> · ختم ذكريات الطفولة</a><br><sub>يحتفظ بصورتك ويترك عنصرها علامة ذكرى صغيرة كأنها من كتاب مصوّر قديم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-315"><img src="./assets/roster/315.jpg" alt="XXD Panel 315 · علامة هوية شعبية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-315"><strong>315</strong> · علامة هوية شعبية</a><br><sub>يحتفظ بصورتك ويحوّل خطاً خارجياً أو وضعية أو جزءاً واحداً إلى علامة هوية شعبية بالورق المقصوص والشاشة الحريرية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-316"><img src="./assets/roster/316.jpg" alt="XXD Panel 316 · منحوتة صغيرة ملموسة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-316"><strong>316</strong> · منحوتة صغيرة ملموسة</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى منحوتة صغيرة للاقتناء تبدو مصنوعة يدوياً من اللبّاد أو الصلصال الطري.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-317"><img src="./assets/roster/317.jpg" alt="XXD Panel 317 · طوطم مستدير ساذج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-317"><strong>317</strong> · طوطم مستدير ساذج</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى طوطم شعبي صغير مستدير وأخرق قليلاً كأنه استُعمل طويلاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-318"><img src="./assets/roster/318.jpg" alt="XXD Panel 318 · أثر الحياة اليومية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-318"><strong>318</strong> · أثر الحياة اليومية</a><br><sub>يحتفظ بصورتك ويحوّل روح الحياة اليومية فيها إلى علامة صغيرة دافئة بأسلوب الكتب المصوّرة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-319"><img src="./assets/roster/319.jpg" alt="XXD Panel 319 · علامة شعرية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-319"><strong>319</strong> · علامة شعرية</a><br><sub>يحتفظ بصورتك ويترك على ورق أبيض رمزاً شعرياً صغيراً واحداً مع معنى ثانٍ خفيف.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-320"><img src="./assets/roster/320.jpg" alt="XXD Panel 320 · صورة ظلية بشخصية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-320"><strong>320</strong> · صورة ظلية بشخصية</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى علامة شخصية صغيرة تبدأ من الصورة الظلية ويجوز أن ينقطع خطها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-321"><img src="./assets/roster/321.jpg" alt="XXD Panel 321 · ختم قديم بكتل الحبر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-321"><strong>321</strong> · ختم قديم بكتل الحبر</a><br><sub>يحتفظ بصورتك ويطبع عنصرها بالحبر كلوحة صغيرة من دليل نباتي قديم أو موسوعة شعبية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-322"><img src="./assets/roster/322.jpg" alt="XXD Panel 322 · تكوين هندسي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-322"><strong>322</strong> · تكوين هندسي</a><br><sub>يحتفظ بصورتك ويعيد بناء عنصرها رمزاً هندسياً بأسلوب منتصف القرن، يقف شكلاً أولاً ثم يُعرف أصله.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-323"><img src="./assets/roster/323.jpg" alt="XXD Panel 323 · شعار الخط الأبيض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-323"><strong>323</strong> · شعار الخط الأبيض</a><br><sub>يحتفظ بصورتك ويرسم عنصرها بخط أبيض واحد على خلفية ذات ملمس، كلافتة متجر صغير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-324"><img src="./assets/roster/324.jpg" alt="XXD Panel 324 · صورة وجدانية لشيء صغير" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-324"><strong>324</strong> · صورة وجدانية لشيء صغير</a><br><sub>يحتفظ بصورتك ويطوي إحساساً كبيراً في شيء صغير جداً يشبه التميمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-325"><img src="./assets/roster/325.jpg" alt="XXD Panel 325 · ختم الأسطورة الشخصية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-325"><strong>325</strong> · ختم الأسطورة الشخصية</a><br><sub>يحتفظ بصورتك ويختم عنصرها طوطماً لأسطورة شخصية يحمل إحساساً بالزمن.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-326"><img src="./assets/roster/326.jpg" alt="XXD Panel 326 · طوطم خام" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-326"><strong>326</strong> · طوطم خام</a><br><sub>يحتفظ بصورتك ويعلّق في الفراغ طوطماً خاماً مقتصداً مرسوماً بالفرشاة الجافة والطباشير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-327"><img src="./assets/roster/327.jpg" alt="XXD Panel 327 · أثر من مجلة أطفال" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-327"><strong>327</strong> · أثر من مجلة أطفال</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى علامة مطبوعة صغيرة تبدو مقصوصة من مجلة أطفال قديمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-328"><img src="./assets/roster/328.jpg" alt="XXD Panel 328 · شارة ملصق قديمة الطراز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-328"><strong>328</strong> · شارة ملصق قديمة الطراز</a><br><sub>يحتفظ بصورتك ويحوّل عنصرها إلى شارة بطابع المجلات المستقلة القديمة تشبه ملصقاً مقصوصاً على شكله.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-329"><img src="./assets/roster/329.jpg" alt="XXD Panel 329 · خط رفيع مسترخٍ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-329"><strong>329</strong> · خط رفيع مسترخٍ</a><br><sub>يحتفظ بصورتك ويرسم أيقونة صغيرة هادئة مسترخية بخط رفيع يتمايل برفق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-330"><img src="./assets/roster/330.jpg" alt="XXD Panel 330 · تذكار خاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-330"><strong>330</strong> · تذكار خاص</a><br><sub>يحتفظ بصورتك ويترك في زاوية دفتر يوميات علامة صغيرة خاصة كأنها تخص شخصاً واحداً.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-331"><img src="./assets/roster/331.jpg" alt="XXD Panel 331 · إطار كتاب الحكايات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-331"><strong>331</strong> · إطار كتاب الحكايات</a><br><sub>يحتفظ بصورتك ويعيد روايتها صفحةً من كتاب حكايات قديم تروي حوافها القصة ويبقى وسطها هادئاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-332"><img src="./assets/roster/332.jpg" alt="XXD Panel 332 · شعار أثر الحكاية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-332"><strong>332</strong> · شعار أثر الحكاية</a><br><sub>يختزل العنصر الرئيسي في صورتك إلى علامة صغيرة تبدو كأنها بقيت من كتاب حكايات قديم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-333"><img src="./assets/roster/333.jpg" alt="XXD Panel 333 · أثر التقنية المقدّسة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-333"><strong>333</strong> · أثر التقنية المقدّسة</a><br><sub>يختزل العنصر الرئيسي في صورتك إلى ختم صغير بارز من الدوائر الإلكترونية كأنه من بقايا حضارة مفقودة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-334"><img src="./assets/roster/334.jpg" alt="XXD Panel 334 · ختم الكتاب الأسطوري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-334"><strong>334</strong> · ختم الكتاب الأسطوري</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى ختم كتاب أسطوري: رمز واحد في الوسط تحيط به زخارف من الطراز نفسه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-335"><img src="./assets/roster/335.jpg" alt="XXD Panel 335 · الختم السرّي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-335"><strong>335</strong> · الختم السرّي</a><br><sub>يقصّ العنصر الرئيسي في صورتك إلى شارة شارع من ثقافة الهامش تبقى مقروءة حتى بحجم صغير جداً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-336"><img src="./assets/roster/336.jpg" alt="XXD Panel 336 · الختم الروحي المحوري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-336"><strong>336</strong> · الختم الروحي المحوري</a><br><sub>يقطّر صورتك في ختم صغير هادئ وغامض يقوم على محور مركزي من أطر متداخلة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-337"><img src="./assets/roster/337.jpg" alt="XXD Panel 337 · شظية البكسل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-337"><strong>337</strong> · شظية البكسل</a><br><sub>يضغط العنصر الرئيسي في صورتك إلى شظية بكسل منخفضة الدقة، مؤطّرة كعيّنة استُخرجت من الإنترنت القديم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-338"><img src="./assets/roster/338.jpg" alt="XXD Panel 338 · شارة الأثر الشبكي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-338"><strong>338</strong> · شارة الأثر الشبكي</a><br><sub>يضغط العنصر الرئيسي في صورتك إلى شارة شبكية: ظلّ قوي، ومعلومات قليلة، ونقطة شاذة واحدة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-339"><img src="./assets/roster/339.jpg" alt="XXD Panel 339 · أثر المستقبل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-339"><strong>339</strong> · أثر المستقبل</a><br><sub>يستخلص روح صورتك في ميدالية صغيرة بنقش بارز خفيف من المستقبل، أبلاها الزمن.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-340"><img src="./assets/roster/340.jpg" alt="XXD Panel 340 · التفرّد البصري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-340"><strong>340</strong> · التفرّد البصري</a><br><sub>يختزل صورتك في علامة سوداء وبيضاء صغيرة جداً وسط مساحة تكاد تكون فارغة كلها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-341"><img src="./assets/roster/341.jpg" alt="XXD Panel 341 · العالم الثاني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-341"><strong>341</strong> · العالم الثاني</a><br><sub>يترك أذكى مدخل في صورتك يعبر خط المنتصف ويواصل الحدوث على الورق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-342"><img src="./assets/roster/342.jpg" alt="XXD Panel 342 · صدى الثقوب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-342"><strong>342</strong> · صدى الثقوب</a><br><sub>يثقب صورتك بقالب واحد متكرر، ثم يجمع القطع المنتزعة من جديد على مساحة لونية هادئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-343"><img src="./assets/roster/343.jpg" alt="XXD Panel 343 · بطاقة البكسل العائمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-343"><strong>343</strong> · بطاقة البكسل العائمة</a><br><sub>يحوّل العنصر الرئيسي في صورتك إلى لوحة بكسل صغيرة بألوان باستيل تطفو في الوسط، مع ظلّ ناعم أسفلها إلى اليمين.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-344"><img src="./assets/roster/344.jpg" alt="XXD Panel 344 · قاعدة المجسّم المصغّر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-344"><strong>344</strong> · قاعدة المجسّم المصغّر</a><br><sub>يقتطع العنصر الرئيسي في صورتك مع رقعة من أرضه ويصنع منه مجسّماً مصغّراً على قاعدة مستديرة الزوايا.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-345"><img src="./assets/roster/345.jpg" alt="XXD Panel 345 · ظلال على أرضية داكنة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-345"><strong>345</strong> · ظلال على أرضية داكنة</a><br><sub>يضغط العنصر الرئيسي في صورتك وبضعة أشياء قربه في ظلال مسطّحة تتجمّع على أرضية داكنة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-346"><img src="./assets/roster/346.jpg" alt="XXD Panel 346 · غلاف الزجاج المضلّع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-346"><strong>346</strong> · غلاف الزجاج المضلّع</a><br><sub>يقرّب العنصر الرئيسي في صورتك إلى لقطة تملأ الإطار، كغلاف مجلة مصوَّر من خلف زجاج مضلّع دقيق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-347"><img src="./assets/roster/347.jpg" alt="XXD Panel 347 · الشخصية الصغيرة المتنكّرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-347"><strong>347</strong> · الشخصية الصغيرة المتنكّرة</a><br><sub>يوقف العنصر الرئيسي في صورتك منتصباً بزيّ صغير، كشخصية من كتاب مصوّر تستعد للرحيل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-348"><img src="./assets/roster/348.jpg" alt="XXD Panel 348 · تنقيط الدليل الطبيعي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-348"><strong>348</strong> · تنقيط الدليل الطبيعي</a><br><sub>يُدخل العنصر الرئيسي في صورتك إلى دليل قديم في التاريخ الطبيعي، مرسوماً نقطةً نقطة بحبر واحد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-349"><img src="./assets/roster/349.jpg" alt="XXD Panel 349 · جزيرة المربّعات المتناثرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-349"><strong>349</strong> · جزيرة المربّعات المتناثرة</a><br><sub>يفكّك العنصر الرئيسي في صورتك ورقعة الأرض تحته إلى كتل مستديرة الزوايا تطفو كجزيرة صغيرة على البياض.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · أرواح النيون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-350"><strong>350</strong> · أرواح النيون</a><br><sub>يرسم زاوية صورتك رسماً خطياً باهتاً، ويحوّل العنصر الرئيسي إلى روح ممتلئة متوهّجة بألوان قوس قزح.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>351–400</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-351"><img src="./assets/roster/351.jpg" alt="XXD Panel 351 · عنوان قلم التحديد العفوي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-351"><strong>351</strong> · عنوان قلم التحديد العفوي</a><br><sub>يكتب استعارة صورتك بقلم تحديد عريض متمايل، ويُدخل العنصر الرئيسي بين الحروف كرسمة عفوية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-352"><img src="./assets/roster/352.jpg" alt="XXD Panel 352 · مشهد الخط الأسود الصغير" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-352"><strong>352</strong> · مشهد الخط الأسود الصغير</a><br><sub>يرسم العنصر الرئيسي في صورتك وبضعة أشياء قربه مشهداً صغيراً هادئاً بخط أسود تحت غيمة كبيرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-353"><img src="./assets/roster/353.jpg" alt="XXD Panel 353 · مخروط الضوء المنقّط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-353"><strong>353</strong> · مخروط الضوء المنقّط</a><br><sub>يضغط العنصر الرئيسي في صورتك إلى ظلّ محفور صغير تحت مخروط ضوء هائل منقّط.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-354"><img src="./assets/roster/354.jpg" alt="XXD Panel 354 · خربشة الحبر العريض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-354"><strong>354</strong> · خربشة الحبر العريض</a><br><sub>يرسم العنصر الرئيسي في صورتك أشكالاً ممتلئة قصيرة بحدود حبر عريضة، تقف على خط أرض أسود عريض واحد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-355"><img src="./assets/roster/355.jpg" alt="XXD Panel 355 · حروف مضغوطة من الأعلى" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-355"><strong>355</strong> · حروف مضغوطة من الأعلى</a><br><sub>يُصغّر العنصر إلى حبّة على أرض ممتدة، وتُضغط كلمة قصيرة في هذه الأرض كأخاديد كبيرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-356"><img src="./assets/roster/356.jpg" alt="XXD Panel 356 · وجه عملاق يختلس النظر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-356"><strong>356</strong> · وجه عملاق يختلس النظر</a><br><sub>يكبّر عنصر الصورة إلى وجه عملاق يطلّ من خلف الأفق، مع بضعة أشخاص بحجم حبّات الأرز في المقدّمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-357"><img src="./assets/roster/357.jpg" alt="XXD Panel 357 · ضوء واحد في العتمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-357"><strong>357</strong> · ضوء واحد في العتمة</a><br><sub>يصغّر العنصر جدًا ويضعه منخفضًا أمام الضوء الناعم الوحيد في حقل يكاد يكون أسود.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-358"><img src="./assets/roster/358.jpg" alt="XXD Panel 358 · أرشيف الطيف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-358"><strong>358</strong> · أرشيف الطيف</a><br><sub>يحوّل عنصر الصورة إلى ضباب طويل يبرد من ضوء دافئ إلى لون بارد، مع مدار أبيض بالغ الدقّة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-359"><img src="./assets/roster/359.jpg" alt="XXD Panel 359 · عالم أقلام الشمع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-359"><strong>359</strong> · عالم أقلام الشمع</a><br><sub>يضع العنصر داخل صورة ظلية كبيرة شاحبة مملوءة بقلم الشمع، ويرسم فيها عالماً صغيراً تختلّ نِسبه.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-360"><img src="./assets/roster/360.jpg" alt="XXD Panel 360 · بيت المربعات الباستيلية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-360"><strong>360</strong> · بيت المربعات الباستيلية</a><br><sub>يضع العنصر الأبرز في صورتك داخل مبنى مربّع من مساحات باستيل مسطّحة، مع نباتات تنبت من الجدار.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-361"><img src="./assets/roster/361.jpg" alt="XXD Panel 361 · أيقونة الشرائط المتدرجة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-361"><strong>361</strong> · أيقونة الشرائط المتدرجة</a><br><sub>يحوّل عنصر الصورة إلى أيقونة مسطّحة تقف أعلى يمين شرائط تتدرج من الدافئ الفاتح إلى البارد الداكن.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-362"><img src="./assets/roster/362.jpg" alt="XXD Panel 362 · عداد الزاوية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-362"><strong>362</strong> · عداد الزاوية</a><br><sub>يحوّل أوضح عنصر في الصورة إلى شارة بخط رمادي على قرص فاتح يرتفع مائلاً من زاوية سفلية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-363"><img src="./assets/roster/363.jpg" alt="XXD Panel 363 · خط الشمع على قصاصة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-363"><strong>363</strong> · خط الشمع على قصاصة</a><br><sub>يُبقي مكان الصورة، ويستبدل العنصر بقصاصة بيضاء مرسومة بقلم شمع عريض.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-364"><img src="./assets/roster/364.jpg" alt="XXD Panel 364 · عمود النقاط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-364"><strong>364</strong> · عمود النقاط</a><br><sub>يحوّل العنصر في صورتك إلى نقاط متفاوتة الحجم على شبكة دقيقة، ويثبّتها بعمود ضوء فلوري رفيع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-365"><img src="./assets/roster/365.jpg" alt="XXD Panel 365 · صفحة شعر بإطار الرصاص" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-365"><strong>365</strong> · صفحة شعر بإطار الرصاص</a><br><sub>يقصّ صورتك في إطار طولي على صفحة بيضاء دافئة بخطوط رصاص متجاوزة للزوايا وتعليقات بخط اليد.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-366"><img src="./assets/roster/366.jpg" alt="XXD Panel 366 · صفوف التنقيط الرأسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-366"><strong>366</strong> · صفوف التنقيط الرأسية</a><br><sub>يحوّل صورتك إلى صفوف رأسية من أشكال منقّطة باردة ومشرقة مع خطوط رأسية دافئة وعنوان مخطّط متماثل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-367"><img src="./assets/roster/367.jpg" alt="XXD Panel 367 · قصيدة الخط العابر للإطار" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-367"><strong>367</strong> · قصيدة الخط العابر للإطار</a><br><sub>يقصّ صورتك في إطار قريب بارد اللون يخرج منه خط رفيع إلى الحافة، مع عنوان عمودي وقصيدة قصيرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-368"><img src="./assets/roster/368.jpg" alt="XXD Panel 368 · مخروط الكلمات المضيء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-368"><strong>368</strong> · مخروط الكلمات المضيء</a><br><sub>يضغط عنصر صورتك إلى ظلّ دقيق أسفل أرضية داكنة، ويبني فوقه مخروط ضوء دافئاً من سطور تتّسع صفّاً بعد صف.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-369"><img src="./assets/roster/369.jpg" alt="XXD Panel 369 · قصاصة صورة بحدّ مزاح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-369"><strong>369</strong> · قصاصة صورة بحدّ مزاح</a><br><sub>يقصّ عنصر صورتك بملمسه الحقيقي ويبالغ في حركته مع قطعة طريفة، ويرفعه بخط فرشاة جافّة مزاح فوق أرضية فاتحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-370"><img src="./assets/roster/370.jpg" alt="XXD Panel 370 · حقلا لون بطلاء كثيف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-370"><strong>370</strong> · حقلا لون بطلاء كثيف</a><br><sub>يستخلص لوني الصورة الرئيسيين واتجاه فضائها في حقلين لونيين متدرجي الحافة بطلاء كثيف وضربات مشطية جافة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-371"><img src="./assets/roster/371.jpg" alt="XXD Panel 371 · صورة مقصوصة وطاقم خطي صغير" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-371"><strong>371</strong> · صورة مقصوصة وطاقم خطي صغير</a><br><sub>يقصّ العنصر الرئيس على أرضية بيضاء باردة، ويحيط حوافه بأشخاص خطيين صغار يتسلقونه ويعتنون به.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-372"><img src="./assets/roster/372.jpg" alt="XXD Panel 372 · أفق الخط المرتعش" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-372"><strong>372</strong> · أفق الخط المرتعش</a><br><sub>يحوّل عنصر صورتك إلى أشكال صغيرة ساذجة على خط أفق مرتعش بألوان باستيل دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-373"><img src="./assets/roster/373.jpg" alt="XXD Panel 373 · ظلال بيضاء على حقل لوني" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-373"><strong>373</strong> · ظلال بيضاء على حقل لوني</a><br><sub>يحوّل أغراض صورتك البارزة إلى ظلال بيضاء بلا خط خارجي متناثرة بأحجام متباينة على حقل لوني مشبع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-374"><img src="./assets/roster/374.jpg" alt="XXD Panel 374 · قصاصة النجمة المسنّنة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-374"><strong>374</strong> · قصاصة النجمة المسنّنة</a><br><sub>يقصّ العنصر الرئيس في صورتك ويكبّره مسطّحاً على أرضية كريمية دافئة وسط نجوم مسنّنة ونقاط متدرّجة وخطّ ماركر مائل.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-375"><img src="./assets/roster/375.jpg" alt="XXD Panel 375 · ملصق مقصوص بتعليقات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-375"><strong>375</strong> · ملصق مقصوص بتعليقات</a><br><sub>يقصّ العنصر ومحيطه القريب كملصق بإطار أبيض فوق أرضية بيضاء دافئة، مع عنوان وتعليقات مرحة بقلم تخطيط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-376"><img src="./assets/roster/376.jpg" alt="XXD Panel 376 · حروف مقصوصة بالألوان الأساسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-376"><strong>376</strong> · حروف مقصوصة بالألوان الأساسية</a><br><sub>يحوّل العنصر في صورتك إلى ظلّ مقصوص فاقع يتداخل مع حروف يدوية متراقصة بالألوان الأساسية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-377"><img src="./assets/roster/377.jpg" alt="XXD Panel 377 · رسوم شريط اللون النصفية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-377"><strong>377</strong> · رسوم شريط اللون النصفية</a><br><sub>يحوّل الأشخاص والأشياء في صورتك إلى صفّ من الشخصيات العفوية المرحة تطلّ بنصفها العلوي فوق شريط لوني ساطع في الأسفل.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-378"><img src="./assets/roster/378.jpg" alt="XXD Panel 378 · حروف ضخمة ورسوم متداخلة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-378"><strong>378</strong> · حروف ضخمة ورسوم متداخلة</a><br><sub>يحوّل فعل صورتك إلى عبارة حوارية بحروف ضخمة ممتلئة بلون مميز تتداخل حولها رسوم خطية مرحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-379"><img src="./assets/roster/379.jpg" alt="XXD Panel 379 · رسم خطي فوق مسحة جافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-379"><strong>379</strong> · رسم خطي فوق مسحة جافة</a><br><sub>يرسم العنصر الرئيسي بخط أسود متساوي السماكة فوق مسحة لون جافة، مع عنوان عريض بخط اليد وحوار من سطرين.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-380"><img src="./assets/roster/380.jpg" alt="XXD Panel 380 · مفكرة مخططة بأقلام الشمع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-380"><strong>380</strong> · مفكرة مخططة بأقلام الشمع</a><br><sub>يحوّل العنصر الرئيس وغرضاً واحداً من صورتك إلى رسوم شمعية تخرج عن إطار مستطيل خطوط باستيل ناعمة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-381"><img src="./assets/roster/381.jpg" alt="XXD Panel 381 · كوميديا الخط المرتجف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-381"><strong>381</strong> · كوميديا الخط المرتجف</a><br><sub>يُبقي الصورة في الأعلى ويروي لحظتها اليومية في أربعة مشاهد بخط أسود مرتجف في الأسفل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-382"><img src="./assets/roster/382.jpg" alt="XXD Panel 382 · حكاية ساخرة بثلاثة إطارات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-382"><strong>382</strong> · حكاية ساخرة بثلاثة إطارات</a><br><sub>يُبقي الصورة في الأعلى ويروي موضوعها وحركتها في ثلاثة إطارات مرسومة أدناه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-383"><img src="./assets/roster/383.jpg" alt="XXD Panel 383 · تعاقب الحبر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-383"><strong>383</strong> · تعاقب الحبر</a><br><sub>يحوّل العنصر وحركته في الصورة إلى صف متصل من شخصيات مرسومة بالأبيض والأسود.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-384"><img src="./assets/roster/384.jpg" alt="XXD Panel 384 · نظرة بين الشرائح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-384"><strong>384</strong> · نظرة بين الشرائح</a><br><sub>يُبقي الصورة في الأعلى، ويُظهر جزءاً معبّراً من العنصر عبر شق إسفيني بين شرائط أحادية اللون.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-385"><img src="./assets/roster/385.jpg" alt="XXD Panel 385 · حوار بخطوط مرحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-385"><strong>385</strong> · حوار بخطوط مرحة</a><br><sub>يحوّل عناصر الصورة إلى شخصيات بسيطة تتحاور على خط متموّج.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-386"><img src="./assets/roster/386.jpg" alt="XXD Panel 386 · شخصيات الشبكة التساعية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-386"><strong>386</strong> · شخصيات الشبكة التساعية</a><br><sub>يحوّل العنصر في الصورة إلى شخصية بالأبيض والأسود، مع تنويعات صغيرة عبر تسع خانات.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-387"><img src="./assets/roster/387.jpg" alt="XXD Panel 387 · موكب الخربشات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-387"><strong>387</strong> · موكب الخربشات</a><br><sub>يحوّل عناصر الصورة إلى شخصيات بسيطة ممتلئة تمشي في صف جانبيّ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-388"><img src="./assets/roster/388.jpg" alt="XXD Panel 388 · شارة النافذة الحرفية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-388"><strong>388</strong> · شارة النافذة الحرفية</a><br><sub>تحوّل المكان والعنصر الأبرز في الصورة إلى شارة دافئة بطابع حرفي شعبي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-389"><img src="./assets/roster/389.jpg" alt="XXD Panel 389 · إطار الخاطرة المرسوم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-389"><strong>389</strong> · إطار الخاطرة المرسوم</a><br><sub>يحوّل مشهداً من الصورة إلى خاطرة كبيرة وشخصية صغيرة تردّ عليها.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-390"><img src="./assets/roster/390.jpg" alt="XXD Panel 390 · خربشة الشمع المتبرّمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-390"><strong>390</strong> · خربشة الشمع المتبرّمة</a><br><sub>يُبقي الصورة في الأعلى ويحوّل العنصر وغرضاً معه إلى خربشة متبرّمة في الأسفل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-391"><img src="./assets/roster/391.jpg" alt="XXD Panel 391 · أيقونة بثلاثة أساليب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-391"><strong>391</strong> · أيقونة بثلاثة أساليب</a><br><sub>يحوّل موضوع الصورة إلى مجموعة أيقونات بلون واحد، مرسومة بثلاث طرق مختلفة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-392"><img src="./assets/roster/392.jpg" alt="XXD Panel 392 · كولاج الشريط اللاصق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-392"><strong>392</strong> · كولاج الشريط اللاصق</a><br><sub>يقصّ العنصر من الصورة ويثبّته بشريط فضي رمادي مائل.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-393"><img src="./assets/roster/393.jpg" alt="XXD Panel 393 · شاشة الساعة المجسمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-393"><strong>393</strong> · شاشة الساعة المجسمة</a><br><sub>يمدّ العنصر في الصورة أفقياً ويضعه أمام أرقام وقت كبيرة باهتة على خلفية بيضاء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-394"><img src="./assets/roster/394.jpg" alt="XXD Panel 394 · خربشات مسترخية متكئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-394"><strong>394</strong> · خربشات مسترخية متكئة</a><br><sub>يحوّل العنصر في الصورة إلى رسمة مسترخية متكئة، مع خاطر قصير بخط اليد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-395"><img src="./assets/roster/395.jpg" alt="XXD Panel 395 · ثلاثية الحبر العابسة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-395"><strong>395</strong> · ثلاثية الحبر العابسة</a><br><sub>يحوّل العنصر في الصورة إلى ثلاث شخصيات صغيرة عابسة مرسومة بقلم أسود عريض.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-396"><img src="./assets/roster/396.jpg" alt="XXD Panel 396 · يوميات الشمع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-396"><strong>396</strong> · يوميات الشمع</a><br><sub>يُبقي الصورة في الأعلى ويرسم موضوعها في الأسفل كصفحة يوميات طفولية بأقلام الشمع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-397"><img src="./assets/roster/397.jpg" alt="XXD Panel 397 · ظل أبيض وغياب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-397"><strong>397</strong> · ظل أبيض وغياب</a><br><sub>يحوّل الصورة إلى لقطة سينمائية رمادية باردة، ويجعل أحد العناصر غياباً أبيض متوهجاً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-398"><img src="./assets/roster/398.jpg" alt="XXD Panel 398 · مشهد الشمع الهادئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-398"><strong>398</strong> · مشهد الشمع الهادئ</a><br><sub>يُبقي الصورة في الأعلى ويرسم عنصرها في الأسفل بمشهد شمعي عفوي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-399"><img src="./assets/roster/399.jpg" alt="XXD Panel 399 · حكاية بالحبر المرتجف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-399"><strong>399</strong> · حكاية بالحبر المرتجف</a><br><sub>يُبقي الصورة في الأعلى، ويرسمها أدناه بحبر مرتجف ولمسة من لون واحد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-400"><img src="./assets/roster/400.jpg" alt="XXD Panel 400 · شبكة الحروف المحفورة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-400"><strong>400</strong> · شبكة الحروف المحفورة</a><br><sub>يحوّل العنصر في الصورة إلى هيئة أحادية اللون تحت عنوان رأسي كبير وشبكة من الخطوط.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>401–450</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-401"><img src="./assets/roster/401.jpg" alt="XXD Panel 401 · ملصق خطي للمحطة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-401"><strong>401</strong> · ملصق خطي للمحطة</a><br><sub>يحوّل الصورة إلى ملصق سفر أحادي اللون بخطوط وعنوان عريض يشبه لوحة اسم محطة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-402"><img src="./assets/roster/402.jpg" alt="XXD Panel 402 · لوحة مسح بخطوط بيضاء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-402"><strong>402</strong> · لوحة مسح بخطوط بيضاء</a><br><sub>يحوّل العنصر في الصورة إلى لوحة مسح بخطوط بيضاء على خلفية سوداء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-403"><img src="./assets/roster/403.jpg" alt="XXD Panel 403 · حروف بطاقة المصنع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-403"><strong>403</strong> · حروف بطاقة المصنع</a><br><sub>يحوّل عنصر صورتك إلى شكل هندسي مسطّح يتجاوز حدود مربّعه، محاطاً بحروف بطاقة مصنع تقليدية متماثلة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-404"><img src="./assets/roster/404.jpg" alt="XXD Panel 404 · كتل حروف البوب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-404"><strong>404</strong> · كتل حروف البوب</a><br><sub>يختزل العنصر الأساسي في الصورة إلى شكل هندسي جريء تبنيه كتل حروف مائلة بألوان متقابلة زاهية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-405"><img src="./assets/roster/405.jpg" alt="XXD Panel 405 · كتل لونية بخطوط حبر مزاحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-405"><strong>405</strong> · كتل لونية بخطوط حبر مزاحة</a><br><sub>يحوّل العنصر في صورتك إلى مضلعات مشطوفة بألوان صريحة مع خطوط حبر جافة مزاحة وكتابة علامة مرحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-406"><img src="./assets/roster/406.jpg" alt="XXD Panel 406 · شبكة الأرقام الثنائية الملونة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-406"><strong>406</strong> · شبكة الأرقام الثنائية الملونة</a><br><sub>يحوّل العنصر في صورتك إلى رسم بيكسل بوب من أرقام ثابتة العرض ومربعات لونية زاهية على خلفية باردة فاتحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-407"><img src="./assets/roster/407.jpg" alt="XXD Panel 407 · إرشاد البكسلات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-407"><strong>407</strong> · إرشاد البكسلات</a><br><sub>يبقي الصورة في الأعلى ويحوّل الأسفل إلى حقل بكسلات زاهٍ مع ملصقات إرشادية سوداء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-408"><img src="./assets/roster/408.jpg" alt="XXD Panel 408 · صورة ظلية سوداء كبيرة · رسم نقطي أحادي البت · علبة برنامج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-408"><strong>408</strong> · صورة ظلية سوداء كبيرة · رسم نقطي أحادي البت · علبة برنامج</a><br><sub>يُبقي الصورة في النصف العلوي، ويحوّل العنصر الرئيسي في النصف السفلي إلى صورة ظلية بنمط الرسم النقطي بالأبيض والأسود، وإلى شظايا منطلقة شعاعياً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-409"><img src="./assets/roster/409.jpg" alt="XXD Panel 409 · رسوم خطية مرحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-409"><strong>409</strong> · رسوم خطية مرحة</a><br><sub>يُبقي الصورة في الأعلى ويرسم العنصر في الأسفل بخطوط عريضة وألوان دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-410"><img src="./assets/roster/410.jpg" alt="XXD Panel 410 · موكب الوجوه الهادئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-410"><strong>410</strong> · موكب الوجوه الهادئة</a><br><sub>يحوّل العنصر والأشياء في الصورة إلى شخصيات بوجوه هادئة تصطف جنباً إلى جنب.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-411"><img src="./assets/roster/411.jpg" alt="XXD Panel 411 · خواطر بقلم مرتخٍ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-411"><strong>411</strong> · خواطر بقلم مرتخٍ</a><br><sub>يحوّل العنصر في الصورة إلى خربشة ماركر مسترخية ويضيف إليها خاطرة ساخرة بخط اليد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-412"><img src="./assets/roster/412.jpg" alt="XXD Panel 412 · دليل الخطوط المشرقة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-412"><strong>412</strong> · دليل الخطوط المشرقة</a><br><sub>يحوّل العنصر في الصورة إلى رسم بخطوط سوداء مستديرة، مع عنوان بارز وتسميات إرشادية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-413"><img src="./assets/roster/413.jpg" alt="XXD Panel 413 · بطاقة الشخصية المرحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-413"><strong>413</strong> · بطاقة الشخصية المرحة</a><br><sub>يحوّل العنصر وحركته في الصورة إلى شخصية مرحة على بطاقة نمط شخصية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-414"><img src="./assets/roster/414.jpg" alt="XXD Panel 414 · يوميات الخط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-414"><strong>414</strong> · يوميات الخط</a><br><sub>يُبقي الصورة في الأعلى ويرسم موضوعها وحركتها في الأسفل كصفحة يوميات بالأبيض والأسود.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-415"><img src="./assets/roster/415.jpg" alt="XXD Panel 415 · شرائط مائلة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-415"><strong>415</strong> · شرائط مائلة</a><br><sub>يُبقي الصورة في الأعلى ويعيد رسم موضوعها أسفلها ضمن ثلاثة شرائط مائلة متزاحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-416"><img src="./assets/roster/416.jpg" alt="XXD Panel 416 · كوميديا المشهدين المتناظرين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-416"><strong>416</strong> · كوميديا المشهدين المتناظرين</a><br><sub>تحوّل موضوع الصورة إلى كوميديا دافئة بشخصية كرتونية في حالتين متعاكستين.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-417"><img src="./assets/roster/417.jpg" alt="XXD Panel 417 · طبيعة زوجية منحوتة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-417"><strong>417</strong> · طبيعة زوجية منحوتة</a><br><sub>يحوّل موضوع الصورة إلى مشهد ساكن من غرضين، أحدهما مقطوع والآخر كامل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-418"><img src="./assets/roster/418.jpg" alt="XXD Panel 418 · نقش هادئ غائر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-418"><strong>418</strong> · نقش هادئ غائر</a><br><sub>يحوّل العنصر الرئيسي في الصورة إلى شكل هندسي غائر بلون باهت.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-419"><img src="./assets/roster/419.jpg" alt="XXD Panel 419 · ملصق سفر بطباعة دافئة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-419"><strong>419</strong> · ملصق سفر بطباعة دافئة</a><br><sub>يُظهر المشهد البعيد داخل حروف طويلة كبيرة، فيما يتقدم العنصر أمامها.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-420"><img src="./assets/roster/420.jpg" alt="XXD Panel 420 · ملصق القوسين بلونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-420"><strong>420</strong> · ملصق القوسين بلونين</a><br><sub>يضع العنصر المقتطع على حقل باستيل ثنائي اللون، تحيط به حروف كبيرة وانسيابة خطية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-421"><img src="./assets/roster/421.jpg" alt="XXD Panel 421 · شريط حلزوني شفاف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-421"><strong>421</strong> · شريط حلزوني شفاف</a><br><sub>يعيد تشكيل موضوع الصورة كشريط نافذ للضوء يلتف حول محور مركزي.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-422"><img src="./assets/roster/422.jpg" alt="XXD Panel 422 · شخوص بخطوط متموجة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-422"><strong>422</strong> · شخوص بخطوط متموجة</a><br><sub>يحوّل أشخاص الصورة وأشياءها إلى شخصيات كرتونية طريفة حول شكل أبيض غير منتظم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-423"><img src="./assets/roster/423.jpg" alt="XXD Panel 423 · دوائر وخطوط بيضاء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-423"><strong>423</strong> · دوائر وخطوط بيضاء</a><br><sub>يبقي الصورة في الأعلى، ويجمع العنصر في الأسفل مع قصّة رأسية ودوائر وخطوط حرة دقيقة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-424"><img src="./assets/roster/424.jpg" alt="XXD Panel 424 · نافذة الضباب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-424"><strong>424</strong> · نافذة الضباب</a><br><sub>يطفو موضوع الصورة داخل نافذة أحادية اللون تحيط بها هالة وخط مداري خفيف.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-425"><img src="./assets/roster/425.jpg" alt="XXD Panel 425 · مشهد مطبوع مصغّر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-425"><strong>425</strong> · مشهد مطبوع مصغّر</a><br><sub>يحوّل ملمس الصورة إلى كتل طباعية مائلة تحيط بمشهد مصغّر على ورق عاجي دافئ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-426"><img src="./assets/roster/426.jpg" alt="XXD Panel 426 · همسة الشمع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-426"><strong>426</strong> · همسة الشمع</a><br><sub>يُبقي الصورة في الأعلى ويرسم عنصرها في الأسفل بخط شمعي مرتعش ولمسة لون واحدة زاهية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-427"><img src="./assets/roster/427.jpg" alt="XXD Panel 427 · مشهد داخل السطح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-427"><strong>427</strong> · مشهد داخل السطح</a><br><sub>يكبّر سطح العنصر ليملأ الخلفية، ثم يضع العنصر كاملاً في الوسط.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-428"><img src="./assets/roster/428.jpg" alt="XXD Panel 428 · ختم اللونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-428"><strong>428</strong> · ختم اللونين</a><br><sub>يحوّل عنصر الصورة إلى ختم مربّع على أرضية رمادية دافئة، البارد للكتابة والخطوط والدافئ للعنصر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-429"><img src="./assets/roster/429.jpg" alt="XXD Panel 429 · قسيمة محفورة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-429"><strong>429</strong> · قسيمة محفورة</a><br><sub>يحوّل عنصر الصورة إلى حفر خشبي بالأبيض والأسود على قسيمة مثقوبة تطفو على أرض سوداء خالصة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-430"><img src="./assets/roster/430.jpg" alt="XXD Panel 430 · روزنامة الحبر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-430"><strong>430</strong> · روزنامة الحبر</a><br><sub>يبقي الصورة في الأعلى، ويحوّل الأسفل إلى روزنامة حبر بيضاء وسوداء بظل مصمت.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-431"><img src="./assets/roster/431.jpg" alt="XXD Panel 431 · بطاقة الأرض الملونة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-431"><strong>431</strong> · بطاقة الأرض الملونة</a><br><sub>يحوّل عنصر الصورة إلى شكل مسطّح بلونين على بطاقة بيضاء تطفو فوق أرضية زاهية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-432"><img src="./assets/roster/432.jpg" alt="XXD Panel 432 · طين شاشة الإقلاع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-432"><strong>432</strong> · طين شاشة الإقلاع</a><br><sub>يحوّل النصف السفلي إلى رمز من طين لامع على أبيض بارد، مع عنوان نقطي بارز وأشرطة كتابة مائلة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-433"><img src="./assets/roster/433.jpg" alt="XXD Panel 433 · ختم الخط البارز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-433"><strong>433</strong> · ختم الخط البارز</a><br><sub>يحوّل العنصر إلى شارة هندسية داخل ختم مربّع، فتقع خطوط بارزة بلون فوق كتل منقّطة بلون آخر.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-434"><img src="./assets/roster/434.jpg" alt="XXD Panel 434 · طابع مثقّب باهت" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-434"><strong>434</strong> · طابع مثقّب باهت</a><br><sub>يحوّل مشهد الصورة إلى طابع مثقّب بألوان مائية فاتحة، مع ختم للشهر وحواشٍ قصيرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-435"><img src="./assets/roster/435.jpg" alt="XXD Panel 435 · ظل الشبكة الفاتحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-435"><strong>435</strong> · ظل الشبكة الفاتحة</a><br><sub>يبقي الصورة في الأعلى، ويحوّل الموضوع إلى صورة ظلية مصمتة على شبكة فاتحة من اللون نفسه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-436"><img src="./assets/roster/436.jpg" alt="XXD Panel 436 · ملصقات الكبسولة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-436"><strong>436</strong> · ملصقات الكبسولة</a><br><sub>يُبقي الصورة في الأعلى ويحوّل الأشياء إلى ملصقات مسطّحة على أشرطة كبسولة فوق شبكة بيضاء باردة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-437"><img src="./assets/roster/437.jpg" alt="XXD Panel 437 · الخط الأجوف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-437"><strong>437</strong> · الخط الأجوف</a><br><sub>يُبقي الصورة في الأعلى، ويحوّل الأسفل إلى خربشة بخط أجوف على بياض، مع خاطر قصير مكرر.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-438"><img src="./assets/roster/438.jpg" alt="XXD Panel 438 · الخط اللازوردي المفتوح" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-438"><strong>438</strong> · الخط اللازوردي المفتوح</a><br><sub>يختزل العنصر الأساسي وشيئاً واحداً إلى جواره في رسم خطي ساذج مفتوح بلون لازوردي كهربائي، مع حوار قصير كشاشة لعبة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-439"><img src="./assets/roster/439.jpg" alt="XXD Panel 439 · أفق الحوار" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-439"><strong>439</strong> · أفق الحوار</a><br><sub>يحوّل أشخاص الصورة وأشياءها إلى رموز خطية تتبادل سؤالًا وجوابًا على أفق مموّج.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-440"><img src="./assets/roster/440.jpg" alt="XXD Panel 440 · ملصقات مقصوصة الحافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-440"><strong>440</strong> · ملصقات مقصوصة الحافة</a><br><sub>يحوّل أشياء الصورة وحركتها ومشهدها إلى عنقود صغير من الملصقات الساذجة على أرض بيضاء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-441"><img src="./assets/roster/441.jpg" alt="XXD Panel 441 · شريط العيون النقطية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-441"><strong>441</strong> · شريط العيون النقطية</a><br><sub>يحوّل عنصر الصورة وشيئاً ملازماً له إلى شخصيات مستديرة بعيون نقطية، يطلّ نصفها الأعلى من شريط مشبع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-442"><img src="./assets/roster/442.jpg" alt="XXD Panel 442 · حلقات سوداء وبيضاء متحدة المركز · تصيير طيني · منصة نحت معاصر" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-442"><strong>442</strong> · حلقات سوداء وبيضاء متحدة المركز · تصيير طيني · منصة نحت معاصر</a><br><sub>يصغّر العنصر الرئيسي في الصورة إلى تمثال صغير مطفأ اللمعة أحادي اللون يقف وسط حلقات سوداء وبيضاء متحدة المركز على خلفية رمادية دافئة فاتحة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-443"><img src="./assets/roster/443.jpg" alt="XXD Panel 443 · قرص الظل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-443"><strong>443</strong> · قرص الظل</a><br><sub>يقصّ عنصر الصورة ظلًا أحادي اللون، ويميله فوق قرص صلب على أرضية بيضاء دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-444"><img src="./assets/roster/444.jpg" alt="XXD Panel 444 · مدار النافذة المقوسة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-444"><strong>444</strong> · مدار النافذة المقوسة</a><br><sub>يقصّ أكثر جزء في الصورة إحساسًا داخل نافذة مقوسة على أرض شبه سوداء، ويقطعه مدار أبيض رفيع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-445"><img src="./assets/roster/445.jpg" alt="XXD Panel 445 · الرقم القرمزي الضخم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-445"><strong>445</strong> · الرقم القرمزي الضخم</a><br><sub>يبقي الصورة في الأعلى، ويحوّل الأسفل إلى تقويم يومي يُنزع بلون قرمزي، يتصدره رقم ضخم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-446"><img src="./assets/roster/446.jpg" alt="XXD Panel 446 · سجل الإطارات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-446"><strong>446</strong> · سجل الإطارات</a><br><sub>يوزّع أشياء الصورة في إطارات خطية متساوية بلون واحد، ويلحق بكل إطار بطاقة اسم عمودية صغيرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-447"><img src="./assets/roster/447.jpg" alt="XXD Panel 447 · الحلقة الكاسرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-447"><strong>447</strong> · الحلقة الكاسرة</a><br><sub>يضع لقطة صغيرة بالأبيض والأسود على أرضية رمادية، يعبرها حرف كريمي يخرج عن الإطار.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-448"><img src="./assets/roster/448.jpg" alt="XXD Panel 448 · خانات اللونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-448"><strong>448</strong> · خانات اللونين</a><br><sub>يحوّل الصورة إلى خانات يوميات بلونين على أبيض دافئ، تتناوب بين اللون والفراغ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-449"><img src="./assets/roster/449.jpg" alt="XXD Panel 449 · الخط الأجوف المرتعش" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-449"><strong>449</strong> · الخط الأجوف المرتعش</a><br><sub>يختزل عنصر الصورة إلى خط أسود أجوف مرتعش، وتحتها كلمات قصيرة وأرقام كبطاقة أرشيف.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-450"><img src="./assets/roster/450.jpg" alt="XXD Panel 450 · حروف نقطية فلورية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-450"><strong>450</strong> · حروف نقطية فلورية</a><br><sub>يقطع عنصر الصورة بدرجة فلورية دافئة واحدة وينسجه في حروف نقطية سوداء على رمادي بارد.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>451–500</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-451"><img src="./assets/roster/451.jpg" alt="XXD Panel 451 · المقطع المتقايس" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-451"><strong>451</strong> · المقطع المتقايس</a><br><sub>يحوّل عنصر الصورة إلى رسم خطي متقايس أحادي اللون، مع شريط لوني وجدول مواصفات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-452"><img src="./assets/roster/452.jpg" alt="XXD Panel 452 · ثلاثية البطاقات المخططة · عكس الموجب والسالب · ملصق علبة قديمة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-452"><strong>452</strong> · ثلاثية البطاقات المخططة · عكس الموجب والسالب · ملصق علبة قديمة</a><br><sub>يختزل الصورة إلى أيقونات ذات شرائط، مرسومة بإسقاط أكسونومتري مائل على خلفية بيضاء دافئة، مع عكس الموجب والسالب في الأيقونة الوسطى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-453"><img src="./assets/roster/453.jpg" alt="XXD Panel 453 · ذوبان الخانات الست" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-453"><strong>453</strong> · ذوبان الخانات الست</a><br><sub>يحوّل عنصر الصورة إلى صورة ظلية مفرّغة داخل شريط بلون واحد، ثم يفتّتها حتى تذوب في كتلة هندسية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-454"><img src="./assets/roster/454.jpg" alt="XXD Panel 454 · مسار الرموز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-454"><strong>454</strong> · مسار الرموز</a><br><sub>يحوّل موضوع الصورة وحركتها وأشياءها إلى رموز تصويرية بلون واحد موصولة بخط منقط.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-455"><img src="./assets/roster/455.jpg" alt="XXD Panel 455 · رقعة البكسل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-455"><strong>455</strong> · رقعة البكسل</a><br><sub>يحوّل عنصر الصورة إلى رسم نقطي من حواسيب أولى على أرضية بيضاء باردة، مع كتلة شبكة على المحور.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-456"><img src="./assets/roster/456.jpg" alt="XXD Panel 456 · كتل الظل الأبيض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-456"><strong>456</strong> · كتل الظل الأبيض</a><br><sub>يضغط عنصر الصورة إلى أشكال بيضاء على كتل هندسية دافئة كغلاف مجلة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-457"><img src="./assets/roster/457.jpg" alt="XXD Panel 457 · مقطع الخانات" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-457"><strong>457</strong> · مقطع الخانات</a><br><sub>يجمع الموضوع وأغراضه في شكل أبيض متماثل، ويقطعه خانات على لون واحد زاه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-458"><img src="./assets/roster/458.jpg" alt="XXD Panel 458 · التظليل الفلوري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-458"><strong>458</strong> · التظليل الفلوري</a><br><sub>يختزل موضوع الصورة إلى خطوط ودوائر وأقواس فوق مساحتين من تظليل فلوري.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-459"><img src="./assets/roster/459.jpg" alt="XXD Panel 459 · شريط البيج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-459"><strong>459</strong> · شريط البيج</a><br><sub>يحوّل موضوع الصورة وبنيتها المكانية إلى شريط هندسي مسطح على أرضية بيج دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-460"><img src="./assets/roster/460.jpg" alt="XXD Panel 460 · دليل الباستيل" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-460"><strong>460</strong> · دليل الباستيل</a><br><sub>يبقي الصورة في الأعلى ويحوّل الأسفل إلى خريطة إرشاد بخطوط مسطحة وألوان باستيل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-461"><img src="./assets/roster/461.jpg" alt="XXD Panel 461 · حجرات المقطع" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-461"><strong>461</strong> · حجرات المقطع</a><br><sub>يبقي الصورة في الأعلى ويقطع الأسفل إلى حجرات متداخلة ليوميات صغيرة، فوق عنوان كلوحة محل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-462"><img src="./assets/roster/462.jpg" alt="XXD Panel 462 · شبكة الخطوط الشفافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-462"><strong>462</strong> · شبكة الخطوط الشفافة</a><br><sub>يحوّل عنصر الصورة إلى ألواح وقضبان رفيعة من خطوط ملونة متراكبة، قائمة على خط أرض أسود غليظ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-463"><img src="./assets/roster/463.jpg" alt="XXD Panel 463 · الشكل السالب الدافئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-463"><strong>463</strong> · الشكل السالب الدافئ</a><br><sub>يختزل العنصر إلى شظايا هندسية بلون واحد على أرضية رمادية دافئة تكمل الحجم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-464"><img src="./assets/roster/464.jpg" alt="XXD Panel 464 · ظل الشبكة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-464"><strong>464</strong> · ظل الشبكة</a><br><sub>يختزل عنصر الصورة إلى ظل أسود كثيف، ويفك ما حوله إلى شبكة من خطوط رفيعة وعُقد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-465"><img src="./assets/roster/465.jpg" alt="XXD Panel 465 · واجهة الكوبالت" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-465"><strong>465</strong> · واجهة الكوبالت</a><br><sub>يحوّل الصورة إلى مشهد واجهة صغير بمستوى النظر، بخط كوبالت زاهٍ واحد على أرضية فاتحة دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-466"><img src="./assets/roster/466.jpg" alt="XXD Panel 466 · المقطع المحوري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-466"><strong>466</strong> · المقطع المحوري</a><br><sub>يفتح المكان في الصورة إلى خلايا حبر محورية على أرض رمادية دافئة، مع عنوان على واجهة مائلة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-467"><img src="./assets/roster/467.jpg" alt="XXD Panel 467 · الواجهة الأحادية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-467"><strong>467</strong> · الواجهة الأحادية</a><br><sub>يحوّل الصورة إلى واجهة خطية بحبر واحد على أرضية رمادية دافئة، ويعيد العنوان على الأشياء.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-468"><img src="./assets/roster/468.jpg" alt="XXD Panel 468 · نقش النقاط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-468"><strong>468</strong> · نقش النقاط</a><br><sub>يحوّل عنصر الصورة إلى كتل هندسية بلون واحد على أرضية دافئة فاتحة، بخطوط محفورة بيضاء ونقاط.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-469"><img src="./assets/roster/469.jpg" alt="XXD Panel 469 · مشاهد الخط الواحد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-469"><strong>469</strong> · مشاهد الخط الواحد</a><br><sub>يحوّل الصورة إلى ثلاثة مشاهد بلون واحد على خط أرض واحد، مع كلمة عريضة مستديرة في الأسفل.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-470"><img src="./assets/roster/470.jpg" alt="XXD Panel 470 · تخطيط زنجفري" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-470"><strong>470</strong> · تخطيط زنجفري</a><br><sub>يحوّل النصف السفلي إلى تخطيط زنجفري صغير على أرضية بيج دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-471"><img src="./assets/roster/471.jpg" alt="XXD Panel 471 · منصات متدرجة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-471"><strong>471</strong> · منصات متدرجة</a><br><sub>يبقي الصورة في الأعلى، ويحوّل الأسفل إلى رسم محوري أحادي اللون على أرضية بيضاء دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-472"><img src="./assets/roster/472.jpg" alt="XXD Panel 472 · الخط المتراكب البارد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-472"><strong>472</strong> · الخط المتراكب البارد</a><br><sub>يحوّل الصورة إلى رسم خطي بلون واحد على بياض بارد، متراكباً في مشهد مدينة مشرق.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-473"><img src="./assets/roster/473.jpg" alt="XXD Panel 473 · نقوش الفواصل البيضاء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-473"><strong>473</strong> · نقوش الفواصل البيضاء</a><br><sub>يحوّل عنصر صورتك إلى نقوش هندسية شعبية زاهية تفصلها فواصل بيضاء دقيقة فوق أرضية بيضاء خالصة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-474"><img src="./assets/roster/474.jpg" alt="XXD Panel 474 · أقواس الكتل اللونية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-474"><strong>474</strong> · أقواس الكتل اللونية</a><br><sub>يختزل موضوع صورتك وأشياءها في خانات مقوّسة متراكبة بملء مسطح زاهٍ بلا خطوط محيطية.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-475"><img src="./assets/roster/475.jpg" alt="XXD Panel 475 · ظلال البياض الدافئ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-475"><strong>475</strong> · ظلال البياض الدافئ</a><br><sub>يختزل موضوع الصورة وضوءها وظلها إلى مسطحات ظل أحادية اللون على بياض دافئ يبرز الحجم بالفراغ.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-476"><img src="./assets/roster/476.jpg" alt="XXD Panel 476 · خط يد مقوس · تلوين مسطح بإزاحة · ظهر مرآة دائرية صغيرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-476"><strong>476</strong> · خط يد مقوس · تلوين مسطح بإزاحة · ظهر مرآة دائرية صغيرة</a><br><sub>يختصر موضوع الصورة في رسم بسيط بخط أسود مهتز على بياض نقي، تضيئه لمسات باستيل فاتحة بإزاحة عن الخط، وفوقه عنوان قصير مقوس بخط دفاتر اليوميات.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-477"><img src="./assets/roster/477.jpg" alt="XXD Panel 477 · إطارات المسار الملتف" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-477"><strong>477</strong> · إطارات المسار الملتف</a><br><sub>يحوّل عناصر الصورة إلى إطارات مستديرة متدرجة يصلها خط ملتف واحد، مع جدول تحقق مسطّر في الأسفل.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-478"><img src="./assets/roster/478.jpg" alt="XXD Panel 478 · شارة الخط الشبكي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-478"><strong>478</strong> · شارة الخط الشبكي</a><br><sub>يختزل عنصر صورتك وحركته في شكل عريض السن بلون واحد، متداخل مع شارة شبكية رفيعة على أرضية دافئة فاتحة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-479"><img src="./assets/roster/479.jpg" alt="XXD Panel 479 · كتل وخطوط القياس" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-479"><strong>479</strong> · كتل وخطوط القياس</a><br><sub>يحوّل عنصر الصورة إلى كتل مسطحة زاهية على بياض دافئ، تقطعها شرائط القياس وإطارات العقد وأقواس الزوايا.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-480"><img src="./assets/roster/480.jpg" alt="XXD Panel 480 · صفحة القصاصات الهندسية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-480"><strong>480</strong> · صفحة القصاصات الهندسية</a><br><sub>يختزل عنصر صورتك في قصاصات هندسية مسطّحة بلا حدود على أرضية بيضاء دافئة، منسّقة كصفحة كتاب هادئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-481"><img src="./assets/roster/481.jpg" alt="XXD Panel 481 · شريحة متعددة الأوجه" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-481"><strong>481</strong> · شريحة متعددة الأوجه</a><br><sub>يختزل صورتك في شريحة محورية متعددة الأوجه تطفو على بياض نقي، يوازنها إطار عنوان رفيع في الأعلى.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-482"><img src="./assets/roster/482.jpg" alt="XXD Panel 482 · حقل اللون والشكل السالب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-482"><strong>482</strong> · حقل اللون والشكل السالب</a><br><sub>يختزل موضوع الصورة إلى ظلال هندسية مسطحة على حقل لوني مشبع، وينحت فراغاً مضيئاً عمودياً حتى شريط سفلي داكن.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-483"><img src="./assets/roster/483.jpg" alt="XXD Panel 483 · كتل سوداء بشقوق بيضاء" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-483"><strong>483</strong> · كتل سوداء بشقوق بيضاء</a><br><sub>يختزل موضوع الصورة إلى كتل سوداء مائلة تشقها فواصل بيضاء على بياض ناصع مع لمسة لونية زاهية واحدة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-484"><img src="./assets/roster/484.jpg" alt="XXD Panel 484 · كتل الألوان المتداخلة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-484"><strong>484</strong> · كتل الألوان المتداخلة</a><br><sub>يحوّل الصورة إلى صفّ صغير من كتل باوهاوس الهندسية على بياض ناصع، يتبدّل لونها عند التقاطع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-485"><img src="./assets/roster/485.jpg" alt="XXD Panel 485 · القطع المائل والتنقيط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-485"><strong>485</strong> · القطع المائل والتنقيط</a><br><sub>يعيد رسم العنصر بخطوط حبر دقيقة مفتوحة فوق حقل مائل بلونين مع تلاشي تنقيط ساطع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-486"><img src="./assets/roster/486.jpg" alt="XXD Panel 486 · رسم خطي بكتل لونية منزاحة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-486"><strong>486</strong> · رسم خطي بكتل لونية منزاحة</a><br><sub>يحوّل صورتك إلى رسم خطي أسود عريض على أبيض ناصع، تسانده كتل لونية حادة منزاحة ورموز صغيرة وأسهم.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-487"><img src="./assets/roster/487.jpg" alt="XXD Panel 487 · أمواج الأقراص المتراكبة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-487"><strong>487</strong> · أمواج الأقراص المتراكبة</a><br><sub>يحوّل موضوع الصورة وإيقاعها إلى أمواج أقراص زاهية ونقاط متباينة وأشعة مدبّبة على بياض نقي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-488"><img src="./assets/roster/488.jpg" alt="XXD Panel 488 · حفر خشبي معكوس" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-488"><strong>488</strong> · حفر خشبي معكوس</a><br><sub>يحوّل صورتك إلى ظلال بيضاء ساذجة محفورة داخل كتلة خشبية أحادية اللون مائلة قليلاً على أرضية دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-489"><img src="./assets/roster/489.jpg" alt="XXD Panel 489 · مقطع بلونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-489"><strong>489</strong> · مقطع بلونين</a><br><sub>يحوّل صورتك إلى مقطع أبيض نقي وقاعدة بشكل شبه منحرف على لون واحد ساطع، مقسّماً بخطوط مفردة دقيقة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-490"><img src="./assets/roster/490.jpg" alt="XXD Panel 490 · تذكرة مسطّحة خارج الإطار" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-490"><strong>490</strong> · تذكرة مسطّحة خارج الإطار</a><br><sub>يحوّل عنصر الصورة إلى رسم مسطّح مستدير يخرج من نافذة تذكرة فاتحة بقسيمة متباينة فوق أرضية لونية زاهية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-491"><img src="./assets/roster/491.jpg" alt="XXD Panel 491 · باستيل زيتي بحواف مخملية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-491"><strong>491</strong> · باستيل زيتي بحواف مخملية</a><br><sub>يحوّل عناصر الصورة إلى أشكال باستيل زيتي مستديرة بحواف مخملية وعيون نقطية تطلّ من خلف كتلة مائلة وخارج الإطار.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-492"><img src="./assets/roster/492.jpg" alt="XXD Panel 492 · كتاب مصوّر بأرضية ملوّنة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-492"><strong>492</strong> · كتاب مصوّر بأرضية ملوّنة</a><br><sub>يحوّل عنصر صورتك وأشياءها إلى كتلة رسم مسطّح بلا حدود على أرضية ملوّنة زاهية، مجتمعة فوق ظلّ بيضوي من اللون نفسه.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-493"><img src="./assets/roster/493.jpg" alt="XXD Panel 493 · حضن الباستيل العملاق" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-493"><strong>493</strong> · حضن الباستيل العملاق</a><br><sub>يحوّل مشهد صورتك إلى باستيل ناعم على أرضية كريمية دافئة، بأشكال عملاقة تحتضن قلباً صغيراً.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-494"><img src="./assets/roster/494.jpg" alt="XXD Panel 494 · مخطط الأقواس بالتمويه الناعم" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-494"><strong>494</strong> · مخطط الأقواس بالتمويه الناعم</a><br><sub>يحوّل موضوع صورتك إلى طيف باستيل ضبابي تعلوه أقواس حبر داكن دقيقة وملاحظات سويسرية منقّطة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-495"><img src="./assets/roster/495.jpg" alt="XXD Panel 495 · ماركر أحادي بضربات جافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-495"><strong>495</strong> · ماركر أحادي بضربات جافة</a><br><sub>يحوّل العنصر الرئيس في صورتك إلى رسم ماركر عفوي بلون مفرد زاهٍ على أبيض ساطع تحيط به كلمات متفرقة بالقلم نفسه.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-496"><img src="./assets/roster/496.jpg" alt="XXD Panel 496 · خط مفرد يعبر الإطار" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-496"><strong>496</strong> · خط مفرد يعبر الإطار</a><br><sub>يحوّل صورتك إلى خطوط مبسّطة وملء مسطّح على خلفية بيضاء نقية، مع خط زاهٍ يلتفّ ويعبر إطاراً رفيعاً ليصل بعنصر صغير.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-497"><img src="./assets/roster/497.jpg" alt="XXD Panel 497 · خط الحبر واللون الواحد" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-497"><strong>497</strong> · خط الحبر واللون الواحد</a><br><sub>يعيد رسم عناصر صورتك على بياض خالص بحبر مرتعش وباستيل أحادي ولمسات سوداء، ويعلوها خاطر طريف بالقلم نفسه.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-498"><img src="./assets/roster/498.jpg" alt="XXD Panel 498 · الخط الجاف ببقعة لون" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-498"><strong>498</strong> · الخط الجاف ببقعة لون</a><br><sub>يحوّل صورتك إلى رسم خطي جاف ومفرّغ على أبيض بارد، تضيئه بقعة لون زاهية واحدة وسطرا تعليق كبطاقة معرض.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-499"><img src="./assets/roster/499.jpg" alt="XXD Panel 499 · دليل التلوين المسطّح وشبكة الخطوط" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-499"><strong>499</strong> · دليل التلوين المسطّح وشبكة الخطوط</a><br><sub>يحوّل صورتك على أرضية بيضاء دافئة إلى بطاقة دليل يابانية تجمع كتلة لونية مسطّحة بلا محيط ومربّع خطوط أحادي.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-500"><img src="./assets/roster/500.jpg" alt="XXD Panel 500 · تدوينة أقلام الشمع الجافة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-500"><strong>500</strong> · تدوينة أقلام الشمع الجافة</a><br><sub>يجرّد صورتك من خلفيتها إلى رسم جاف بأقلام الشمع والفحم على بياض خالص، توازنه تدوينة مائلة على اليسار.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>501–514</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-501"><img src="./assets/roster/501.jpg" alt="XXD Panel 501 · مشهد الشمع بالأبيض والأسود" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-501"><strong>501</strong> · مشهد الشمع بالأبيض والأسود</a><br><sub>يحوّل صورتك إلى مشهد يومي صغير بقلم الشمع بالأبيض والأسود على أرضية ناصعة، تتبادل فيه الكتل السوداء والحدود المفرّغة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-502"><img src="./assets/roster/502.jpg" alt="XXD Panel 502 · مفكرة نقطية بخط مهتز" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-502"><strong>502</strong> · مفكرة نقطية بخط مهتز</a><br><sub>يحوّل صورتك إلى صفحة مفكرة دافئة بشبكة نقطية ناعمة، بخطوط عريضة مهتزة وتلوين مسطح مزاح وملاحظات عفوية.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-503"><img src="./assets/roster/503.jpg" alt="XXD Panel 503 · كولاج نقطي بإطار أبيض" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-503"><strong>503</strong> · كولاج نقطي بإطار أبيض</a><br><sub>يحوّل صورتك إلى كولاج نقطي خشن بإطار أبيض عريض مع شرائط منحنية زاهية وعلامات بأسلوب بطاقات المعارض.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-504"><img src="./assets/roster/504.jpg" alt="XXD Panel 504 · مذكرة الخطوط بلونين" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-504"><strong>504</strong> · مذكرة الخطوط بلونين</a><br><sub>يحوّل صورتك إلى رسم قلم بلونين بخطوط سوداء مفتوحة وخطوط أفقية زاهية على أرضية دافئة مع ملاحظة بخط اليد.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-505"><img src="./assets/roster/505.jpg" alt="XXD Panel 505 · خط مفرد ببطاقات مؤطّرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-505"><strong>505</strong> · خط مفرد ببطاقات مؤطّرة</a><br><sub>يحوّل صورتك إلى رسم خطي مفرّغ بلون واحد على أرضية بيضاء دافئة، بين عنوان وملاحظات عرض مؤطّرة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-506"><img src="./assets/roster/506.jpg" alt="XXD Panel 506 · نوافذ النقاط الشريطية" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-506"><strong>506</strong> · نوافذ النقاط الشريطية</a><br><sub>يقتطع لقطة قريبة من موضوع صورتك داخل شرائط عمودية مستديرة ونافذة دائرية بنقاط أحادية اللون على أرضية بيضاء دافئة.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-507"><img src="./assets/roster/507.jpg" alt="XXD Panel 507 · رسم أحادي الخط بتلوين موضعي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-507"><strong>507</strong> · رسم أحادي الخط بتلوين موضعي</a><br><sub>يحوّل صورتك إلى رسم مبسّط بخط أسود عريض على أبيض دافئ، مع تلوين جاف للبؤرة وعنوان يومية مقسوم.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-508"><img src="./assets/roster/508.jpg" alt="XXD Panel 508 · استنسل النقاط المفرّغ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-508"><strong>508</strong> · استنسل النقاط المفرّغ</a><br><sub>يحوّل صورتك إلى استنسل ياباني مسطّح على أرضية بيضاء منقّطة تنفذ نقاطها باستمرار عبر الفراغات المفرّغة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-509"><img src="./assets/roster/509.jpg" alt="XXD Panel 509 · بطاقة معرض بالخط المرتعش" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-509"><strong>509</strong> · بطاقة معرض بالخط المرتعش</a><br><sub>يختزل عنصر صورتك إلى رسم صغير بخط واحد مرتعش على أرضية دافئة فاتحة، مع عنوان وملاحظات عرض بالقلم نفسه.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-510"><img src="./assets/roster/510.jpg" alt="XXD Panel 510 · كولاج القص النقطي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-510"><strong>510</strong> · كولاج القص النقطي</a><br><sub>يحوّل العنصر في صورتك إلى قصاصة نقطية بالأبيض والأسود مع أداة مرسومة باليد داخل كولاج باستيل مرح على أرضية بيضاء دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-511"><img src="./assets/roster/511.jpg" alt="XXD Panel 511 · خربشة قصاصات البوب" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-511"><strong>511</strong> · خربشة قصاصات البوب</a><br><sub>يحوّل عنصر صورتك إلى خربشات حبر أسود عريضة تتجمع فوق قصاصات مضلّعة زاهية على أرضية بيضاء دافئة.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-512"><img src="./assets/roster/512.jpg" alt="XXD Panel 512 · ظلّ ضبابي ووميض نجمي" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-512"><strong>512</strong> · ظلّ ضبابي ووميض نجمي</a><br><sub>يحوّل عنصر صورتك إلى ظلّ ضبابي مضيء على سواد خالص، يخترقه عمودياً وميض نجمي حادّ وزاهٍ.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-513"><img src="./assets/roster/513.jpg" alt="XXD Panel 513 · كولاج بوب بنقش الشطرنج" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-513"><strong>513</strong> · كولاج بوب بنقش الشطرنج</a><br><sub>يقصّ عنصر صورتك بواقعية فوق خلفية شطرنجية مزدوجة القوس على بياض ناصع، مع رسوم مسطحة وكتابة تشبه ملصقات الشارع.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-514"><img src="./assets/roster/514.jpg" alt="XXD Panel 514 · خربشات وشرائط منكسرة" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-514"><strong>514</strong> · خربشات وشرائط منكسرة</a><br><sub>يفكّك بؤرة صورتك إلى عقدة خربشات ملونة وسوداء، ويختصر الباقي في شرائط منكسرة وفراغ أبيض.</sub></td>
  </tr>
</table>

</details>

<!-- xxd-soldier-roster:end -->

## أسئلة شائعة

**هل يجب تثبيت كل الأساليب؟** لا. ثبّت ما يعجبك فقط. تُوصف الأساليب غير المثبّتة وتُقترح مع وسمها بأنها غير مثبّتة، وبعد تثبيتها يمكن صنع الصور بها.

**كيف يقرّر أي أسلوب يناسب؟** ينظر إلى ما في الصورة (العنصر والمشهد واللون والنص) وإلى الغرض والإحساس اللذين تصفهما، ويقارن ذلك بوصف كل أسلوب، ثم يخبرك بالسبب. ولا يخمّن الجنسية أو الذوق من مظهر الشخص.

**هل يمزج الأساليب؟** لا. كل صورة تذهب إلى أسلوب واحد، وتُرسم بالموجّه الأصلي لذلك الأسلوب.

**لماذا لا أستخدم الأسلوب مباشرة؟** إذا كنت تعرف الأسلوب الذي تريده فمهارته هي الأسرع. استخدم الفهرس حين لم تقرر بعد، أو تريد المقارنة، أو لديك مجلد كامل.

**هل تختلط الصور في الدفعة الواحدة؟** لا. تُولَّد كل صورة وحدها ولا تستعير ألوان صورة أخرى أو نصها أو تكوينها. وتُسأل عن الإعدادات مرة واحدة للدفعة كلها.

**إلى أين تذهب صوري؟** إلى نموذج الصور الذي يستخدمه وكيلك فقط. لا ترفع المهارة شيئاً إلى أي مكان آخر ولا تعرض العناوين أو المفاتيح.

## إعداد توليد الصور

تحتاج إلى واجهة متوافقة مع OpenAI تقدّم `gpt-image-2` (أو نموذجاً متوافقاً) ومفتاح API لها. الخطوات التالية تنشئ إعداداً منفصلاً ولا تمس إعدادات Codex:

```bash
mkdir -p ~/.xxd-imagegen
cat > ~/.xxd-imagegen/config.toml <<'EOF'
model_provider = "image"

[model_providers.image]
base_url = "https://api.openai.com/v1"   # or your compatible endpoint
env_key = "XXD_IMAGE_API_KEY"
EOF

# add to ~/.zshrc or ~/.bashrc so your agent can read them
echo 'export XXD_IMAGEGEN_CODEX_DIR=~/.xxd-imagegen' >> ~/.zshrc
echo 'export XXD_IMAGE_API_KEY=your-key' >> ~/.zshrc
```

أعد فتح الطرفية والوكيل، ثم تحقّق مرة واحدة من مجلد هذه المهارة:

```bash
python3 scripts/canonical/configured_imagegen.py probe
```

إذا ظهر `"ok":true` فقد نجح الإعداد. يعرض الفحص الجاهزية فقط ولا يطبع العنوان أو المفتاح. إذا كان Codex يولّد الصور أصلاً عبر واجهة متوافقة فلا حاجة إلى هذه الخطوة.

## المعاملات

يقبل الفهرس معاملات الصور نفسها التي يقبلها الأسلوب الواحد (`--mode` `--size` `--text` `--locale` `--wallpaper` `--out`) ويمرّرها كما هي إلى كل أسلوب؛ راجع قسم «المعاملات» في README أي أسلوب. ويقبل أيضاً `--prefs last|edit|new|off|clear` لاستخدام إعدادات المرة السابقة أو تعديلها أو تجاهلها. يُحفظ التخطيط والحجم وطريقة النص واللغة فقط، ولا تُحفظ الصور أو النصوص أو الأساليب المختارة أو المفاتيح.

## للمشرفين

يحتوي هذا المستودع أيضاً على القواعد والبرامج المشتركة بين العائلة كلها، ولكل مستودع أسلوب نسخة منها.

| الملف | الغرض |
|---|---|
| `references/soldier-runtime.md` | قواعد صنع الصور المشتركة بين كل الأساليب، تُزامَن إلى كل مستودع |
| `references/panel-catalog.md` | فهرس مرقّم للاقتراح والبحث، وليس موجّهاً لتوليد الصور |
| `references/readme-profile-guide.md` | طريقة كتابة `readme-profile.json` لأسلوب |
| `scripts/build_soldier_readme.py` | يولّد ملفات README الخمسة ووصف SKILL و`openai.yaml` من ملف الأسلوب |
| `scripts/build_general_readme.py` | يولّد هذه الصفحة وقائمة الأساليب |
| `scripts/soldier_runtime.py` | يزامن القواعد والبرامج المشتركة إلى كل مستودعات الأساليب ويفحصها |
| `scripts/readme_ads.py` | يفحص كتلة الإعلان في README الأساليب |
| `scripts/brief_intake.py` | يفحص الموجّه الأصلي لأسلوب جديد قبل بنائه (ينبّه فقط ولا يعدّل) |
| `scripts/unsplash_sample_sources.py` | يختار صور Unsplash للنماذج |

<!-- xxd-general-ads:start -->
## إعلان | خدمات XXD المدفوعة والعضوية

> **إشعار إعلاني وتجاري:** روابط رمز QR والعضوية والخدمات المدفوعة أدناه هي معلومات إعلانية من Xiaoxiaodong. المسح أو الشراء اختياري تماماً ولا يؤثر في الوصول إلى هذا المشروع أو استخدامه.


تشمل العضوية الموحدة بسعر 699 يواناً صينياً سنوياً جميع Skills الجنرالات، ولا يلزم شراء منفصل. [WeChat](https://xiaoxiaodong.pages.dev/assets/wechat-qr.png)

## ZSXQ + مكتبة الموجّهات للأعضاء + عضوية جميع مهارات القادة · 699 يواناً سنوياً

[ZSXQ](https://wx.zsxq.com/group/15554814142882) و[مكتبة موجّهات Xiaoxiaodong للأعضاء](https://vip.xiaoxiaodong.ai/) وعضوية جميع مهارات القادة هي منفعة عضوية واحدة: **دفعة سنوية واحدة تفعّل المزايا الثلاث كلها، ولا حاجة إلى الدفع أكثر من مرة.** بعد الاشتراك عبر ZSXQ، تواصل مع Xiaoxiaodong على WeChat للحصول على رمز استبدال لمكتبة موجّهات الأعضاء. وبعد الاشتراك مباشرةً عبر مكتبة الموجّهات، تواصل معه على WeChat للانضمام إلى ZSXQ وتفعيل عضوية جميع مهارات القادة.
<!-- xxd-general-ads:end -->

## الترخيص

**الاستخدام غير التجاري مجاني، والاستخدام التجاري يحتاج إلى إذن مستقل.** يخضع هذا المشروع (الـ Skill والموجّهات الأصلية والسكربتات والتوثيق) لترخيص [PolyForm Noncommercial 1.0.0](LICENSE). الشيفرة المصدرية متاحة للعموم، لكنه ليس مفتوح المصدر بتعريف OSI.

- **مجاناً:** الدراسة الشخصية والإبداع الهاوي؛ صنع صور من صورك الخاصة للاحتفاظ بها أو مشاركتها على حساباتك الشخصية (باستثناء الإعلانات والمحتوى المموّل والترويج للمنتجات)؛ التعديل وإعادة التوزيع لأغراض غير تجارية مع إرفاق LICENSE.
- **الاستخدام التجاري للأفراد يحتاج إلى إذن:** الأعمال المدفوعة للعملاء، ومحتوى الإعلانات والترويج، والسلع بكميات صغيرة، والدورات أو المجتمعات المدفوعة. يُمنح الإذن عادةً، والمرجع هو تأكيد المؤلف كتابةً.
- **المؤسسات يجب أن توقّع اتفاقية:** أي استخدام تجاري من شركة أو استوديو أو وكالة MCN أو علامة تجارية، بما في ذلك الاستخدام الداخلي، وأي دمج في تطبيق أو موقع أو SaaS أو API.
- **غير مرخّص:** إعادة بيع الـ Skills أو الموجّهات أو العينات، أو إعادة تسميتها أو تغليفها ونشرها.
- عضوية Xiaoxiaodong لا تتضمن ترخيصاً تجارياً. الصور الأصلية في العينات ملك لمصوّريها، وتُعرض للتوضيح فقط.

للتقديم، أضف Xiaoxiaodong على WeChat واكتب «ترخيص تجاري». الشروط الكاملة ورمز QR في [الترخيص التجاري](COMMERCIAL.md) (بالصينية والإنجليزية).

</div>
