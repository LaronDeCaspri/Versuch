# -*- coding: utf-8 -*-
"""Inhalte aller Videos (EN + AR). Texte der Sprecherstimme stehen im Feld 'voice'.
Hinweis: Arabische Texte bitte von einer Muttersprachlerin / einem Muttersprachler gegenlesen lassen."""

URL_EN = "Palm and Color dot com"
URL_AR = "بالم آند كولور دوت كوم"
PNG_EN = "transparent PNG"

PROMO_GRID = ["d1.png", "d2.png", "d3.png", "d4.png", "d6.png", "d8.png"]
RAMADAN_GRID = ["r10293.png", "r10483.png", "r10485.png", "r10111.png", "r10143.png", "r10179.png"]

# Szenentypen: hero, grid, recolor, type, download, bundles, usecases, license, spotlight, cta
VIDEOS = {
    # ------------------------------------------------------------------ PROMO
    "promo": {
        "theme": "bright",
        "en": [
            dict(kind="hero", art="logo", lines=["Digital designs.", "Instant download."],
                 voice="Meet Palm and Color. Digital designs, ready in seconds."),
            dict(kind="grid", head="FIND IT.", sub="Ready-made designs, always growing", designs=PROMO_GRID,
                 voice="Find it. Ready-made designs, and new ones all the time."),
            dict(kind="recolor", head="EDIT IT.", sub="Change every colour", design="d5.png",
                 voice="Edit it. Change every colour, with one tap."),
            dict(kind="type", head="ADD YOUR TEXT.", sub="Arabic or English – both done right", design="d4.png",
                 text1="Happy Birthday, Lina!", text2="عيد ميلاد سعيد",
                 voice="Add your own words, in Arabic or English."),
            dict(kind="download", head="DOWNLOAD IT.", design="d8.png",
                 chips=["Transparent PNG", "Up to 5000 px", "Instant download"],
                 btn=["Download PNG", "Downloading…", "Done!"],
                 voice="Download it. A transparent PNG, up to five thousand pixels."),
            dict(kind="cta", lines=["palmandcolor.com", "Find it. Edit it. Download it.", "Digital designs · English & Arabic"],
                 voice="Visit " + URL_EN + ", and make it yours."),
        ],
        "ar": [
            dict(kind="hero", art="logo", lines=["تصاميم رقمية", "تحميل فوري"],
                 voice="تعرّف على نخلة وألوان. تصاميم رقمية جاهزة في ثوانٍ."),
            dict(kind="grid", head="اعثر عليه", sub="تصاميم جاهزة، وتزداد دائمًا", designs=PROMO_GRID,
                 voice="اعثر عليه. تصاميم جاهزة، وجديد يصل دائمًا."),
            dict(kind="recolor", head="عدّله", sub="غيّر كل لون بنقرة", design="d5.png",
                 voice="عدّله. غيّر كل لون بنقرة واحدة."),
            dict(kind="type", head="أضف نصّك", sub="عربي أو إنجليزي، بشكل صحيح", design="d4.png",
                 text1="عيد ميلاد سعيد يا لينا", text2="Happy Birthday, Lina!",
                 voice="أضف كلماتك الخاصة، بالعربية أو بالإنجليزية."),
            dict(kind="download", head="حمّله", design="d8.png",
                 chips=["بي إن جي شفاف", "حتى ٥٠٠٠ بكسل", "تحميل فوري"],
                 btn=["حمّل الملف", "جارٍ التحميل", "تم!"],
                 voice="حمّله. ملف بي إن جي شفاف، بدقة تصل إلى خمسة آلاف بكسل."),
            dict(kind="cta", lines=["palmandcolor.com", "اعثر عليه. عدّله. حمّله.", "تصاميم رقمية · عربي وإنجليزي"],
                 voice="زوروا موقعنا " + URL_AR + "، واجعلوه ملككم."),
        ],
    },
    # ---------------------------------------------------------------- RAMADAN
    "ramadan": {
        "theme": "night",
        "en": [
            dict(kind="hero", art=["r10483.png", "r10293.png", "r10485.png"], lines=["Ramadan Kareem"],
                 sub="Design your own greeting card",
                 voice="Ramadan Kareem! Design your own greeting card."),
            dict(kind="grid", head="RAMADAN DESIGNS.", sub="Lanterns · crescents · dates", designs=RAMADAN_GRID,
                 voice="Lanterns, crescents and dates. Ready-made Ramadan designs."),
            dict(kind="recolor", head="MAKE IT YOURS.", sub="Change the colours to match your style", design="r10483.png",
                 voice="Change the colours to match your style."),
            dict(kind="type", head="YOUR GREETING.", sub="Arabic or English", design="r10111.png",
                 text1="Ramadan Kareem", text2="رمضان كريم",
                 voice="Then add your own greeting, in Arabic or English."),
            dict(kind="download", head="DOWNLOAD & SHARE.", design="r10293.png",
                 chips=["Transparent PNG", "Up to 5000 px", "Instant download"],
                 btn=["Download PNG", "Downloading…", "Done!"],
                 voice="Download instantly, and share it with the people you love."),
            dict(kind="cta", lines=["palmandcolor.com", "Ramadan designs, ready to edit", "English & Arabic"],
                 voice="Ramadan designs at " + URL_EN + "."),
        ],
        "ar": [
            dict(kind="hero", art=["r10483.png", "r10293.png", "r10485.png"], lines=["رمضان كريم"],
                 sub="صمّم بطاقة التهنئة الخاصة بك",
                 voice="رمضان كريم! صمّم بطاقة التهنئة الخاصة بك."),
            dict(kind="grid", head="تصاميم رمضان", sub="فوانيس · أهلّة · تمور", designs=RAMADAN_GRID,
                 voice="فوانيس وأهلّة وتمور. تصاميم رمضانية جاهزة."),
            dict(kind="recolor", head="اجعلها لك", sub="غيّر الألوان بما يناسب ذوقك", design="r10483.png",
                 voice="غيّر الألوان بما يناسب ذوقك."),
            dict(kind="type", head="تهنئتك", sub="عربي أو إنجليزي", design="r10111.png",
                 text1="رمضان كريم", text2="Ramadan Kareem",
                 voice="ثم اكتب تهنئتك بالعربية أو بالإنجليزية."),
            dict(kind="download", head="حمّل وشارك", design="r10293.png",
                 chips=["بي إن جي شفاف", "حتى ٥٠٠٠ بكسل", "تحميل فوري"],
                 btn=["حمّل الملف", "جارٍ التحميل", "تم!"],
                 voice="حمّلها فورًا، وشاركها مع أحبّائك."),
            dict(kind="cta", lines=["palmandcolor.com", "تصاميم رمضان جاهزة للتعديل", "عربي وإنجليزي"],
                 voice="تصاميم رمضان على " + URL_AR + "."),
        ],
    },
    # ---------------------------------------------------------------- BUNDLES
    "bundles": {
        "theme": "bright",
        "en": [
            dict(kind="hero", art=["d1.png", "d2.png", "d3.png", "d4.png"], lines=["Why pick one design?", "Pick a whole mood."],
                 voice="Why pick one design, when you can pick a whole mood?"),
            dict(kind="bundles", head="MEGA COLLECTIONS.", sub="Hand-picked sets by colour",
                 bundles=[("b_brown.png", "Brown", "Mega Collection"), ("b_green.png", "Green", "Mega Collection"),
                          ("b_red.png", "Red", "Mega Collection"), ("b_orange.png", "Orange", "Mega Collection")],
                 voice="Mega Collections by colour. Brown, green, red and orange."),
            dict(kind="download", head="ONE DOWNLOAD.", design="b_green.png",
                 chips=["One download", "Many designs", "Matching style"],
                 btn=["Download pack", "Downloading…", "Done!"],
                 voice="One download. Many matching designs."),
            dict(kind="cta", lines=["palmandcolor.com", "Find your colour", "Digital designs · English & Arabic"],
                 voice="Find your colour at " + URL_EN + "."),
        ],
        "ar": [
            dict(kind="hero", art=["d1.png", "d2.png", "d3.png", "d4.png"], lines=["لماذا تختار تصميمًا واحدًا؟", "اختر أجواءً كاملة."],
                 voice="لماذا تختار تصميمًا واحدًا، وبإمكانك اختيار أجواء كاملة؟"),
            dict(kind="bundles", head="مجموعات ضخمة", sub="مختارة بعناية حسب اللون",
                 bundles=[("b_brown.png", "بنّي", "مجموعة ضخمة"), ("b_green.png", "أخضر", "مجموعة ضخمة"),
                          ("b_red.png", "أحمر", "مجموعة ضخمة"), ("b_orange.png", "برتقالي", "مجموعة ضخمة")],
                 voice="مجموعات ضخمة حسب اللون: بنّي، وأخضر، وأحمر، وبرتقالي."),
            dict(kind="download", head="تحميل واحد", design="b_green.png",
                 chips=["تحميل واحد", "تصاميم كثيرة", "أسلوب متناسق"],
                 btn=["حمّل المجموعة", "جارٍ التحميل", "تم!"],
                 voice="تحميل واحد، وتصاميم كثيرة متناسقة."),
            dict(kind="cta", lines=["palmandcolor.com", "اختر لونك", "تصاميم رقمية · عربي وإنجليزي"],
                 voice="اختر لونك على " + URL_AR + "."),
        ],
    },
    # ------------------------------------------------------------------ IDEAS
    "ideas": {
        "theme": "bright",
        "en": [
            dict(kind="hero", art=["d3.png", "d6.png", "d8.png"], lines=["One design.", "Endless ideas."],
                 voice="One design, endless ideas."),
            dict(kind="usecases", head="WHAT WILL YOU MAKE?",
                 tiles=[("Greeting cards", "card", "d1.png"), ("Invitations", "invite", "d2.png"),
                        ("Gift tags", "tag", "d6.png"), ("Social posts", "phone", "d4.png")],
                 voice="Greeting cards, invitations, gift tags and social posts."),
            dict(kind="license", head="YOUR RIGHTS.",
                 lines=["Personal use and gifts: included", "Selling products? Add the Business licence"],
                 voice="Personal use and gifts are included. Selling products? Add the Business licence at checkout."),
            dict(kind="cta", lines=["palmandcolor.com", "One design. Endless ideas.", "Digital designs · English & Arabic"],
                 voice="Start at " + URL_EN + "."),
        ],
        "ar": [
            dict(kind="hero", art=["d3.png", "d6.png", "d8.png"], lines=["تصميم واحد.", "أفكار لا تنتهي."],
                 voice="تصميم واحد، وأفكار لا تنتهي."),
            dict(kind="usecases", head="ماذا ستصنع؟",
                 tiles=[("بطاقات تهنئة", "card", "d1.png"), ("دعوات", "invite", "d2.png"),
                        ("بطاقات هدايا", "tag", "d6.png"), ("منشورات", "phone", "d4.png")],
                 voice="بطاقات تهنئة، ودعوات، وبطاقات هدايا، ومنشورات للتواصل الاجتماعي."),
            dict(kind="license", head="حقوقك",
                 lines=["الاستخدام الشخصي والهدايا: مشمول", "للبيع على المنتجات: أضف الرخصة التجارية"],
                 voice="الاستخدام الشخصي والهدايا مشمول. وللبيع على المنتجات، أضف الرخصة التجارية عند الدفع."),
            dict(kind="cta", lines=["palmandcolor.com", "تصميم واحد. أفكار لا تنتهي.", "تصاميم رقمية · عربي وإنجليزي"],
                 voice="ابدأ الآن على " + URL_AR + "."),
        ],
    },
    # ----------------------------------------------------------------- WEEKLY
    "weekly": {
        "theme": "night",
        "en": [
            dict(kind="spotlight", head="DESIGN OF THE WEEK.", design="r10293.png", name="Star-Cut Ramadan Lantern",
                 cat="PC-10293", voice="Design of the week: the Star-Cut Ramadan Lantern."),
            dict(kind="recolor", head="YOUR COLOURS.", sub="Change every colour", design="r10293.png",
                 voice="Change every colour, until it matches your style."),
            dict(kind="download", head="DOWNLOAD IT.", design="r10293.png",
                 chips=["Transparent PNG", "Up to 5000 px", "Instant download"],
                 btn=["Download PNG", "Downloading…", "Done!"],
                 voice="Download it as a transparent PNG, instantly."),
            dict(kind="cta", lines=["palmandcolor.com", "New design every week", "English & Arabic"],
                 voice="Find it at " + URL_EN + "."),
        ],
        "ar": [
            dict(kind="spotlight", head="تصميم الأسبوع", design="r10293.png", name="فانوس رمضان المنقوش بالنجوم",
                 cat="PC-10293", voice="تصميم الأسبوع: فانوس رمضان المنقوش بالنجوم."),
            dict(kind="recolor", head="ألوانك", sub="غيّر كل لون", design="r10293.png",
                 voice="غيّر كل لون، حتى يناسب ذوقك."),
            dict(kind="download", head="حمّله", design="r10293.png",
                 chips=["بي إن جي شفاف", "حتى ٥٠٠٠ بكسل", "تحميل فوري"],
                 btn=["حمّل الملف", "جارٍ التحميل", "تم!"],
                 voice="حمّله فورًا بصيغة بي إن جي شفافة."),
            dict(kind="cta", lines=["palmandcolor.com", "تصميم جديد كل أسبوع", "عربي وإنجليزي"],
                 voice="تجده على " + URL_AR + "."),
        ],
    },
}


# ---------------------------------------------------------------- HOME (Startseiten-Video, Figur "Palmy")
# Keine Stueckzahlen, keine Bewertungen. Fakten stammen von palmandcolor.com/about.
HOME_ORBIT = ["d1.png", "d3.png", "d5.png", "d6.png", "d8.png", "d2.png"]
FRESH = ["d2.png", "r10293.png", "d4.png", "r10111.png", "d7.png", "r10179.png", "d8.png", "r10143.png"]
VIDEOS["home"] = {
    "theme": "bright",
    "en": [
        dict(kind="mascot", mood="wave", bubble=["Hi, I'm Palmy!", "Welcome to Palm and Color"], art=[],
             voice="Hi, I'm Palmy! Welcome to Palm and Color."),
        dict(kind="mascot", mood="talk", bubble=["An independent", "design shop from", "Saudi Arabia"], art=["d1.png", "d3.png"],
             voice="We are an independent design shop from Saudi Arabia."),
        dict(kind="recolor", head="EDIT IT.", sub="Built in layers: change every colour", design="d5.png",
             voice="Every design is built in layers. Change every colour, right in your browser."),
        dict(kind="type", head="YOUR WORDS.", sub="Arabic is written right to left, joined correctly", design="d4.png",
             text1="Happy Birthday, Lina!", text2="عيد ميلاد سعيد",
             voice="Add your own words. Arabic is written right to left, with the letters joined correctly."),
        dict(kind="points", head="WHY US?", points=["Made for Arabic", "Try the editor first", "Clear price, clear licence"],
             sub="Pay only when you download",
             voice="Why us? Arabic done properly. Try the editor first, and pay only when you download. And a clear price with a clear licence."),
        dict(kind="download", head="DOWNLOAD IT.", design="d8.png",
             chips=["Transparent PNG", "Print quality", "Instant download"],
             btn=["Download PNG", "Downloading…", "Done!"],
             voice="Download a transparent PNG, in print quality, instantly."),
        dict(kind="fresh", head="ALWAYS NEW.", sub="New designs arrive all the time", designs=FRESH, badge="NEW",
             voice="And our collection keeps growing. New designs arrive all the time, so come back often."),
        dict(kind="mascot", mood="cta", bubble=["See you soon at", "palmandcolor.com"], art=[], foot="Artwork is AI-generated or AI-assisted, and always labelled",
             voice="See you soon at " + URL_EN + "!"),
    ],
    "ar": [
        dict(kind="mascot", mood="wave", bubble=["أهلًا! أنا بالمي", "مرحبًا بك في نخلة وألوان"], art=[],
             voice="أهلًا! أنا بالمي. مرحبًا بك في نخلة وألوان."),
        dict(kind="mascot", mood="talk", bubble=["متجر سعودي مستقل", "للتصاميم الرقمية"], art=["d1.png", "d3.png"],
             voice="نحن متجر سعودي مستقل للتصاميم الرقمية."),
        dict(kind="recolor", head="عدّله", sub="مبنيّ على طبقات: غيّر كل لون", design="d5.png",
             voice="كل تصميم مبنيّ على طبقات، فتغيّر كل لون مباشرة في متصفحك."),
        dict(kind="type", head="كلماتك أنت", sub="عربي من اليمين إلى اليسار، بحروف متصلة", design="d4.png",
             text1="عيد ميلاد سعيد يا لينا", text2="Happy Birthday, Lina!",
             voice="أضف كلماتك الخاصة. والعربية تُكتب من اليمين إلى اليسار، بحروف متصلة بشكل صحيح."),
        dict(kind="points", head="لماذا نحن؟", points=["مصمّم للعربية", "جرّب المحرر أولًا", "سعر واضح وترخيص واضح"],
             sub="لا تدفع إلا عند التحميل",
             voice="لماذا نحن؟ عربية مكتوبة بشكل صحيح. جرّب المحرر أولًا، ولا تدفع إلا عند التحميل. وسعر واضح مع ترخيص واضح."),
        dict(kind="download", head="حمّله", design="d8.png",
             chips=["بي إن جي شفاف", "جودة طباعة", "تحميل فوري"],
             btn=["حمّل الملف", "جارٍ التحميل", "تم!"],
             voice="حمّل ملف بي إن جي شفافًا، بجودة طباعة، وفورًا."),
        dict(kind="fresh", head="دائمًا جديد", sub="تصاميم جديدة تصل طوال الوقت", designs=FRESH, badge="جديد",
             voice="ومجموعتنا تكبر باستمرار. تصاميم جديدة تصل طوال الوقت، فعُد لزيارتنا دائمًا."),
        dict(kind="mascot", mood="cta", bubble=["أراك قريبًا في", "palmandcolor.com"], art=[], foot="الأعمال الفنية بالذكاء الاصطناعي، ونذكر ذلك دائمًا",
             voice="أراك قريبًا في " + URL_AR + "!"),
    ],
}

def all_voice_lines():
    out = []
    for vid, v in VIDEOS.items():
        for lang in ("en", "ar"):
            for sc in v[lang]:
                out.append((lang, sc["voice"]))
    return out
