#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Blog Articles Generator for Kontextlora.online
Creates 9 additional blog articles
"""

import os

# Blog articles data
articles = [
    {
        'filename': 'brain-games-benefits.html',
        'title': 'فوائد ألعاب الذكاء على الصحة العقلية',
        'category': 'نصائح',
        'date': '22 أغسطس 2024',
        'description': 'تعرف على كيفية تأثير ألعاب الألغاز والذكاء إيجابياً على قدراتك العقلية والذهنية',
        'icon': '🧠',
        'content': '''
            <p>تلعب ألعاب الذكاء والألغاز دوراً مهماً في تطوير القدرات العقلية والمعرفية. في هذا المقال، سنستكشف الفوائد العديدة لهذه الألعاب وكيف يمكنها أن تحسن من صحتك العقلية وأدائك الذهني.</p>

            <h2>تحفيز الذاكرة والتركيز</h2>
            <p>ألعاب الذكاء تتطلب تركيزاً عالياً وتذكراً للأنماط والمعلومات. هذا التمرين المستمر للعقل يساعد في تقوية الذاكرة قصيرة المدى وطويلة المدى، ويحسن من قدرتك على التركيز لفترات أطول.</p>

            <h2>تطوير مهارات حل المشاكل</h2>
            <p>تواجه في ألعاب الألغاز تحديات متنوعة تتطلب منك التفكير الإبداعي والمنطقي. هذا يساعد في تطوير مهارات حل المشاكل التي يمكن تطبيقها في الحياة اليومية والعمل.</p>

            <h2>تأخير علامات الشيخوخة العقلية</h2>
            <p>الدراسات تشير إلى أن ممارسة الألعاب الذهنية بانتظام يمكن أن تساعد في تأخير أعراض الشيخوخة العقلية وتحسين الصحة المعرفية للكبار في السن.</p>

            <h2>تقليل التوتر والقلق</h2>
            <p>اللعب يحفز إنتاج هرمونات السعادة مثل الدوبامين والسيروتونين، مما يساعد في تقليل مستويات التوتر والقلق. الألعاب الهادئة مثل السودوكو والكلمات المتقاطعة لها تأثير مهدئ على العقل.</p>

            <h2>تحسين سرعة المعالجة الذهنية</h2>
            <p>الألعاب التي تتطلب اتخاذ قرارات سريعة تساعد في تحسين سرعة المعالجة الذهنية والاستجابة، مما ينعكس إيجابياً على الأداء في المهام اليومية.</p>

            <h2>أفضل أنواع الألعاب الذهنية</h2>
            <ul>
                <li><strong>ألعاب الذاكرة:</strong> تساعد في تقوية الذاكرة والتركيز</li>
                <li><strong>ألعاب المنطق:</strong> تطور التفكير المنطقي والاستنتاج</li>
                <li><strong>ألعاب الكلمات:</strong> تحسن المفردات والمهارات اللغوية</li>
                <li><strong>ألعاب الأرقام:</strong> تقوي المهارات الرياضية والحسابية</li>
            </ul>

            <p>في الختام، ألعاب الذكاء ليست مجرد وسيلة ترفيه، بل أداة قوية لتحسين الصحة العقلية والقدرات المعرفية. ننصح بممارستها بانتظام كجزء من روتين يومي صحي.</p>
        '''
    },
    {
        'filename': 'best-educational-games.html',
        'title': 'أفضل الألعاب التعليمية للأطفال',
        'category': 'تعليمية',
        'date': '20 أغسطس 2024',
        'description': 'دليل شامل لأفضل الألعاب التعليمية التي تساعد الأطفال على التعلم بطريقة ممتعة وتفاعلية',
        'icon': '👨‍👩‍👧‍👦',
        'content': '''
            <p>التعليم من خلال اللعب هو من أفضل الطرق لتعليم الأطفال مهارات جديدة وتطوير قدراتهم المختلفة. في هذا المقال، سنستعرض أفضل الألعاب التعليمية التي تجمع بين المتعة والتعلم.</p>

            <h2>أهمية الألعاب التعليمية</h2>
            <p>الألعاب التعليمية تقدم بيئة تعلم آمنة وممتعة حيث يمكن للأطفال الاستكشاف والتجريب دون خوف من الأخطاء. هذا يساعدهم على بناء الثقة بالنفس وتطوير حب التعلم.</p>

            <h2>ألعاب تطوير المهارات اللغوية</h2>
            <p>تساعد ألعاب الحروف والكلمات في تطوير مهارات القراءة والكتابة. يمكن للأطفال تعلم الحروف وتكوين الكلمات من خلال ألعاب تفاعلية ممتعة.</p>

            <h2>ألعاب الرياضيات المرحة</h2>
            <p>تحويل الرياضيات إلى لعبة يجعلها أكثر متعة وأسهل فهماً. ألعاب العد والجمع والطرح تساعد الأطفال على إتقان المفاهيم الرياضية الأساسية.</p>

            <h2>ألعاب العلوم والاستكشاف</h2>
            <p>من خلال ألعاب العلوم، يمكن للأطفال استكشاف الطبيعة والكون والتعرف على قوانين الفيزياء والكيمياء بطريقة بسيطة وممتعة.</p>

            <h2>ألعاب الإبداع والفنون</h2>
            <p>ألعاب الرسم والتلوين والموسيقى تساعد في تطوير الحس الفني والإبداعي لدى الأطفال، وتعزز من قدرتهم على التعبير عن أنفسهم.</p>

            <h2>نصائح لاختيار الألعاب التعليمية</h2>
            <ul>
                <li>اختر الألعاب المناسبة لعمر الطفل ومستوى تطوره</li>
                <li>تأكد من أن اللعبة آمنة ولا تحتوي على محتوى ضار</li>
                <li>ابحث عن الألعاب التي تشجع على التفاعل والمشاركة</li>
                <li>اختر الألعاب التي تتطور مع نمو الطفل</li>
                <li>تأكد من جودة المحتوى التعليمي</li>
            </ul>

            <p>الألعاب التعليمية استثمار رائع في مستقبل أطفالنا. فهي تجمع بين المتعة والتعلم وتساعد في بناء أسس قوية للمعرفة والمهارات.</p>
        '''
    },
    {
        'filename': 'choose-right-game.html',
        'title': 'كيفية اختيار اللعبة المناسبة لك',
        'category': 'نصائح',
        'date': '18 أغسطس 2024',
        'description': 'نصائح مهمة لاختيار الألعاب المناسبة لشخصيتك واهتماماتك للحصول على أفضل تجربة ترفيهية',
        'icon': '🎯',
        'content': '''
            <p>مع وجود آلاف الألعاب المتاحة، قد يكون من الصعب اختيار اللعبة المناسبة لك. في هذا الدليل، سنقدم نصائح عملية لمساعدتك في العثور على الألعاب التي تناسب ذوقك وشخصيتك.</p>

            <h2>تحديد نوع اللاعب الذي أنت عليه</h2>
            <p>أول خطوة في اختيار اللعبة المناسبة هي فهم نوع اللاعب الذي أنت عليه. هل تفضل التحدي والمنافسة، أم التسلية والاسترخاء؟ هل تحب القصص المعقدة أم الألعاب السريعة؟</p>

            <h2>أنواع اللاعبين المختلفة</h2>
            <ul>
                <li><strong>المستكشف:</strong> يحب اكتشاف عوالم جديدة ومغامرات شيقة</li>
                <li><strong>المنافس:</strong> يبحث عن التحدي والمنافسة مع الآخرين</li>
                <li><strong>المفكر:</strong> يفضل الألعاب الاستراتيجية وألعاب الألغاز</li>
                <li><strong>المبدع:</strong> يحب البناء والإنشاء والتخصيص</li>
                <li><strong>الاجتماعي:</strong> يستمتع باللعب مع الأصدقاء والعائلة</li>
            </ul>

            <h2>اختيار الفئة المناسبة</h2>
            <p>كل فئة من الألعاب تقدم تجربة مختلفة:</p>
            <ul>
                <li><strong>ألعاب الحركة:</strong> للذين يحبون الإثارة والسرعة</li>
                <li><strong>ألعاب الألغاز:</strong> لمن يستمتع بالتفكير وحل المشاكل</li>
                <li><strong>ألعاب المغامرة:</strong> للمستكشفين ومحبي القصص</li>
                <li><strong>ألعاب الاستراتيجية:</strong> للمخططين والمفكرين</li>
                <li><strong>الألعاب الرياضية:</strong> لمحبي الرياضة والمنافسة</li>
            </ul>

            <h2>اعتبار الوقت المتاح</h2>
            <p>فكر في كمية الوقت التي يمكنك تخصيصها للعب. إذا كان لديك وقت محدود، اختر ألعاب يمكن لعبها في جلسات قصيرة. أما إذا كان لديك وقت أكثر، يمكنك الاستمتاع بألعاب أعمق وأكثر تفصيلاً.</p>

            <h2>قراءة المراجعات والتقييمات</h2>
            <p>قبل اختيار أي لعبة، احرص على قراءة مراجعات اللاعبين الآخرين. هذا يساعدك على فهم نقاط القوة والضعف في اللعبة وما إذا كانت تناسب توقعاتك.</p>

            <h2>تجريب الألعاب المجانية أولاً</h2>
            <p>العديد من الألعاب تقدم إصدارات تجريبية مجانية. استفد من هذه الفرصة لتجربة اللعبة قبل الاستثمار فيها بالوقت أو المال.</p>

            <p>تذكر أن الهدف الأساسي من اللعب هو الاستمتاع والترفيه. اختر الألعاب التي تجعلك سعيداً ومسترخياً، وتجنب تلك التي تسبب لك التوتر أو الإحباط.</p>
        '''
    },
    {
        'filename': 'multiplayer-games-guide.html',
        'title': 'الألعاب متعددة اللاعبين: دليل شامل',
        'category': 'مراجعات',
        'date': '16 أغسطس 2024',
        'description': 'مراجعة شاملة لأفضل الألعاب متعددة اللاعبين ونصائح للعب الجماعي والتعاون مع الفريق',
        'icon': '⭐',
        'content': '''
            <p>الألعاب متعددة اللاعبين تقدم تجربة فريدة تختلف تماماً عن الألعاب الفردية. في هذا الدليل الشامل، سنستكشف أفضل الألعاب متعددة اللاعبين ونقدم نصائح للنجاح في اللعب الجماعي.</p>

            <h2>ما يميز الألعاب متعددة اللاعبين</h2>
            <p>التفاعل الاجتماعي هو جوهر الألعاب متعددة اللاعبين. تقدم هذه الألعاب فرصة للتواصل مع لاعبين من جميع أنحاء العالم، وبناء صداقات، وتطوير مهارات العمل الجماعي.</p>

            <h2>أنواع الألعاب متعددة اللاعبين</h2>
            <ul>
                <li><strong>ألعاب التعاون:</strong> حيث يعمل اللاعبون معاً لتحقيق هدف مشترك</li>
                <li><strong>ألعاب المنافسة:</strong> حيث يتنافس اللاعبون ضد بعضهم البعض</li>
                <li><strong>ألعاب المعارك الجماعية:</strong> فرق تتنافس في معارك استراتيجية</li>
                <li><strong>ألعاب البقاء:</strong> حيث يحاول اللاعبون البقاء أطول فترة ممكنة</li>
            </ul>

            <h2>نصائح للنجاح في اللعب الجماعي</h2>
            <h3>التواصل الفعال</h3>
            <p>التواصل هو مفتاح النجاح في الألعاب الجماعية. استخدم الميكروفون أو الدردشة النصية للتنسيق مع فريقك ومشاركة المعلومات المهمة.</p>

            <h3>احترام اللاعبين الآخرين</h3>
            <p>تذكر أن هناك أشخاص حقيقيون وراء الشخصيات في اللعبة. كن مهذباً ومحترماً، وتجنب السلوك السلبي أو التنمر.</p>

            <h3>تعلم دورك في الفريق</h3>
            <p>كل لاعب في الفريق له دور مهم. تعلم دورك وأتقنه، وتعاون مع زملائك لتحقيق النصر.</p>

            <h2>فوائد الألعاب متعددة اللاعبين</h2>
            <ul>
                <li>تطوير مهارات التواصل والقيادة</li>
                <li>بناء صداقات جديدة من مختلف أنحاء العالم</li>
                <li>تحسين قدرات العمل الجماعي</li>
                <li>تعلم التعامل مع الضغط والمنافسة</li>
                <li>الاستمتاع بتجارب لا يمكن تكرارها</li>
            </ul>

            <h2>تحديات الألعاب متعددة اللاعبين</h2>
            <p>بالرغم من المتعة، قد تواجه بعض التحديات مثل اللاعبين السلبيين أو مشاكل الاتصال. المفتاح هو التحلي بالصبر والتركيز على الجوانب الإيجابية.</p>

            <h2>كيفية العثور على اللاعبين المناسبين</h2>
            <p>ابحث عن مجتمعات ومنتديات اللاعبين، وانضم إلى المجموعات التي تشارك اهتماماتك ونمط لعبك. هذا يساعد في العثور على شركاء لعب متوافقين.</p>

            <p>الألعاب متعددة اللاعبين تقدم تجربة ثرية ومتنوعة. بالنهج الصحيح والعقلية الإيجابية، يمكن أن تصبح من أكثر أشكال الترفيه متعة وإثراءً.</p>
        '''
    },
    {
        'filename': 'online-gaming-safety.html',
        'title': 'نصائح الأمان أثناء اللعب عبر الإنترنت',
        'category': 'نصائح',
        'date': '14 أغسطس 2024',
        'description': 'دليل شامل للحفاظ على أمانك وخصوصيتك أثناء اللعب عبر الإنترنت وحماية معلوماتك الشخصية',
        'icon': '🔒',
        'content': '''
            <p>مع تزايد شعبية الألعاب عبر الإنترنت، أصبح من المهم جداً معرفة كيفية الحفاظ على أمانك وخصوصيتك أثناء اللعب. في هذا الدليل، سنقدم نصائح مهمة لضمان تجربة لعب آمنة وممتعة.</p>

            <h2>حماية المعلومات الشخصية</h2>
            <p>لا تشارك معلوماتك الشخصية مثل الاسم الكامل، العنوان، رقم الهاتف، أو المعلومات المالية مع لاعبين آخرين. استخدم اسماً مستعاراً وتجنب الكشف عن هويتك الحقيقية.</p>

            <h2>استخدام كلمات مرور قوية</h2>
            <p>استخدم كلمات مرور معقدة وفريدة لحسابات الألعاب. تأكد من أن كلمة المرور تحتوي على مزيج من الأحرف الكبيرة والصغيرة والأرقام والرموز الخاصة.</p>

            <h2>تفعيل المصادقة الثنائية</h2>
            <p>متى أمكن، فعّل المصادقة الثنائية لحساباتك. هذا يضيف طبقة حماية إضافية ويجعل من الصعب على المتسللين الوصول إلى حسابك.</p>

            <h2>التعامل مع التنمر الإلكتروني</h2>
            <p>إذا واجهت سلوكاً سلبياً أو تنمراً، لا تتردد في استخدام أدوات الحظر والإبلاغ المتوفرة في اللعبة. لا تشارك في النزاعات ولا ترد على الاستفزازات.</p>

            <h2>الحذر من عمليات الاحتيال</h2>
            <p>احذر من الرسائل التي تدعي أنك فزت بجوائز أو تطلب منك النقر على روابط مشبوهة. الشركات الحقيقية لن تطلب كلمات المرور أو المعلومات المالية عبر الرسائل.</p>

            <h2>التحكم في الخصوصية</h2>
            <p>راجع إعدادات الخصوصية في الألعاب التي تلعبها. تأكد من أن ملفك الشخصي مرئي للأصدقاء فقط وأن معلوماتك الشخصية محمية.</p>

            <h2>نصائح للأطفال والمراهقين</h2>
            <ul>
                <li>يجب على الوالدين مراقبة نشاط أطفالهم على الإنترنت</li>
                <li>تعليم الأطفال عدم مشاركة المعلومات الشخصية</li>
                <li>استخدام أدوات الرقابة الأبوية المتاحة</li>
                <li>تحديد أوقات معينة للعب</li>
                <li>مناقشة المخاطر المحتملة مع الأطفال</li>
            </ul>

            <h2>اختيار المواقع والمنصات الموثوقة</h2>
            <p>العب على مواقع ومنصات معروفة وموثوقة. تجنب تحميل الألعاب من مصادر غير معروفة أو مشبوهة.</p>

            <h2>الحفاظ على أمان الجهاز</h2>
            <p>تأكد من أن برامج مكافحة الفيروسات محدثة وتعمل بشكل صحيح. تجنب تحميل ملفات أو برامج من مصادر غير موثوقة.</p>

            <p>اللعب الآمن يضمن استمتاعك بالألعاب دون قلق. اتبع هذه النصائح وستتمكن من الاستمتاع بتجربة لعب رائعة وآمنة.</p>
        '''
    }
]

def create_article(article):
    """Create a blog article HTML file"""
    html_content = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{article['title']} - مدونة Kontextlora</title>
    <meta name="description" content="{article['description']}">
    <meta name="keywords" content="{article['title']}, ألعاب, نصائح, مدونة">
    
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/style.css">
    <link rel="icon" type="image/png" href="../images/favicon.png">
    
    <!-- Google AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXX"></script>
</head>
<body>
    <!-- Header -->
    <header class="header">
        <div class="container">
            <div class="header-content">
                <div class="logo">
                    <h1><a href="../index.html">🎮 Kontextlora</a></h1>
                </div>
                
                <nav class="main-nav">
                    <ul class="nav-menu">
                        <li><a href="../index.html">الرئيسية</a></li>
                        <li class="dropdown">
                            <a href="#" class="dropdown-toggle">الألعاب</a>
                            <ul class="dropdown-menu">
                                <li><a href="../games/puzzle-games.html">ألعاب الألغاز</a></li>
                                <li><a href="../games/action-games.html">ألعاب الأكشن</a></li>
                                <li><a href="../games/arcade-games.html">ألعاب الأركيد</a></li>
                                <li><a href="../games/educational-games.html">ألعاب تعليمية</a></li>
                            </ul>
                        </li>
                        <li><a href="index.html" class="active">المدونة</a></li>
                        <li><a href="../about.html">من نحن</a></li>
                        <li><a href="../contact.html">اتصل بنا</a></li>
                    </ul>
                </nav>
                
                <div class="search-box">
                    <input type="text" id="searchInput" placeholder="البحث في المدونة...">
                    <button type="submit" id="searchBtn">🔍</button>
                </div>
                
                <button class="mobile-menu-toggle" id="mobileMenuToggle">☰</button>
            </div>
        </div>
    </header>

    <!-- Breadcrumb -->
    <nav class="breadcrumb" style="background: var(--background-light); padding: 1rem 0;">
        <div class="container">
            <ol style="display: flex; list-style: none; gap: 0.5rem; margin: 0;">
                <li><a href="../index.html" style="color: var(--text-secondary);">الرئيسية</a></li>
                <li style="color: var(--text-light);">←</li>
                <li><a href="index.html" style="color: var(--text-secondary);">المدونة</a></li>
                <li style="color: var(--text-light);">←</li>
                <li style="color: var(--primary-color); font-weight: 600;">{article['title']}</li>
            </ol>
        </div>
    </nav>

    <!-- Article Content -->
    <article style="padding: 3rem 0;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto;">
                
                <!-- Article Header -->
                <header style="text-align: center; margin-bottom: 3rem;">
                    <div style="display: flex; justify-content: center; align-items: center; gap: 1rem; margin-bottom: 1rem;">
                        <span style="background: var(--primary-color); color: white; padding: 0.25rem 0.75rem; border-radius: var(--radius); font-size: 0.875rem;">{article['category']}</span>
                        <span style="color: var(--text-light); font-size: 0.875rem;">{article['date']}</span>
                        <span style="color: var(--text-light); font-size: 0.875rem;">⏱ 6 دقائق قراءة</span>
                    </div>
                    <h1 style="font-size: 2.5rem; color: var(--text-primary); margin-bottom: 1rem; line-height: 1.2;">
                        {article['title']}
                    </h1>
                    <p style="font-size: 1.125rem; color: var(--text-secondary); line-height: 1.6;">
                        {article['description']}
                    </p>
                </header>

                <!-- Featured Image -->
                <div style="margin-bottom: 3rem; text-align: center;">
                    <div style="width: 100%; height: 300px; background: linear-gradient(135deg, var(--primary-color), var(--secondary-color)); border-radius: var(--radius-lg); display: flex; align-items: center; justify-content: center; color: white; font-size: 4rem;">
                        {article['icon']}
                    </div>
                </div>

                <!-- Article Content -->
                <div style="font-size: 1.125rem; line-height: 1.8; color: var(--text-secondary);">
                    {article['content']}
                </div>

                <!-- AdSense Ad -->
                <div style="background: var(--background-light); padding: 1rem; border-radius: var(--radius); text-align: center; margin: 2rem 0;">
                    <div style="font-size: 0.875rem; color: var(--text-light); margin-bottom: 0.5rem;">إعلان</div>
                    <div style="height: 200px; background: var(--border); border-radius: var(--radius); display: flex; align-items: center; justify-content: center; color: var(--text-light);">
                        Google AdSense
                    </div>
                </div>

                <!-- Article Footer -->
                <footer style="border-top: 1px solid var(--border); padding-top: 2rem; margin-top: 3rem;">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                        <div>
                            <p style="color: var(--text-light); font-size: 0.875rem; margin: 0;">
                                نُشر في: {article['date']} | آخر تحديث: {article['date']}
                            </p>
                        </div>
                        <div style="display: flex; gap: 0.5rem;">
                            <button onclick="shareArticle('facebook')" style="background: #1877F2; color: white; border: none; padding: 0.5rem 1rem; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">شارك على فيسبوك</button>
                            <button onclick="shareArticle('twitter')" style="background: #1DA1F2; color: white; border: none; padding: 0.5rem 1rem; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">شارك على تويتر</button>
                        </div>
                    </div>
                </footer>

                <!-- Back to Blog -->
                <div style="text-align: center; margin-top: 2rem;">
                    <a href="index.html" style="display: inline-block; background: var(--primary-color); color: white; padding: 1rem 2rem; border-radius: var(--radius-lg); text-decoration: none; font-weight: 600;">← العودة إلى المدونة</a>
                </div>

            </div>
        </div>
    </article>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <div class="footer-logo">
                        <h3>🎮 Kontextlora</h3>
                        <p>موقعك الأول للألعاب المجانية والممتعة عبر الإنترنت</p>
                    </div>
                </div>

                <div class="footer-section">
                    <h4>روابط سريعة</h4>
                    <ul class="footer-links">
                        <li><a href="../index.html">الرئيسية</a></li>
                        <li><a href="../games/all-games.html">جميع الألعاب</a></li>
                        <li><a href="index.html">المدونة</a></li>
                        <li><a href="../about.html">من نحن</a></li>
                    </ul>
                </div>

                <div class="footer-section">
                    <h4>فئات الألعاب</h4>
                    <ul class="footer-links">
                        <li><a href="../games/puzzle-games.html">ألعاب ألغاز</a></li>
                        <li><a href="../games/action-games.html">ألعاب أكشن</a></li>
                        <li><a href="../games/educational-games.html">ألعاب تعليمية</a></li>
                        <li><a href="../games/arcade-games.html">ألعاب أركيد</a></li>
                    </ul>
                </div>

                <div class="footer-section">
                    <h4>معلومات قانونية</h4>
                    <ul class="footer-links">
                        <li><a href="../privacy-policy.html">سياسة الخصوصية</a></li>
                        <li><a href="../terms-of-service.html">شروط الخدمة</a></li>
                        <li><a href="../contact.html">اتصل بنا</a></li>
                        <li><a href="../sitemap.html">خريطة الموقع</a></li>
                    </ul>
                </div>
            </div>

            <div class="footer-bottom">
                <div class="footer-bottom-content">
                    <p>&copy; 2024 Kontextlora.online. جميع الحقوق محفوظة.</p>
                    <div class="social-links">
                        <a href="#" aria-label="فيسبوك">📘</a>
                        <a href="#" aria-label="تويتر">🐦</a>
                        <a href="#" aria-label="يوتيوب">📺</a>
                    </div>
                </div>
            </div>
        </div>
    </footer>

    <script src="../js/main.js"></script>
    
    <script>
        function shareArticle(platform) {{
            const url = encodeURIComponent(window.location.href);
            const title = encodeURIComponent('{article['title']} - مدونة Kontextlora');
            
            let shareUrl = '';
            switch(platform) {{
                case 'facebook':
                    shareUrl = 'https://www.facebook.com/sharer/sharer.php?u=' + url;
                    break;
                case 'twitter':
                    shareUrl = 'https://twitter.com/intent/tweet?url=' + url + '&text=' + title;
                    break;
            }}
            
            if (shareUrl) {{
                window.open(shareUrl, '_blank', 'width=600,height=400');
            }}
        }}
    </script>
</body>
</html>'''
    
    return html_content

def main():
    """Generate all blog articles"""
    blog_dir = 'blog'
    os.makedirs(blog_dir, exist_ok=True)
    
    print(f"Creating {len(articles)} blog articles...")
    
    for article in articles:
        try:
            html_content = create_article(article)
            
            filename = f"{blog_dir}/{article['filename']}"
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(html_content)
            
            print(f"Created: {filename} - {article['title']}")
            
        except Exception as e:
            print(f"Error creating {article['filename']}: {e}")
    
    print(f"Successfully created {len(articles)} blog articles!")

if __name__ == "__main__":
    main()