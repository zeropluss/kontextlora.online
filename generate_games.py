#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Game Page Generator for Kontextlora.online
Generates HTML pages for games from CSV data
"""

import csv
import os
import re
from html import escape

# Game categories translation
CATEGORY_TRANSLATION = {
    'platformer': {'ar': 'منصات', 'type': 'مغامرة'},
    'match-3': {'ar': 'تطابق ثلاثي', 'type': 'ألغاز'},
    'two-player': {'ar': 'لاعبين', 'type': 'جماعية'},
    'arcade': {'ar': 'أركيد', 'type': 'أركيد'},
    'hyper-casual': {'ar': 'ترفيهية', 'type': 'ترفيهية'},
    'action': {'ar': 'حركة', 'type': 'أكشن'},
    'adventure': {'ar': 'مغامرة', 'type': 'مغامرة'},
    'puzzle': {'ar': 'ألغاز', 'type': 'ألغاز'},
    'educational': {'ar': 'تعليمية', 'type': 'تعليمية'},
    'retro': {'ar': 'كلاسيكي', 'type': 'أركيد'},
    'io': {'ar': 'متعدد اللاعبين', 'type': 'أونلاين'},
    'all': {'ar': 'عامة', 'type': 'متنوعة'}
}

def clean_csv_field(field):
    """Clean CSV field by removing quotes"""
    return field.strip("'\"")

def translate_game_title(english_title):
    """Simple translation of common game titles"""
    translations = {
        'Ringo Starfish': 'رينغو ستارفيش',
        'Flower Matching': 'تطابق الزهور',
        'Baby Noob vs Heroman 2 Player': 'الطفل نووب ضد البطل',
        'Cyber Ball': 'الكرة السيبرانية',
        'Balloon Burst': 'انفجار البالونات',
        'Minecraft Blockman Go': 'ماينكرافت بلوك مان',
        'Adventure Quest': 'مغامرة الاستكشاف',
        'Falling Blocks 2048 - 2D': 'الكتل المتساقطة 2048',
        'Hetto 2': 'هيتو 2',
        'Line Creator - Match 3 Puzzle': 'صانع الخطوط - ألغاز التطابق'
    }
    return translations.get(english_title, english_title)

def generate_arabic_description(english_desc, category):
    """Generate Arabic description based on English description and category"""
    base_descriptions = {
        'platformer': 'استمتع بلعبة المنصات المثيرة هذه التي تتطلب مهارة وسرعة بديهة. تنقل عبر المستويات المختلفة واجمع النقاط والكنوز.',
        'match-3': 'لعبة ألغاز تطابق ممتعة تتحدى ذكاءك وقدرتك على التفكير الاستراتيجي. اربط الألوان المتشابهة واحصل على أعلى النقاط.',
        'two-player': 'لعبة مثيرة يمكن لعبها مع صديق أو أحد أفراد العائلة. تنافسوا معاً في تحديات شيقة ومليئة بالمرح.',
        'arcade': 'تجربة ألعاب أركيد كلاسيكية بأسلوب حديث. اختبر ردود أفعالك وحقق أفضل النتائج في هذه اللعبة السريعة.',
        'action': 'لعبة حركة مليئة بالإثارة والتشويق. واجه التحديات المختلفة واستخدم مهاراتك للتغلب على العقبات.',
        'adventure': 'انطلق في مغامرة شيقة واستكشف عوالم جديدة مليئة بالأسرار والكنوز. استمتع بقصة ممتعة وتحديات متنوعة.',
        'puzzle': 'تحدى عقلك مع هذه اللعبة الذكية التي تتطلب التفكير والتخطيط. حل الألغاز المختلفة وطور مهاراتك المعرفية.',
        'educational': 'لعبة تعليمية ممتعة تجمع بين المرح والتعلم. مناسبة لجميع الأعمار وتساعد على تطوير المهارات المختلفة.',
        'hyper-casual': 'لعبة بسيطة وممتعة يمكن لعبها في أي وقت. تحكم سهل وتجربة لعب مريحة للاستمتاع السريع.'
    }
    
    return base_descriptions.get(category, 'لعبة رائعة وممتعة تقدم تجربة لعب فريدة ومسلية للجميع.')

def create_game_html(game_data, similar_games):
    """Create HTML content for a game page"""
    
    # Extract game data
    game_id = clean_csv_field(game_data[0])
    english_title = clean_csv_field(game_data[1])
    slug = clean_csv_field(game_data[2])
    english_desc = clean_csv_field(game_data[3])
    category = clean_csv_field(game_data[4])
    orientation = clean_csv_field(game_data[5])
    width = clean_csv_field(game_data[7])
    height = clean_csv_field(game_data[8])
    cover_image = clean_csv_field(game_data[11])
    icon_image = clean_csv_field(game_data[12])
    game_url = clean_csv_field(game_data[13])
    
    # Translate and process data
    arabic_title = translate_game_title(english_title)
    arabic_category = CATEGORY_TRANSLATION.get(category, {'ar': category, 'type': category})
    arabic_category_type = arabic_category['type']
    arabic_description = generate_arabic_description(english_desc[:200], category)
    
    # Generate controls based on category
    controls = {
        'platformer': {'move': 'الأسهم: للحركة', 'jump': 'مسافة: للقفز', 'action': 'Ctrl: للهجوم'},
        'match-3': {'mouse': 'الفأرة: للنقر', 'drag': 'اسحب: للتحريك', 'action': 'انقر: للاختيار'},
        'arcade': {'keys': 'الأسهم: للتحكم', 'space': 'مسافة: للعمل', 'mouse': 'الفأرة: للهدف'},
        'puzzle': {'mouse': 'الفأرة: للتفاعل', 'think': 'فكر: للحل', 'drag': 'اسحب: للتحريك'}
    }
    
    game_controls = controls.get(category, {'mouse': 'الفأرة: للتحكم', 'keys': 'لوحة المفاتيح: للحركة', 'action': 'انقر: للعب'})
    
    # Calculate aspect ratio for iframe
    try:
        aspect_ratio = (int(height) / int(width)) * 100 if width and height else 75
    except:
        aspect_ratio = 75
    
    html_content = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>لعبة {arabic_title} - {arabic_category['type']} | Kontextlora</title>
    <meta name="description" content="{arabic_description[:160]}">
    <meta name="keywords" content="{arabic_title}, {arabic_category['ar']}, ألعاب مجانية, ألعاب أونلاين">
    
    <!-- Open Graph Meta Tags -->
    <meta property="og:title" content="لعبة {arabic_title} - {arabic_category['type']}">
    <meta property="og:description" content="{arabic_description[:100]}">
    <meta property="og:image" content="{cover_image}">
    <meta property="og:url" content="https://kontextlora.online/games/{slug}.html">
    <meta property="og:type" content="game">
    
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&family=Tajawal:wght@300;400;500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/style.css">
    <link rel="icon" type="image/png" href="../images/favicon.png">
    
    <!-- Google AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXX"></script>
    
    <!-- Schema Markup for Game -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Game",
        "name": "{arabic_title}",
        "description": "{escape(arabic_description)}",
        "genre": "{arabic_category['type']}",
        "gamePlatform": "Web Browser",
        "image": "{cover_image}",
        "url": "https://kontextlora.online/games/{slug}.html",
        "applicationCategory": "Game"
    }}
    </script>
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
                                <li><a href="puzzle-games.html">ألعاب الألغاز</a></li>
                                <li><a href="action-games.html">ألعاب الأكشن</a></li>
                                <li><a href="arcade-games.html">ألعاب الأركيد</a></li>
                                <li><a href="educational-games.html">ألعاب تعليمية</a></li>
                            </ul>
                        </li>
                        <li><a href="../blog/index.html">المدونة</a></li>
                        <li><a href="../about.html">من نحن</a></li>
                        <li><a href="../contact.html">اتصل بنا</a></li>
                    </ul>
                </nav>
                
                <div class="search-box">
                    <input type="text" id="searchInput" placeholder="البحث عن الألعاب...">
                    <button type="submit" id="searchBtn">🔍</button>
                </div>
                
                <button class="mobile-menu-toggle" id="mobileMenuToggle">☰</button>
            </div>
        </div>
    </header>

    <!-- Breadcrumb -->
    <nav class="breadcrumb" style="background: var(--background-light); padding: 1rem 0;">
        <div class="container">
            <ol style="display: flex; list-style: none; gap: 0.5rem; margin: 0; font-size: 0.875rem;">
                <li><a href="../index.html" style="color: var(--text-secondary);">الرئيسية</a></li>
                <li style="color: var(--text-light);">←</li>
                <li><a href="{category}-games.html" style="color: var(--text-secondary);">ألعاب {arabic_category['ar']}</a></li>
                <li style="color: var(--text-light);">←</li>
                <li style="color: var(--primary-color); font-weight: 600;">{arabic_title}</li>
            </ol>
        </div>
    </nav>

    <!-- Game Header -->
    <section style="background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%); color: white; padding: 2rem 0;">
        <div class="container">
            <div style="display: grid; grid-template-columns: auto 1fr auto; gap: 2rem; align-items: center;">
                <div style="width: 80px; height: 80px; border-radius: var(--radius-lg); overflow: hidden; background: white; padding: 0.5rem;">
                    <img src="{icon_image}" alt="{arabic_title}" style="width: 100%; height: 100%; object-fit: cover; border-radius: var(--radius);">
                </div>
                <div>
                    <h1 style="color: white; margin-bottom: 0.5rem; font-size: 2.5rem;">{arabic_title}</h1>
                    <div style="display: flex; gap: 1rem; align-items: center; flex-wrap: wrap;">
                        <span style="background: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem; border-radius: var(--radius); font-size: 0.875rem;">{arabic_category['type']}</span>
                        <span style="background: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem; border-radius: var(--radius); font-size: 0.875rem;">{arabic_category['ar']}</span>
                        <span style="color: var(--warning); font-weight: 600;">⭐ 4.5</span>
                    </div>
                </div>
                <button onclick="scrollToGame()" style="background: white; color: var(--primary-color); padding: 1rem 2rem; border: none; border-radius: var(--radius-lg); font-weight: 600; cursor: pointer; font-size: 1rem;">
                    🎮 العب الآن
                </button>
            </div>
        </div>
    </section>

    <!-- Game Content -->
    <section style="padding: 2rem 0;">
        <div class="container">
            <div style="display: grid; grid-template-columns: 1fr 300px; gap: 2rem;">
                <!-- Main Content -->
                <div>
                    <!-- Game iframe -->
                    <div id="gameContainer" style="background: var(--background); padding: 1rem; border-radius: var(--radius-lg); box-shadow: var(--shadow-lg); margin-bottom: 2rem;">
                        <div style="position: relative; width: 100%; height: 0; padding-bottom: {aspect_ratio}%; overflow: hidden; border-radius: var(--radius);">
                            <iframe 
                                src="{game_url}"
                                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: none;"
                                allowfullscreen
                                loading="lazy">
                            </iframe>
                        </div>
                        <div style="margin-top: 1rem; text-align: center;">
                            <button onclick="toggleFullscreen()" style="background: var(--primary-color); color: white; padding: 0.5rem 1rem; border: none; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">
                                🔍 شاشة كاملة
                            </button>
                        </div>
                    </div>

                    <!-- Game Description -->
                    <div style="background: var(--background); padding: 2rem; border-radius: var(--radius-lg); box-shadow: var(--shadow); margin-bottom: 2rem;">
                        <h2 style="color: var(--primary-color); margin-bottom: 1rem;">وصف اللعبة</h2>
                        <p style="font-size: 1.125rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 1.5rem;">
                            {arabic_description}
                        </p>
                        
                        <p style="color: var(--text-secondary); margin-bottom: 1rem;">
                            هذه اللعبة من فئة {arabic_category['type']} وتوفر تجربة لعب ممتعة ومسلية. 
                            تتميز بتصميم جذاب وأسلوب لعب سهل التعلم صعب الإتقان، مما يجعلها مناسبة لجميع الأعمار.
                        </p>
                    </div>

                    <!-- How to Play -->
                    <div style="background: var(--background); padding: 2rem; border-radius: var(--radius-lg); box-shadow: var(--shadow); margin-bottom: 2rem;">
                        <h2 style="color: var(--primary-color); margin-bottom: 1rem;">كيفية اللعب</h2>
                        
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem;">
                            <div style="background: var(--secondary-color); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">⌨️</div>
                                <h4 style="color: white; margin-bottom: 1rem;">أزرار التحكم</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    {"".join([f"<p>{v}</p>" for v in game_controls.values()])}
                                </div>
                            </div>
                            
                            <div style="background: var(--accent-color); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">🎯</div>
                                <h4 style="color: white; margin-bottom: 1rem;">الهدف</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    <p>حقق أفضل النتائج</p>
                                    <p>تقدم في المستويات</p>
                                    <p>استمتع باللعب</p>
                                </div>
                            </div>
                            
                            <div style="background: var(--warning); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">💡</div>
                                <h4 style="color: white; margin-bottom: 1rem;">نصائح</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    <p>تدرب على التحكم</p>
                                    <p>كن صبوراً ومثابراً</p>
                                    <p>استمتع بوقتك</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- AdSense Ad -->
                    <div style="background: var(--background-light); padding: 1rem; border-radius: var(--radius); text-align: center; margin-bottom: 2rem;">
                        <div style="font-size: 0.875rem; color: var(--text-light); margin-bottom: 0.5rem;">إعلان</div>
                        <div style="height: 200px; background: var(--border); border-radius: var(--radius); display: flex; align-items: center; justify-content: center; color: var(--text-light);">
                            Google AdSense
                        </div>
                    </div>
                </div>

                <!-- Sidebar -->
                <div>
                    <!-- Game Info -->
                    <div style="background: var(--background); padding: 1.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow); margin-bottom: 1.5rem;">
                        <h3 style="color: var(--primary-color); margin-bottom: 1rem;">معلومات اللعبة</h3>
                        <div style="display: grid; gap: 0.75rem; font-size: 0.875rem;">
                            <div style="display: flex; justify-content: space-between;">
                                <span style="color: var(--text-light);">الفئة:</span>
                                <span style="color: var(--text-primary); font-weight: 600;">{arabic_category['type']}</span>
                            </div>
                            <div style="display: flex; justify-content: space-between;">
                                <span style="color: var(--text-light);">النوع:</span>
                                <span style="color: var(--text-primary); font-weight: 600;">{arabic_category['ar']}</span>
                            </div>
                            <div style="display: flex; justify-content: space-between;">
                                <span style="color: var(--text-light);">اللاعبون:</span>
                                <span style="color: var(--text-primary); font-weight: 600;">{"لاعبين" if "two-player" in category else "لاعب واحد"}</span>
                            </div>
                            <div style="display: flex; justify-content: space-between;">
                                <span style="color: var(--text-light);">التقييم:</span>
                                <span style="color: var(--warning); font-weight: 600;">⭐ 4.5/5</span>
                            </div>
                            <div style="display: flex; justify-content: space-between;">
                                <span style="color: var(--text-light);">المنصة:</span>
                                <span style="color: var(--text-primary); font-weight: 600;">متصفح الويب</span>
                            </div>
                        </div>
                    </div>

                    <!-- Similar Games -->
                    <div style="background: var(--background); padding: 1.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow); margin-bottom: 1.5rem;">
                        <h3 style="color: var(--primary-color); margin-bottom: 1rem;">ألعاب مشابهة</h3>
                        <div style="display: grid; gap: 1rem;">
                            {"".join([
                            f'<a href="{similar["slug"]}.html" style="display: flex; gap: 0.75rem; text-decoration: none; padding: 0.75rem; border-radius: var(--radius); background: var(--background-light); transition: var(--transition);" onmouseover="this.style.background=\'var(--primary-lighter)\'" onmouseout="this.style.background=\'var(--background-light)\'"><img src="{similar["icon"]}" alt="{similar["title"]}" style="width: 40px; height: 40px; border-radius: var(--radius);"><div><div style="font-weight: 600; color: var(--text-primary); font-size: 0.875rem;">{similar["title"]}</div><div style="color: var(--text-light); font-size: 0.75rem;">{similar["category"]}</div></div></a>'
                            for similar in similar_games[:3]])}
                        </div>
                    </div>

                    <!-- Share Game -->
                    <div style="background: var(--background); padding: 1.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow);">
                        <h3 style="color: var(--primary-color); margin-bottom: 1rem;">شارك اللعبة</h3>
                        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
                            <button onclick="shareGame('facebook')" style="background: #1877F2; color: white; border: none; padding: 0.5rem 1rem; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">فيسبوك</button>
                            <button onclick="shareGame('twitter')" style="background: #1DA1F2; color: white; border: none; padding: 0.5rem 1rem; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">تويتر</button>
                            <button onclick="copyGameLink()" style="background: var(--secondary-color); color: white; border: none; padding: 0.5rem 1rem; border-radius: var(--radius); cursor: pointer; font-size: 0.875rem;">نسخ الرابط</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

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
                        <li><a href="all-games.html">جميع الألعاب</a></li>
                        <li><a href="../blog/index.html">المدونة</a></li>
                        <li><a href="../about.html">من نحن</a></li>
                    </ul>
                </div>

                <div class="footer-section">
                    <h4>فئات الألعاب</h4>
                    <ul class="footer-links">
                        <li><a href="puzzle-games.html">ألعاب ألغاز</a></li>
                        <li><a href="action-games.html">ألعاب أكشن</a></li>
                        <li><a href="educational-games.html">ألعاب تعليمية</a></li>
                        <li><a href="arcade-games.html">ألعاب أركيد</a></li>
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
    
    <!-- Game-specific JavaScript -->
    <script>
        function scrollToGame() {{
            document.getElementById('gameContainer').scrollIntoView({{ 
                behavior: 'smooth',
                block: 'center'
            }});
        }}

        function toggleFullscreen() {{
            const iframe = document.querySelector('iframe');
            if (iframe.requestFullscreen) {{
                iframe.requestFullscreen();
            }} else if (iframe.webkitRequestFullscreen) {{
                iframe.webkitRequestFullscreen();
            }} else if (iframe.msRequestFullscreen) {{
                iframe.msRequestFullscreen();
            }}
        }}

        function shareGame(platform) {{
            const url = encodeURIComponent(window.location.href);
            const title = encodeURIComponent('لعبة {arabic_title} - {arabic_category_type}');
            
            let shareUrl = '';
            switch(platform) {{
                case 'facebook':
                    shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${{url}}`;
                    break;
                case 'twitter':
                    shareUrl = `https://twitter.com/intent/tweet?url=${{url}}&text=${{title}}`;
                    break;
            }}
            
            if (shareUrl) {{
                window.open(shareUrl, '_blank', 'width=600,height=400');
            }}
        }}

        function copyGameLink() {{
            navigator.clipboard.writeText(window.location.href).then(function() {{
                alert('تم نسخ رابط اللعبة!');
            }}).catch(function() {{
                const textArea = document.createElement('textarea');
                textArea.value = window.location.href;
                document.body.appendChild(textArea);
                textArea.select();
                document.execCommand('copy');
                document.body.removeChild(textArea);
                alert('تم نسخ رابط اللعبة!');
            }});
        }}

        window.addEventListener('load', function() {{
            if (typeof gtag !== 'undefined') {{
                gtag('event', 'game_loaded', {{
                    'game_name': '{arabic_title}',
                    'event_category': 'Games'
                }});
            }}
        }});
    </script>
</body>
</html>'''
    
    return html_content

def main():
    """Main function to generate game pages"""
    csv_file = 'random-games.csv'
    games_dir = 'games'
    
    # Create games directory if it doesn't exist
    os.makedirs(games_dir, exist_ok=True)
    
    # Read games data
    games_data = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                if len(row) >= 14:  # Ensure we have all required fields
                    games_data.append(row)
    except FileNotFoundError:
        print(f"Error: {csv_file} not found!")
        return
    
    print(f"Found {len(games_data)} games to process...")
    
    # Generate HTML pages for each game
    for i, game_data in enumerate(games_data):
        if i >= 30:  # Limit to 30 games as requested
            break
            
        try:
            slug = clean_csv_field(game_data[2])
            english_title = clean_csv_field(game_data[1])
            category = clean_csv_field(game_data[4])
            icon_image = clean_csv_field(game_data[12])
            
            # Create similar games list (excluding current game)
            similar_games = []
            for other_game in games_data:
                if other_game != game_data and len(similar_games) < 3:
                    similar_games.append({
                        'title': translate_game_title(clean_csv_field(other_game[1])),
                        'slug': clean_csv_field(other_game[2]),
                        'category': CATEGORY_TRANSLATION.get(clean_csv_field(other_game[4]), {'ar': 'متنوعة'})['ar'],
                        'icon': clean_csv_field(other_game[12])
                    })
            
            # Generate HTML content
            html_content = create_game_html(game_data, similar_games)
            
            # Write to file
            filename = f"{games_dir}/{slug}.html"
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(html_content)
            
            print(f"Generated: {filename} - {translate_game_title(english_title)}")
            
        except Exception as e:
            print(f"Error generating page for game {i+1}: {e}")
            continue
    
    print(f"Successfully generated {min(len(games_data), 30)} game pages!")

if __name__ == "__main__":
    main()