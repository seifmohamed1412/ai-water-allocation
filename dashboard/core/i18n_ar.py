"""Arabic texts for core/i18n.py. The key is the English text used in the templates and in app.py."""

MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
CROPS = {"cotton": "القطن", "maize": "الذرة", "potato": "البطاطس", "rice": "الأرز", "tomato": "الطماطم", "wheat": "القمح"}
STAGES = {"initial": "المرحلة الأولية", "development": "مرحلة النمو", "mid": "مرحلة منتصف الموسم", "late": "مرحلة نهاية الموسم"}
LOCATIONS = {"Tanta": "طنطا", "Damanhour": "دمنهور", "Zagazig": "الزقازيق", "Giza": "الجيزة", "Fayoum": "الفيوم",
             "Minya": "المنيا", "Assiut": "أسيوط", "Sohag": "سوهاج", "Qena": "قنا", "Aswan": "أسوان"}
GOVERNORATES = {"Gharbia": "الغربية", "Beheira": "البحيرة", "Sharqia": "الشرقية", "Giza": "الجيزة", "Fayoum": "الفيوم",
                "Minya": "المنيا", "Assiut": "أسيوط", "Sohag": "سوهاج", "Qena": "قنا", "Aswan": "أسوان"}

ARABIC = {
    # navigation and layout
    "AI Water Allocation": "تخصيص المياه بالذكاء الاصطناعي",
    "Smart Irrigation Prototype": "نموذج أولي للري الذكي",
    "Location": "الموقع", "Not selected": "لم يتم الاختيار", "Language": "اللغة", "Pages": "الصفحات",
    "Overview": "نظرة عامة", "Fields & inputs": "الحقول والمدخلات", "Water allocation": "تخصيص المياه",
    "Compare scenarios": "مقارنة السيناريوهات", "Economics": "الاقتصاديات", "Image analysis": "تحليل الصور",
    "Model evaluation": "تقييم النموذج", 
    "Fields & Inputs": "الحقول والمدخلات", "Water Allocation": "تخصيص المياه", "Compare Scenarios": "مقارنة السيناريوهات",
    "Image Analysis": "تحليل الصور", "Model Evaluation": "تقييم النموذج", "About & Limitations": "حول المشروع وحدوده",
    "Date": "التاريخ", "Scenario": "السيناريو", "Fields": "الحقول", "No data entered yet": "لم يتم إدخال بيانات بعد",
    "Change inputs": "تعديل المدخلات", "Field {key}": "الحقل {key}", 
    " to ": "إلى",
    "Latest data, {date}": "أحدث بيانات، {date}", "Latest available day": "آخر يوم متاح",
    # units
    "L": "لتر", "L/day": "لتر/يوم", "mm/day": "مم/يوم", "m²": "م²", "EGP": "ج.م", "EGP/day": "ج.م/يوم", "EGP/m³": "ج.م/م³",
    # shared
    "High": "عالية", "Medium": "متوسطة", "Low": "منخفضة",
    "Full (100%)": "كامل (100%)", "Normal (80%)": "عادي (80%)", "Drought (50%)": "جفاف (50%)", "Custom": "مخصص",
    "Required water": "المياه المطلوبة", "Model prediction × area": "تنبؤ النموذج × المساحة",
    "Water available": "المياه المتاحة", "Allocated": "المخصص", "Unmet demand": "الاحتياج غير الملبّى",
    "Water cost": "تكلفة المياه", "{pct}% of required": "{pct}% من المطلوب", "{pct}% of available": "{pct}% من المتاح",
    "At assumed {price} EGP per litre": "بسعر مفترض {price} ج.م للتر",
    "No selected crop has data on this date. Change the date or the crops on <strong>Fields &amp; inputs</strong>.":
        "لا توجد بيانات لأي من المحاصيل المختارة في هذا التاريخ. غيّر التاريخ أو المحاصيل من صفحة <strong>الحقول والمدخلات</strong>.",
    "Choose your location and date, then enter the crop and area of at least one field. Your results appear here.":
        "اختر الموقع والتاريخ، ثم أدخل المحصول والمساحة لحقل واحد على الأقل. ستظهر نتائجك هنا.",
    "Enter your data": "أدخل بياناتك",
    # fields page
    "1. Location & Date": "1. الموقع والتاريخ", "2. Fields": "2. الحقول", "3. Weather of the previous 7 days": "3. طقس الأيام السبعة السابقة",
    "Latest day uses live weather. A past date uses the team's data ({start} to {end}).":
        "وضع آخر يوم يستخدم طقساً حياً. أما التاريخ السابق فيستخدم بيانات الفريق ({start} إلى {end}).",
    "Choose a location": "اختر الموقع", "Day": "اليوم", "Latest day (live NASA POWER weather)": "آخر يوم (طقس حي من NASA POWER)",
    "Past date": "تاريخ سابق",
    "Enter at least one field and leave unused ones empty. Growth stage comes from the crop calendar for the chosen day.":
        "أدخل حقلاً واحداً على الأقل واترك الحقول غير المستخدمة فارغة. تُحدَّد مرحلة النمو من التقويم الزراعي لليوم المختار.",
    "Crop": "المحصول", "Choose a crop": "اختر المحصول", "Area (m²)": "المساحة (م²)",
    "{stage} · {dap} days after planting": "{stage} · {dap} يوماً بعد الزراعة",
    "Off season: assumed stage": "خارج الموسم: المرحلة مفترضة",
    "<strong>{name} ({crop})</strong> is outside its usual season on this date, so the estimate assumes the crop is at its mid-season stage ({dap} days after planting).":
        "<strong>{name} ({crop})</strong> خارج موسمه المعتاد في هذا التاريخ، لذلك يفترض التقدير أن المحصول في مرحلة منتصف الموسم ({dap} يوماً بعد الزراعة).",
    "Growth stage appears after you apply your inputs": "تظهر مرحلة النمو بعد تطبيق المدخلات", "Apply inputs": "تطبيق المدخلات",
    "NASA POWER, live": "NASA POWER، بيانات حية", "NASA POWER data as prepared by the team": "بيانات NASA POWER كما أعدها الفريق",
    "Temp (°C)": "الحرارة (°م)", "RH (%)": "الرطوبة النسبية (%)", "Solar (MJ/m²)": "الإشعاع الشمسي (ميجاجول/م²)",
    "Wind (m/s)": "الرياح (م/ث)", "Rain (mm)": "المطر (مم)", "ET₀ (mm)": "ET₀ (مم)",
    "The same NASA POWER source the model learned from. Reference evaporation (ET₀) is calculated here with FAO-56, as in the team's dataset.":
        "هو نفس مصدر NASA POWER الذي تعلّم منه النموذج. يُحسب هنا التبخر المرجعي (ET₀) بطريقة FAO-56 كما في بيانات الفريق.",
    "A dash means the prepared data has no row for that day at this location.": "الشرطة تعني أن البيانات المُعدّة ليس فيها سجل لذلك اليوم في هذا الموقع.",
    "Choose a location to see the weather.": "اختر الموقع لعرض الطقس.", "Choose a location and date to see the weather.": "اختر الموقع والتاريخ لعرض الطقس.",
    "Predicted Daily Requirements": "الاحتياج اليومي المتوقع", "Extra Trees model · 1 mm on 1 m² = 1 litre": "نموذج Extra Trees · 1 مم على 1 م² = 1 لتر",
    "Total requirement": "إجمالي الاحتياج", "The predictions appear after you apply your inputs.": "تظهر التنبؤات بعد تطبيق المدخلات.",
    "Field / stage": "الحقل / المرحلة", "Why this requirement?": "لماذا هذا الاحتياج؟",
    "How the prediction moves compared with the same crop's average training values for each factor":
        "كيف يتغير التنبؤ مقارنةً بمتوسط قيم التدريب لنفس المحصول عند كل عامل",
    "Each factor is changed on its own, so the values do not add up to the prediction. They describe the model, not cause and effect in the field. Soil moisture is not a model input.":
        "يُغيَّر كل عامل على حدة، لذلك لا يساوي مجموع القيم التنبؤ. هذه القيم تصف سلوك النموذج وليست سبباً ونتيجة في الحقل. رطوبة التربة ليست من مدخلات النموذج.",
    "ET0 (evaporative demand)": "ET0 (الطلب التبخري)", "Growth stage and Kc": "مرحلة النمو و Kc", "Temperature": "درجة الحرارة",
    "Relative humidity": "الرطوبة النسبية", "Solar radiation": "الإشعاع الشمسي", "Wind speed": "سرعة الرياح", "Rainfall": "الأمطار",
    "Crop, season and location": "المحصول والموسم والموقع",
    # overview / allocation
    "Water per Field": "المياه لكل حقل", "Allocated against required, litres per day": "المخصص مقابل المطلوب، لتر في اليوم",
    "Required": "المطلوب", "Irrigation Sequence": "ترتيب الري", "Fields are prioritized according to predicted need per m²": "الحقل الأعلى احتياجاً للمتر المربع يُروى أولاً",
    "Allocation": "التخصيص", "Start time": "وقت البدء", "Fulfilment": "نسبة التلبية",
    "Available water scenario": "سيناريو المياه المتاحة", "Custom supply (litres)": "كمية مخصصة (لتر)", "Allocate": "خصّص",
    "Required vs Allocated Water": "المياه المطلوبة مقابل المخصصة", "Litres per field for one day": "لتر لكل حقل ليوم واحد",
    "{pct}% fulfilled": "تمت تلبية {pct}%", "Req": "مطلوب", "Alloc": "مخصص",
    "Detailed Allocation Plan": "خطة التخصيص التفصيلية", "Per-field allocation results": "مرتبة بحسب ترتيب ري الحقول",
    "Download plan (CSV)": "تنزيل الخطة (CSV)", "Field": "الحقل", "Crop & area": "المحصول والمساحة", "Req (L)": "مطلوب (لتر)",
    "Alloc (L)": "مخصص (لتر)", "Priority": "الأولوية", "Start": "البدء", "All fields": "كل الحقول", "overall": "إجمالاً",
    "{amount} L of the supply is not needed today.": "{amount} لتر من الكمية المتاحة غير مطلوبة اليوم.",
    "Weighted progressive filling": "قاعدة الأولوية",
    "Water is distributed through weighted progressive filling. Priority weights are High = 3, Medium = 2, and Low = 1. Each field receives no more than its predicted requirement, and total allocation cannot exceed the available supply.":
        "تُوزَّع المياه باستخدام التوزيع التدريجي الموزون. أوزان الأولوية هي: مرتفعة = 3، ومتوسطة = 2، ومنخفضة = 1. ولا يتجاوز تخصيص أي حقل احتياجه المتوقع، كما لا يتجاوز إجمالي التخصيص كمية المياه المتاحة.",
    "Priority levels": "مستويات الأولوية",
    "High: {high} mm/day or more. Medium: {medium} to below {high}. Low: below {medium}. No minimum share is guaranteed to a field.":
        "عالية: {high} مم/يوم أو أكثر. متوسطة: من {medium} إلى أقل من {high}. منخفضة: أقل من {medium}. لا يُضمن حد أدنى من الكمية لأي حقل.",
    "Decision-support prototype": "نموذج أولي لدعم القرار",
    "Start times are fixed 30-minute slots in serving order. They are not calculated from pump capacity or canal rotation.":
        "أوقات البدء فترات ثابتة مدة كل منها 30 دقيقة بحسب ترتيب الري. ولا تُحسب من طاقة المضخة أو دورة الترع.",
    # compare
    "Priority-based allocation against a uniform split": "التخصيص بالأولوية مقابل التوزيع المتساوي",
    "High-Priority Fields: Share of Need Met": "الحقول عالية الأولوية: نسبة الاحتياج الملبّى",
    "Water given to High priority fields as a share of what they need.": "المياه الممنوحة للحقول عالية الأولوية كنسبة من احتياجها.",
    "Worst-Off Field: Share of Need Met": "الحقل الأسوأ حالاً: نسبة الاحتياج الملبّى", "The lowest fulfilment among all fields.": "أقل نسبة تلبية بين كل الحقول.",
    "Priority-based": "بالأولوية", "Uniform split": "توزيع متساوٍ", "Uniform": "متساوٍ",
    "No field reaches {high} mm/day on this date, so there is no High priority field.": "لا يصل أي حقل إلى {high} مم/يوم في هذا التاريخ، فلا يوجد حقل عالي الأولوية.",
    "Scenario by Scenario": "سيناريو بسيناريو", "Both methods receive the same supply": "الطريقتان تحصلان على نفس الكمية", "Export CSV": "تصدير CSV",
    "Supply (L)": "الكمية (لتر)", "Method": "الطريقة", "High-priority met": "الأولوية العالية الملبّاة", "Worst-off met": "الحقل الأسوأ الملبّى",
    "Fields fully met": "حقول ملبّاة بالكامل", "Unmet (L)": "غير ملبّى (لتر)", "Water cost (EGP)": "تكلفة المياه (ج.م)",
    # economics
    "Daily water cost": "تكلفة المياه اليومية", "{amount} L allocated": "{amount} لتر مخصص", "Assumed water price": "سعر المياه المفترض",
    "{price} EGP per litre": "{price} ج.م للتر", "Cost to meet full need": "تكلفة تلبية الاحتياج كاملاً", "{amount} L required": "{amount} لتر مطلوب",
    "Cost of unmet water": "تكلفة المياه غير الملبّاة", "Not spent, because it is not supplied": "لا تُنفق لأنها لا تُورَّد",
    "Water Cost per Field": "تكلفة المياه لكل حقل", "Priority-based plan against a uniform split of the same supply": "الخطة بالأولوية مقابل التوزيع المتساوي لنفس الكمية",
    "No active field on this date.": "لا يوجد حقل نشط في هذا التاريخ.", "Price Assumption": "افتراض السعر",
    "Water price (EGP per litre)": "سعر المياه (ج.م للتر)", "Recalculate": "إعادة الحساب", "Reset to 0.01": "إعادة الضبط إلى 0.01",
    "The default comes from the team's optimization script. <strong>It is an assumption, not an official tariff.</strong>":
        "القيمة الافتراضية من سكربت التحسين الخاص بالفريق. <strong>وهي افتراض وليست تعرفة رسمية.</strong>",
    "Per-Field Cost Breakdown": "تفصيل التكلفة لكل حقل", "Scenario: {name}": "السيناريو: {name}",
    "Allocated (L)": "المخصص (لتر)", "Cost per feddan (EGP)": "التكلفة لكل فدان (ج.م)", "Uniform split (EGP)": "التوزيع المتساوي (ج.م)",
    "Difference (EGP)": "الفرق (ج.م)", "Total": "الإجمالي",
    "1 feddan = 4,200 m². Electricity, pumping, labour, yield, revenue and profit are not shown because the project has no data for them.":
        "1 فدان = 4,200 م². لا تُعرض الكهرباء والضخ والعمالة والمحصول والإيراد والربح لأن المشروع لا يملك بيانات عنها.",
    # image
    "Fresh / rotten fruit detection · YOLO11n computer vision model": "كشف الفاكهة الطازجة والفاسدة · نموذج الرؤية الحاسوبية YOLO11n",
    "The model recognises only <strong>apples, bananas and oranges</strong>, each fresh or rotten. It does not measure crop water stress, and its result is not used in the water allocation.":
        "يتعرف النموذج فقط على <strong>التفاح والموز والبرتقال</strong>، طازجاً أو فاسداً. وهو لا يقيس الإجهاد المائي للمحاصيل، ولا تُستخدم نتيجته في تخصيص المياه.",
    "Upload & Preview": "الرفع والمعاينة", "JPG, PNG or WEBP, up to 4 MB. The photo is not saved.": "JPG أو PNG أو WEBP حتى 4 ميجابايت. لا يتم حفظ الصورة.",
    "Fruit photo": "صورة فاكهة", "Analyse image": "تحليل الصورة", "Uploaded photo with detected fruit outlined": "الصورة المرفوعة مع تحديد الفاكهة المكتشفة",
    "Detection Results": "نتائج الكشف", "Detections with confidence of at least 25%": "عمليات كشف بثقة 25% أو أكثر",
    "Upload a photo to see results.": "ارفع صورة لعرض النتائج.", "No apple, banana or orange was detected.": "لم يُكتشف تفاح أو موز أو برتقال.",
    "Fresh": "طازج", "Rotten": "فاسد", "{pct}% confidence": "ثقة {pct}%",
    "Fresh apple": "تفاح طازج", "Fresh banana": "موز طازج", "Fresh orange": "برتقال طازج",
    "Rotten apple": "تفاح فاسد", "Rotten banana": "موز فاسد", "Rotten orange": "برتقال فاسد",
    # evaluation
    "Water requirement model and fruit detection model": "نموذج الاحتياج المائي ونموذج كشف الفاكهة",
    "Water Requirement Model": "نموذج الاحتياج المائي", "Image Model": "نموذج الصور",
    "Scores show how well the model reproduces the dataset's irrigation calculation (FAO-56: Kc × ET₀ minus effective rain), <strong>not accuracy against field measurements</strong>.":
        "تبيّن الدرجات مدى تطابق النموذج مع حساب الري في البيانات (FAO-56: Kc × ET₀ مطروحاً منه المطر الفعّال)، <strong>وليست دقة مقارنةً بقياسات الحقل</strong>.",
    "MAE (mean absolute error)": "MAE (متوسط الخطأ المطلق)", "Test set, {n} rows": "مجموعة الاختبار، {n} صف",
    "RMSE (root mean square error)": "RMSE (جذر متوسط مربع الخطأ)", "Penalises large errors more": "يعاقب الأخطاء الكبيرة أكثر",
    "R² (variance explained)": "R² (التباين المفسَّر)", "Against the calculated target": "مقابل الهدف المحسوب",
    "Benchmark Comparison": "مقارنة النماذج", "Train {train} rows (2015–2021) · validation {valid} (2022) · test {test} (2023–2024)":
        "التدريب {train} صف (2015–2021) · التحقق {valid} (2022) · الاختبار {test} (2023–2024)",
    "Model": "النموذج", "Split": "المجموعة", "MAE (mm/day)": "MAE (مم/يوم)", "RMSE (mm/day)": "RMSE (مم/يوم)",
    "Extra Trees, small (used)": "Extra Trees صغير (المستخدم)", "Extra Trees, team's full size": "Extra Trees بحجم الفريق الكامل",
    "Random Forest": "Random Forest", "Mean of training data": "متوسط بيانات التدريب", "Previous day's value": "قيمة اليوم السابق",
    "Validation": "التحقق", "Test": "الاختبار",
    "The model used here has {trees} trees with at least {leaf} samples per leaf, chosen on the validation year so it stays small enough for free hosting. The team's full-size model reported test MAE {mae}, RMSE {rmse}, R² {r2}.":
        "النموذج المستخدم هنا فيه {trees} شجرة وبحد أدنى {leaf} عينات في كل ورقة، واختير على سنة التحقق ليبقى صغيراً بما يكفي للاستضافة المجانية. أما نموذج الفريق الكامل فسجّل في الاختبار MAE {mae} وRMSE {rmse} وR² {r2}.",
    "Error by Crop": "الخطأ لكل محصول", "Test MAE, mm/day": "MAE في الاختبار، مم/يوم", "{n} rows": "{n} صف",
    "Feature Importance": "أهمية العوامل", "Extra Trees importance, grouped": "أهمية Extra Trees، مجمّعة",
    "Kc and ET₀ are part of the formula that creates the target, which helps explain their weight and the high scores.":
        "Kc وET₀ جزء من المعادلة التي تُنتج الهدف، وهذا يفسّر وزنهما والدرجات المرتفعة.",
    "Predicted vs Calculated": "المتوقع مقابل المحسوب", "{n} evenly spaced test rows": "{n} صفاً من الاختبار متباعدة بانتظام",
    "Scatter plot of predicted against calculated irrigation requirement": "مخطط انتشار لاحتياج الري المتوقع مقابل المحسوب",
    "Calculated (mm/day)": "المحسوب (مم/يوم)", "Predicted (mm/day)": "المتوقع (مم/يوم)", "The dashed line marks perfect agreement.": "الخط المتقطع يمثل التطابق التام.",
    "These are <strong>validation-set</strong> results from the training run (epoch {epoch} of {epochs}). The repository has no test-set evaluation. Images are fruit photos, not field imagery.":
        "هذه نتائج <strong>مجموعة التحقق</strong> من تشغيل التدريب (الحقبة {epoch} من {epochs}). لا يوجد في المستودع تقييم على مجموعة اختبار. الصور صور فاكهة وليست صور حقول.",
    "Precision": "الدقة (Precision)", "Recall": "الاستدعاء (Recall)", "Validation, stricter overlap": "التحقق، بتداخل أكثر صرامة",
    "Confusion matrix (normalised)": "مصفوفة الالتباس (معيّرة)", "Precision–recall curve": "منحنى الدقة والاستدعاء",
    "Training curves": "منحنيات التدريب", "Sample validation predictions": "عيّنة من تنبؤات التحقق",
    # about
    "Method, data sources and what the numbers can and cannot tell you": "المنهج ومصادر البيانات وما تقوله الأرقام وما لا تقوله",
    "Project Overview": "نظرة على المشروع",
    "<strong class=\"text-primary\">AI Water Allocation</strong> is an agricultural decision-support prototype that aims to help farmers use irrigation water more efficiently. It combines crop and weather data, a machine-learning estimate of water requirement, an allocation rule for limited water, a fruit-condition image model and this dashboard.":
        "<strong class=\"text-primary\">تخصيص المياه بالذكاء الاصطناعي</strong> نموذج أولي لدعم القرار الزراعي يهدف إلى مساعدة المزارعين على استخدام مياه الري بكفاءة أكبر. يجمع بين بيانات المحاصيل والطقس، وتقدير الاحتياج المائي بالتعلم الآلي، وقاعدة لتخصيص المياه المحدودة، ونموذج صور لحالة الفاكهة، وهذه اللوحة.",
    "Workflow": "مسار العمل", "Weather & crop data": "بيانات الطقس والمحاصيل",
    "Daily NASA POWER weather for {n} locations in Egypt, 2015–2024, with FAO-56 crop coefficients for six crops. The latest-day mode reads the same source live.":
        "طقس يومي من NASA POWER لـ {n} مواقع في مصر من 2015 إلى 2024، مع معاملات المحاصيل FAO-56 لستة محاصيل. ويقرأ وضع آخر يوم من نفس المصدر مباشرة.",
    "Requirement prediction": "تنبؤ الاحتياج",
    "An Extra Trees model uses {n} inputs, including recent weather, crop stage and Kc, to predict mm/day.":
        "يستخدم نموذج Extra Trees عدد {n} مدخلاً، منها الطقس الأخير ومرحلة المحصول وKc، للتنبؤ بالمم/يوم.",
    "Fields are served in order of predicted need per m²; a shortage is shared among the fields not yet filled.":
        "تُروى الحقول بترتيب الاحتياج المتوقع للمتر المربع، ويُوزَّع النقص على الحقول التي لم تُلبَّ بعد.",
    "Irrigation plan": "خطة الري", "Litres, priority, start time and water cost per field, downloadable as CSV.": "اللترات والأولوية ووقت البدء وتكلفة المياه لكل حقل، قابلة للتنزيل بصيغة CSV.",
    "How the Target Is Calculated": "كيف يُحسب الهدف", "FAO-56 Penman–Monteith reference evapotranspiration": "التبخر-نتح المرجعي بطريقة FAO-56 Penman–Monteith",
    "Data: NASA POWER weather and FAO-56 crop tables. Fruit images: Roboflow \"Fruits Fresh and Rotten\" v3, CC BY 4.0.":
        "البيانات: طقس NASA POWER وجداول المحاصيل FAO-56. صور الفاكهة: Roboflow «Fruits Fresh and Rotten» v3، رخصة CC BY 4.0.",
    "Known Limitations": "القيود المعروفة", "Calculated target": "هدف محسوب",
    "No measured irrigation data was available. Model scores show agreement with a formula.": "لم تتوفر بيانات ري مقيسة. تبيّن درجات النموذج مدى تطابقه مع معادلة.",
    "Latest day is a few days old": "آخر يوم عمره بضعة أيام",
    "NASA POWER publishes with a delay, so the latest-day mode predicts for the day after the newest complete week of data, usually several days ago. Past dates use the team's prepared data, {start} to {end}. Predictions describe recent days, not a forecast.":
        "تنشر NASA POWER بياناتها بتأخير، لذلك يتنبأ وضع آخر يوم لليوم التالي لأحدث أسبوع كامل من البيانات، وغالباً قبل عدة أيام. أما التواريخ السابقة فتستخدم بيانات الفريق المُعدّة من {start} إلى {end}. التنبؤات تصف أياماً حديثة وليست توقعاً للمستقبل.",
    "Crops outside their season": "محاصيل خارج موسمها",
    "A crop outside its usual season is calculated as if it were at the middle of its season, because no real planting date is entered. This lets every crop be tested; it is an assumption, not a measurement.":
        "يُحسب المحصول الواقع خارج موسمه المعتاد كأنه في منتصف موسمه، لأن موعد الزراعة الفعلي غير مُدخَل. هذا يتيح تجربة كل المحاصيل، وهو افتراض وليس قياساً.",
    "Preliminary crop values": "قيم محاصيل أولية", "The data owner lists Kc values, stage lengths and planting dates as initial values that still need review.":
        "يذكر صاحب البيانات أن قيم Kc وأطوال المراحل ومواعيد الزراعة قيم أولية ما زالت تحتاج مراجعة.",
    "Weather resolution": "دقة بيانات الطقس", "NASA POWER is a coarse grid and has not yet been compared with ground stations.":
        "NASA POWER شبكة بيانات واسعة الخلايا ولم تُقارن بعد بمحطات أرضية.",
    "Not modelled": "غير مشمول في النموذج", "Soil moisture, conveyance losses, pump capacity, yield and revenue.": "رطوبة التربة وفواقد النقل وطاقة المضخة والمحصول والإيراد.",
    "No proven savings": "لا توفير مثبت", "The allocation redistributes a limited supply. It has not been shown to save water or raise yield.":
        "يعيد التخصيص توزيع كمية محدودة. ولم يثبت أنه يوفر المياه أو يزيد المحصول.",
    "Advisory only": "استرشادي فقط", "Nothing here controls irrigation equipment.": "لا شيء هنا يتحكم في معدات الري.", 
    "About": "حول المشروع", "About the Project": "حول المشروع",
    "Method, data sources and scope of the dashboard": "المنهج ومصادر البيانات ونطاق اللوحة",
    "Locations in Egypt": "مواقع في مصر", "Crops": "المحاصيل", "Model inputs": "مدخلات النموذج",
    "Test MAE (mm/day)": "MAE في الاختبار (مم/يوم)", "Test R²": "R² في الاختبار",
    "<strong class=\"text-primary\">AI Water Allocation</strong> is an agricultural decision-support system that helps farmers use irrigation water more efficiently. It combines crop and weather data, a machine-learning estimate of each field's water requirement, a priority-based allocation of limited water, a fruit-condition image model and this dashboard.":
        "<strong class=\"text-primary\">تخصيص المياه بالذكاء الاصطناعي</strong> نظام لدعم القرار الزراعي يساعد المزارعين على استخدام مياه الري بكفاءة أكبر. يجمع بين بيانات المحاصيل والطقس، وتقدير الاحتياج المائي لكل حقل بالتعلم الآلي، وتخصيص المياه المحدودة بحسب الأولوية، ونموذج صور لحالة الفاكهة، وهذه اللوحة.",
    "The model learns this irrigation requirement from the weather, crop stage and location, so the scores on the Model evaluation page measure agreement with the FAO-56 calculation.":
        "يتعلم النموذج هذا الاحتياج من الطقس ومرحلة المحصول والموقع، لذلك تقيس الدرجات في صفحة تقييم النموذج مدى التطابق مع حساب FAO-56.",
    "Data & Models": "البيانات والنماذج", "Component": "المكوّن", "Role": "الدور",
    "Daily weather: temperature, humidity, solar radiation, wind and rain. Live for the latest day, 2015–2024 for history.":
        "الطقس اليومي: الحرارة والرطوبة والإشعاع الشمسي والرياح والمطر. حي لآخر يوم، ومن 2015 إلى 2024 للتاريخ.",
    "FAO-56": "FAO-56", "Crop coefficients (Kc), growth stages and reference evapotranspiration.": "معاملات المحاصيل (Kc) ومراحل النمو والتبخر-نتح المرجعي.",
    "Predicts the daily water requirement in mm/day from the {n} inputs.": "يتنبأ بالاحتياج المائي اليومي بالمم/يوم من {n} مدخلاً.",
    "Priority allocation": "التخصيص بالأولوية", "Serves fields by predicted need per m² and shares any shortage.": "يروي الحقول بحسب الاحتياج المتوقع للمتر المربع ويوزّع أي نقص.",
    "Detects fresh and rotten apples, bananas and oranges in a photo.": "يكشف التفاح والموز والبرتقال الطازج والفاسد في الصورة.",
    "Fruit images": "صور الفاكهة", "Roboflow \"Fruits Fresh and Rotten\" v3, CC BY 4.0.": "Roboflow «Fruits Fresh and Rotten» v3، رخصة CC BY 4.0.",
    "Scope & Assumptions": "النطاق والافتراضات", "Intended use": "الاستخدام المقصود",
    "A decision-support tool: it estimates requirements and proposes an allocation plan. It does not control irrigation equipment.":
        "أداة لدعم القرار: تقدّر الاحتياجات وتقترح خطة تخصيص، ولا تتحكم في معدات الري.",
    "Data currency": "حداثة البيانات",
    "NASA POWER publishes with a delay, so the latest-day mode predicts for the day after the newest complete week of data. Past dates use the prepared data, {start} to {end}.":
        "تنشر NASA POWER بياناتها بتأخير، لذلك يتنبأ وضع آخر يوم لليوم التالي لأحدث أسبوع كامل من البيانات. أما التواريخ السابقة فتستخدم البيانات المُعدّة من {start} إلى {end}.",
    "A crop outside its usual season is calculated at the middle of its season, so every crop can be explored without a planting date.":
        "يُحسب المحصول الواقع خارج موسمه المعتاد عند منتصف موسمه، فيمكن تجربة كل المحاصيل دون موعد زراعة.",
    "Crop parameters": "معاملات المحاصيل",
    "Kc values, stage lengths and planting dates follow the project's crop calendar and can be refined as field data becomes available.":
        "تتبع قيم Kc وأطوال المراحل ومواعيد الزراعة التقويم الزراعي للمشروع، ويمكن تحسينها عند توفر بيانات الحقل.",
    "Evaluation basis": "أساس التقييم", "Scores measure agreement with the FAO-56 irrigation calculation used as the training target.":
        "تقيس الدرجات التطابق مع حساب الري FAO-56 المستخدم كهدف للتدريب.",
    "Next Steps": "الخطوات القادمة", "Field validation": "التحقق الميداني",
    "Compare predictions with measured irrigation and ground weather stations.": "مقارنة التنبؤات بالري المقيس ومحطات الطقس الأرضية.",
    "Richer scheduling": "جدولة أدق", "Add soil moisture, pump capacity and canal rotation to the start times.": "إضافة رطوبة التربة وطاقة المضخة ودورة الترع إلى أوقات البدء.",
    "Economics": "الاقتصاديات", "Extend the cost view with electricity, labour, yield and revenue.": "توسيع عرض التكلفة ليشمل الكهرباء والعمالة والمحصول والإيراد.",
    "Planting dates": "مواعيد الزراعة", "Let each field carry its own planting date.": "إتاحة موعد زراعة خاص بكل حقل.",
    "Image model": "نموذج الصور", "Extend detection to more crops and field imagery.": "توسيع الكشف ليشمل محاصيل أكثر وصور الحقول.",
    # messages from app.py
    "Unknown location. Choose one from the list.": "موقع غير معروف. اختر موقعاً من القائمة.", "Choose a location.": "اختر الموقع.",
    "Date must be between {start} and {end}.": "يجب أن يكون التاريخ بين {start} و{end}.", "Choose a date.": "اختر التاريخ.",
    "Field {key}: unsupported crop. Choose one from the list.": "الحقل {key}: محصول غير مدعوم. اختر محصولاً من القائمة.",
    "Field {key} area (m²)": "مساحة الحقل {key} (م²)", "Field {key}: choose a crop.": "الحقل {key}: اختر المحصول.",
    "Field {key}: enter the area.": "الحقل {key}: أدخل المساحة.", "Enter the crop and area of at least one field.": "أدخل المحصول والمساحة لحقل واحد على الأقل.",
    "Available water (litres)": "المياه المتاحة (لتر)",
    "{label} must be a number between {low:,g} and {high:,g}.": "يجب أن تكون قيمة {label} رقماً بين {low:,g} و{high:,g}.",
    "The default was used.": "تم استخدام القيمة الافتراضية.",
    "Live weather is not available: {error} Try again in a minute, or use a past date.": "الطقس الحي غير متاح: {error} حاول مرة أخرى بعد دقيقة، أو استخدم تاريخاً سابقاً.",
    "Live weather is not available: {error}": "الطقس الحي غير متاح: {error}",
    "the weather service did not answer.": "خدمة الطقس لم تردّ.", "the weather service sent an unexpected answer.": "خدمة الطقس أرسلت ردّاً غير متوقع.",
    "NASA POWER has no recent complete week for this location.": "لا يوجد في NASA POWER أسبوع كامل حديث لهذا الموقع.",
    "Latest complete day published by NASA POWER: {date}. The requirement is predicted for the day after.":
        "آخر يوم كامل نشرته NASA POWER: {date}. ويُتنبأ بالاحتياج لليوم التالي له.",
    "Choose an image first.": "اختر صورة أولاً.", "This file could not be read as an image. Use a JPG, PNG or WEBP photo.": "تعذّرت قراءة هذا الملف كصورة. استخدم صورة JPG أو PNG أو WEBP.",
    "The image is larger than 4 MB. Choose a smaller one.": "حجم الصورة أكبر من 4 ميجابايت. اختر صورة أصغر.",


    # Dashboard updates: allocation, economics, and model evaluation
    "Actual Model Details": "\u062a\u0641\u0627\u0635\u064a\u0644 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0627\u0644\u0641\u0639\u0644\u064a",
    "Available water": "\u0627\u0644\u0645\u064a\u0627\u0647 \u0627\u0644\u0645\u062a\u0627\u062d\u0629",
    "Best training epoch": "\u0623\u0641\u0636\u0644 \u062d\u0642\u0628\u0629 \u062a\u062f\u0631\u064a\u0628",
    "Bounding-box Detection": "\u0627\u0643\u062a\u0634\u0627\u0641 \u0627\u0644\u0635\u0646\u0627\u062f\u064a\u0642 \u0627\u0644\u0645\u062d\u064a\u0637\u0629",
    "Cost inputs are unavailable": "\u0628\u064a\u0627\u0646\u0627\u062a \u0627\u0644\u062a\u0643\u0644\u0641\u0629 \u063a\u064a\u0631 \u0645\u062a\u0627\u062d\u0629",
    "Evaluation of the model currently used by the dashboard": "\u062a\u0642\u064a\u064a\u0645 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0627\u0644\u0645\u0633\u062a\u062e\u062f\u0645 \u062d\u0627\u0644\u064a\u064b\u0627 \u0641\u064a \u0644\u0648\u062d\u0629 \u0627\u0644\u062a\u062d\u0643\u0645",
    "Evaluation results from the deployed water and computer vision models": "\u0646\u062a\u0627\u0626\u062c \u062a\u0642\u064a\u064a\u0645 \u0646\u0645\u0627\u0630\u062c \u0627\u0644\u0645\u064a\u0627\u0647 \u0648\u0627\u0644\u0631\u0624\u064a\u0629 \u0627\u0644\u062d\u0627\u0633\u0648\u0628\u064a\u0629 \u0627\u0644\u0645\u0634\u063a\u0651\u0644\u0629",
    "Fruit freshness classification and instance segmentation": "\u062a\u0635\u0646\u064a\u0641 \u0646\u0636\u0627\u0631\u0629 \u0627\u0644\u0641\u0627\u0643\u0647\u0629 \u0648\u062a\u062c\u0632\u064a\u0626\u062a\u0647\u0627 \u0643\u0643\u0627\u0626\u0646\u0627\u062a \u0645\u0646\u0641\u0635\u0644\u0629",
    "Input features": "\u0627\u0644\u0633\u0645\u0627\u062a \u0627\u0644\u0645\u062f\u062e\u0644\u0629",
    "Instance Segmentation": "\u062a\u062c\u0632\u0626\u0629 \u0627\u0644\u0643\u0627\u0626\u0646\u0627\u062a",
    "Mean absolute error \u00b7 {n} test rows": "\u0645\u062a\u0648\u0633\u0637 \u0627\u0644\u062e\u0637\u0623 \u0627\u0644\u0645\u0637\u0644\u0642 \u00b7 {n} \u0635\u0641\u064b\u0627 \u0641\u064a \u0627\u0644\u0627\u062e\u062a\u0628\u0627\u0631",
    "Measures how accurately the model locates and classifies fruit": "\u064a\u0642\u064a\u0633 \u0645\u062f\u0649 \u062f\u0642\u0629 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0641\u064a \u062a\u062d\u062f\u064a\u062f \u0645\u0648\u0627\u0642\u0639 \u0627\u0644\u0641\u0627\u0643\u0647\u0629 \u0648\u062a\u0635\u0646\u064a\u0641\u0647\u0627",
    "Measures how accurately the model outlines individual fruit objects": "\u064a\u0642\u064a\u0633 \u0645\u062f\u0649 \u062f\u0642\u0629 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0641\u064a \u062a\u062d\u062f\u064a\u062f \u062d\u062f\u0648\u062f \u0643\u0644 \u062b\u0645\u0631\u0629",
    "Metric": "\u0627\u0644\u0645\u0642\u064a\u0627\u0633",
    "Model prediction multiplied by area": "\u062a\u0646\u0628\u0624 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0645\u0636\u0631\u0648\u0628\u064b\u0627 \u0641\u064a \u0627\u0644\u0645\u0633\u0627\u062d\u0629",
    "Model prediction multiplied by field area": "\u062a\u0646\u0628\u0624 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0645\u0636\u0631\u0648\u0628\u064b\u0627 \u0641\u064a \u0645\u0633\u0627\u062d\u0629 \u0627\u0644\u062d\u0642\u0644",
    "Monetary cost is not available": "\u0627\u0644\u062a\u0643\u0644\u0641\u0629 \u0627\u0644\u0646\u0642\u062f\u064a\u0629 \u063a\u064a\u0631 \u0645\u062a\u0627\u062d\u0629",
    "Not configured": "\u063a\u064a\u0631 \u0645\u064f\u0639\u062f\u0651",
    "Priority allocation (L)": "\u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u062d\u0633\u0628 \u0627\u0644\u0623\u0648\u0644\u0648\u064a\u0629 (\u0644\u062a\u0631)",
    "Priority fulfilment": "\u0646\u0633\u0628\u0629 \u062a\u0644\u0628\u064a\u0629 \u0627\u0644\u0623\u0648\u0644\u0648\u064a\u0629",
    "Priority-based allocation compared with traditional uniform-depth allocation": "\u0645\u0642\u0627\u0631\u0646\u0629 \u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u062d\u0633\u0628 \u0627\u0644\u0623\u0648\u0644\u0648\u064a\u0629 \u0628\u0627\u0644\u062a\u0648\u0632\u064a\u0639 \u0627\u0644\u062a\u0642\u0644\u064a\u062f\u064a \u0644\u0639\u0645\u0642 \u0631\u064a \u0645\u0648\u062d\u0651\u062f",
    "Pumping cost": "\u062a\u0643\u0644\u0641\u0629 \u0627\u0644\u0636\u062e",
    "Recognised classes": "\u0627\u0644\u0641\u0626\u0627\u062a \u0627\u0644\u0645\u0639\u0631\u0648\u0641\u0629",
    "Required (L)": "\u0627\u0644\u0627\u062d\u062a\u064a\u0627\u062c (\u0644\u062a\u0631)",
    "Root mean square error": "\u0627\u0644\u062c\u0630\u0631 \u0627\u0644\u062a\u0631\u0628\u064a\u0639\u064a \u0644\u0645\u062a\u0648\u0633\u0637 \u0627\u0644\u062e\u0637\u0623",
    "Scenario supply": "\u0627\u0644\u0645\u064a\u0627\u0647 \u0627\u0644\u0645\u062a\u0627\u062d\u0629 \u0644\u0644\u0633\u064a\u0646\u0627\u0631\u064a\u0648",
    "Some fields were excluded from this calculation.": "\u062a\u0645 \u0627\u0633\u062a\u0628\u0639\u0627\u062f \u0628\u0639\u0636 \u0627\u0644\u062d\u0642\u0648\u0644 \u0645\u0646 \u0647\u0630\u0647 \u0627\u0644\u062d\u0633\u0627\u0628\u0627\u062a.",
    "Test MAE": "\u0645\u062a\u0648\u0633\u0637 \u0627\u0644\u062e\u0637\u0623 \u0627\u0644\u0645\u0637\u0644\u0642 \u0644\u0644\u0627\u062e\u062a\u0628\u0627\u0631",
    "Test RMSE": "\u0627\u0644\u062c\u0630\u0631 \u0627\u0644\u062a\u0631\u0628\u064a\u0639\u064a \u0644\u0645\u062a\u0648\u0633\u0637 \u062e\u0637\u0623 \u0627\u0644\u0627\u062e\u062a\u0628\u0627\u0631",
    "The model classifies whole fruits as fresh or rotten. Its segmentation masks outline the fruit objects; they do not identify the exact rotten patches on the fruit.": "\u064a\u0635\u0646\u0651\u0641 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u0627\u0644\u062b\u0645\u0627\u0631 \u0627\u0644\u0643\u0627\u0645\u0644\u0629 \u0625\u0644\u0649 \u0637\u0627\u0632\u062c\u0629 \u0623\u0648 \u0641\u0627\u0633\u062f\u0629. \u0648\u062a\u062d\u062f\u062f \u0623\u0642\u0646\u0639\u0629 \u0627\u0644\u062a\u062c\u0632\u0626\u0629 \u062d\u062f\u0648\u062f \u0627\u0644\u062b\u0645\u0631\u0629\u060c \u0648\u0644\u0627 \u062a\u062d\u062f\u062f \u0627\u0644\u0628\u0642\u0639 \u0627\u0644\u0641\u0627\u0633\u062f\u0629 \u0628\u062f\u0642\u0629.",
    "The optimizer has no configured pumping-cost inputs. It cannot calculate a reliable EGP estimate, so this page does not assume a price per litre.": "\u0644\u0645 \u062a\u064f\u0636\u0628\u0637 \u0645\u062f\u062e\u0644\u0627\u062a \u062a\u0643\u0644\u0641\u0629 \u0627\u0644\u0636\u062e \u0641\u064a \u0627\u0644\u0645\u062d\u0633\u0651\u0646. \u0644\u0630\u0644\u0643 \u0644\u0627 \u064a\u0645\u0643\u0646\u0647 \u062d\u0633\u0627\u0628 \u062a\u0643\u0644\u0641\u0629 \u0645\u0648\u062b\u0648\u0642\u0629 \u0628\u0627\u0644\u062c\u0646\u064a\u0647 \u0627\u0644\u0645\u0635\u0631\u064a\u060c \u0648\u0644\u0627 \u062a\u0641\u062a\u0631\u0636 \u0647\u0630\u0647 \u0627\u0644\u0635\u0641\u062d\u0629 \u0633\u0639\u0631\u064b\u0627 \u0644\u0644\u062a\u0631.",
    "The required preceding weather history or feature values were incomplete, so the model did not generate predictions for these fields.": "\u0644\u0645 \u062a\u0643\u062a\u0645\u0644 \u0628\u064a\u0627\u0646\u0627\u062a \u0627\u0644\u0637\u0642\u0633 \u0627\u0644\u0633\u0627\u0628\u0642\u0629 \u0627\u0644\u0645\u0637\u0644\u0648\u0628\u0629 \u0623\u0648 \u0642\u064a\u0645 \u0627\u0644\u0633\u0645\u0627\u062a\u060c \u0644\u0630\u0644\u0643 \u0644\u0645 \u064a\u064f\u0646\u0634\u0626 \u0627\u0644\u0646\u0645\u0648\u0630\u062c \u062a\u0646\u0628\u0624\u0627\u062a \u0644\u0647\u0630\u0647 \u0627\u0644\u062d\u0642\u0648\u0644.",
    "These metrics come from evaluating the deployed YOLO11 segmentation model on the held-out test split. Box metrics evaluate object detection; mask metrics evaluate segmentation quality.": "???? ??? ???????? ?? ????? ????? YOLO11 ??????? ??? ?????? ???????? ????????. ???? ?????? ???????? ??? ?????? ????????? ????? ???? ?????? ??????? ???? ???????.",
    "Test metrics are not available yet. Run the notebook's test-evaluation cell to generate the report.": "?????? ???????? ??? ????? ???. ???? ???? ????? ???????? ?? ???? ????????? ?????? ???????.",
    "These metrics come from the actual deployed Extra Trees model. The target is a formula-derived irrigation requirement estimate, not a direct measurement of water demand in the field.": "\u062a\u0623\u062a\u064a \u0647\u0630\u0647 \u0627\u0644\u0645\u0642\u0627\u064a\u064a\u0633 \u0645\u0646 \u0646\u0645\u0648\u0630\u062c Extra Trees \u0627\u0644\u0645\u0634\u063a\u0651\u0644 \u0641\u0639\u0644\u064a\u064b\u0627. \u0627\u0644\u0647\u062f\u0641 \u0647\u0648 \u062a\u0642\u062f\u064a\u0631 \u0644\u0627\u062d\u062a\u064a\u0627\u062c \u0627\u0644\u0631\u064a \u0645\u062d\u0633\u0648\u0628 \u0628\u0645\u0639\u0627\u062f\u0644\u0629\u060c \u0648\u0644\u064a\u0633 \u0642\u064a\u0627\u0633\u064b\u0627 \u0645\u0628\u0627\u0634\u0631\u064b\u0627 \u0644\u0644\u0637\u0644\u0628 \u0639\u0644\u0649 \u0627\u0644\u0645\u064a\u0627\u0647 \u0641\u064a \u0627\u0644\u062d\u0642\u0644.",
    "Traditional allocation": "\u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u0627\u0644\u062a\u0642\u0644\u064a\u062f\u064a",
    "Traditional allocation (L)": "\u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u0627\u0644\u062a\u0642\u0644\u064a\u062f\u064a (\u0644\u062a\u0631)",
    "Traditional fulfilment": "\u0646\u0633\u0628\u0629 \u0627\u0644\u062a\u0644\u0628\u064a\u0629 \u0627\u0644\u062a\u0642\u0644\u064a\u062f\u064a\u0629",
    "Uniform irrigation depth": "\u0639\u0645\u0642 \u0631\u064a \u0645\u0648\u062d\u0651\u062f",
    "Variance explained on the test set": "\u0646\u0633\u0628\u0629 \u0627\u0644\u062a\u0628\u0627\u064a\u0646 \u0627\u0644\u0645\u0641\u0633\u0651\u0631 \u0641\u064a \u0645\u062c\u0645\u0648\u0639\u0629 \u0627\u0644\u0627\u062e\u062a\u0628\u0627\u0631",
    "Water Allocation by Field": "\u062a\u062e\u0635\u064a\u0635 \u0627\u0644\u0645\u064a\u0627\u0647 \u062d\u0633\u0628 \u0627\u0644\u062d\u0642\u0644",
    "Water deficit": "\u0639\u062c\u0632 \u0627\u0644\u0645\u064a\u0627\u0647",
    "Water deficit (L)": "\u0639\u062c\u0632 \u0627\u0644\u0645\u064a\u0627\u0647 (\u0644\u062a\u0631)",
    "Weighted progressive filling": "\u0627\u0644\u062a\u0648\u0632\u064a\u0639 \u0627\u0644\u062a\u062f\u0631\u064a\u062c\u064a \u0627\u0644\u0645\u0648\u0632\u0648\u0646",
    "YOLO11 Segmentation Model": "\u0646\u0645\u0648\u0630\u062c YOLO11 \u0644\u0644\u062a\u062c\u0632\u0626\u0629",
    "m2": "\u0645\u00b2",
    "<strong>How to read this:</strong> the traditional method distributes a uniform irrigation depth across fields, capped at each field's own requirement. The priority-based method uses weighted progressive filling, favouring fields with higher daily water requirements per square metre. Both methods work within the same available supply, but the distribution and field fulfilment can differ. Pumping costs and effects on crop yield are not estimated.": "<strong>\u0643\u064a\u0641\u064a\u0629 \u0642\u0631\u0627\u0621\u0629 \u0647\u0630\u0647 \u0627\u0644\u0645\u0642\u0627\u0631\u0646\u0629:</strong> \u064a\u0648\u0632\u0651\u0639 \u0627\u0644\u0623\u0633\u0644\u0648\u0628 \u0627\u0644\u062a\u0642\u0644\u064a\u062f\u064a \u0639\u0645\u0642 \u0631\u064a \u0645\u0648\u062d\u0651\u062f\u064b\u0627 \u0639\u0644\u0649 \u0627\u0644\u062d\u0642\u0648\u0644\u060c \u0645\u0639 \u0627\u0644\u0627\u0644\u062a\u0632\u0627\u0645 \u0628\u0627\u0644\u062d\u062f \u0627\u0644\u0623\u0642\u0635\u0649 \u0644\u0627\u062d\u062a\u064a\u0627\u062c \u0643\u0644 \u062d\u0642\u0644. \u0623\u0645\u0627 \u0623\u0633\u0644\u0648\u0628 \u0627\u0644\u0623\u0648\u0644\u0648\u064a\u0629 \u0641\u064a\u0633\u062a\u062e\u062f\u0645 \u062a\u0648\u0632\u064a\u0639\u064b\u0627 \u062a\u062f\u0631\u064a\u062c\u064a\u064b\u0627 \u0645\u0648\u0632\u0648\u0646\u064b\u0627\u060c \u0645\u0639 \u062a\u0641\u0636\u064a\u0644 \u0627\u0644\u062d\u0642\u0648\u0644 \u0630\u0627\u062a \u0627\u0644\u0627\u062d\u062a\u064a\u0627\u062c \u0627\u0644\u064a\u0648\u0645\u064a \u0627\u0644\u0623\u0639\u0644\u0649 \u0644\u0644\u0645\u062a\u0631 \u0627\u0644\u0645\u0631\u0628\u0639. \u064a\u0639\u0645\u0644 \u0627\u0644\u0623\u0633\u0644\u0648\u0628\u0627\u0646 \u0636\u0645\u0646 \u0646\u0641\u0633 \u0627\u0644\u0643\u0645\u064a\u0629 \u0627\u0644\u0645\u062a\u0627\u062d\u0629 \u0645\u0646 \u0627\u0644\u0645\u064a\u0627\u0647\u060c \u0644\u0643\u0646 \u0642\u062f \u064a\u062e\u062a\u0644\u0641 \u0627\u0644\u062a\u0648\u0632\u064a\u0639 \u0648\u0645\u062f\u0649 \u062a\u0644\u0628\u064a\u0629 \u0627\u062d\u062a\u064a\u0627\u062c\u0627\u062a \u0627\u0644\u062d\u0642\u0648\u0644. \u0644\u0627 \u064a\u062a\u0645 \u062a\u0642\u062f\u064a\u0631 \u062a\u0643\u0627\u0644\u064a\u0641 \u0627\u0644\u0636\u062e \u0623\u0648 \u0627\u0644\u062a\u0623\u062b\u064a\u0631 \u0639\u0644\u0649 \u0645\u062d\u0635\u0648\u0644 \u0627\u0644\u0645\u062d\u0627\u0635\u064a\u0644.",
    "A future cost estimate requires the water source, pumping head, pump efficiency, and electricity tariff, or the relevant diesel price and consumption rate. Water purchase cost can also be configured where applicable.": "\u064a\u062a\u0637\u0644\u0628 \u062a\u0642\u062f\u064a\u0631 \u0627\u0644\u062a\u0643\u0644\u0641\u0629 \u0645\u0633\u062a\u0642\u0628\u0644\u064b\u0627 \u0645\u0639\u0631\u0641\u0629 \u0645\u0635\u062f\u0631 \u0627\u0644\u0645\u064a\u0627\u0647\u060c \u0648\u0627\u0631\u062a\u0641\u0627\u0639 \u0627\u0644\u0636\u062e\u060c \u0648\u0643\u0641\u0627\u0621\u0629 \u0627\u0644\u0645\u0636\u062e\u0629\u060c \u0648\u062a\u0639\u0631\u0641\u0629 \u0627\u0644\u0643\u0647\u0631\u0628\u0627\u0621\u060c \u0623\u0648 \u0633\u0639\u0631 \u0627\u0644\u062f\u064a\u0632\u0644 \u0648\u0645\u0639\u062f\u0644 \u0627\u0633\u062a\u0647\u0644\u0627\u0643\u0647. \u0648\u064a\u0645\u0643\u0646 \u0623\u064a\u0636\u064b\u0627 \u0625\u0639\u062f\u0627\u062f \u062a\u0643\u0644\u0641\u0629 \u0634\u0631\u0627\u0621 \u0627\u0644\u0645\u064a\u0627\u0647 \u0639\u0646\u062f \u0627\u0644\u062d\u0627\u062c\u0629.",
    "Both allocation methods use the same available water budget. The comparison shows how the allocation strategy changes the amount received by each field. It does not estimate yield, revenue, profit, or pumping cost.": "\u064a\u0633\u062a\u062e\u062f\u0645 \u0643\u0644\u0627 \u0623\u0633\u0644\u0648\u0628\u064a \u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u0646\u0641\u0633 \u0645\u064a\u0632\u0627\u0646\u064a\u0629 \u0627\u0644\u0645\u064a\u0627\u0647 \u0627\u0644\u0645\u062a\u0627\u062d\u0629. \u062a\u0648\u0636\u062d \u0627\u0644\u0645\u0642\u0627\u0631\u0646\u0629 \u0643\u064a\u0641 \u062a\u063a\u064a\u0651\u0631 \u0627\u0633\u062a\u0631\u0627\u062a\u064a\u062c\u064a\u0629 \u0627\u0644\u062a\u062e\u0635\u064a\u0635 \u0643\u0645\u064a\u0629 \u0627\u0644\u0645\u064a\u0627\u0647 \u0627\u0644\u062a\u064a \u064a\u062d\u0635\u0644 \u0639\u0644\u064a\u0647\u0627 \u0643\u0644 \u062d\u0642\u0644. \u0648\u0644\u0627 \u062a\u0642\u062f\u0651\u0631 \u0647\u0630\u0647 \u0627\u0644\u0645\u0642\u0627\u0631\u0646\u0629 \u0627\u0644\u0645\u062d\u0635\u0648\u0644 \u0623\u0648 \u0627\u0644\u0625\u064a\u0631\u0627\u062f \u0623\u0648 \u0627\u0644\u0631\u0628\u062d \u0623\u0648 \u062a\u0643\u0644\u0641\u0629 \u0627\u0644\u0636\u062e.",

    "Training: {train} rows \u00b7 Validation: {valid} rows \u00b7 Test: {test} rows.": "\u0627\u0644\u062a\u062f\u0631\u064a\u0628: {train} \u0635\u0641\u064b\u0627 \u00b7 \u0627\u0644\u062a\u062d\u0642\u0642: {valid} \u0635\u0641\u064b\u0627 \u00b7 \u0627\u0644\u0627\u062e\u062a\u0628\u0627\u0631: {test} \u0635\u0641\u064b\u0627.",
}
