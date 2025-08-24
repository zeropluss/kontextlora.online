#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Game Page Generator for Kontextlora.online
"""

import csv
import os

def clean_field(field):
    return field.strip("'\"")

def get_arabic_title(english_title):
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
        'Line Creator - Match 3 Puzzle': 'صانع الخطوط'
    }
    return translations.get(english_title, english_title)

def get_arabic_category(category):
    categories = {
        'platformer': 'منصات',
        'match-3': 'ألغاز',
        'two-player': 'جماعية', 
        'arcade': 'أركيد',
        'action': 'أكشن',
        'adventure': 'مغامرة',
        'puzzle': 'ألغاز',
        'educational': 'تعليمية',
        'hyper-casual': 'ترفيهية'
    }
    return categories.get(category, 'متنوعة')

def create_game_page(game_data):
    # Extract data
    game_id = clean_field(game_data[0])
    english_title = clean_field(game_data[1])
    slug = clean_field(game_data[2])
    description = clean_field(game_data[3])
    category = clean_field(game_data[4])
    width = clean_field(game_data[7])
    height = clean_field(game_data[8])
    cover_image = clean_field(game_data[11])
    icon_image = clean_field(game_data[12])
    game_url = clean_field(game_data[13])
    
    arabic_title = get_arabic_title(english_title)
    arabic_category = get_arabic_category(category)
    
    # Calculate aspect ratio
    try:
        aspect_ratio = (int(height) / int(width)) * 100 if width and height else 75
    except:
        aspect_ratio = 75
    
    html_template = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>لعبة ARABIC_TITLE - ARABIC_CATEGORY | Kontextlora</title>
    <meta name="description" content="العب ARABIC_TITLE مجاناً على موقع Kontextlora. لعبة ARABIC_CATEGORY ممتعة ومسلية للجميع.">
    <meta name="keywords" content="ARABIC_TITLE, ARABIC_CATEGORY, ألعاب مجانية, ألعاب أونلاين">
    
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/style.css">
    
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
                <li><a href="all-games.html" style="color: var(--text-secondary);">جميع الألعاب</a></li>
                <li style="color: var(--text-light);">←</li>
                <li style="color: var(--primary-color); font-weight: 600;">ARABIC_TITLE</li>
            </ol>
        </div>
    </nav>

    <!-- Game Header -->
    <section style="background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%); color: white; padding: 2rem 0;">
        <div class="container">
            <div style="display: grid; grid-template-columns: auto 1fr auto; gap: 2rem; align-items: center;">
                <div style="width: 80px; height: 80px; border-radius: var(--radius-lg); overflow: hidden; background: white; padding: 0.5rem;">
                    <img src="ICON_IMAGE" alt="ARABIC_TITLE" style="width: 100%; height: 100%; object-fit: cover; border-radius: var(--radius);">
                </div>
                <div>
                    <h1 style="color: white; margin-bottom: 0.5rem; font-size: 2.5rem;">ARABIC_TITLE</h1>
                    <div style="display: flex; gap: 1rem; align-items: center; flex-wrap: wrap;">
                        <span style="background: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem; border-radius: var(--radius); font-size: 0.875rem;">ARABIC_CATEGORY</span>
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
                        <div style="position: relative; width: 100%; height: 0; padding-bottom: ASPECT_RATIO%; overflow: hidden; border-radius: var(--radius);">
                            <iframe 
                                src="GAME_URL"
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
                            استمتع بلعبة ARABIC_TITLE الشيقة والممتعة! هذه اللعبة من فئة ARABIC_CATEGORY تقدم تجربة لعب 
                            فريدة ومسلية تناسب جميع الأعمار. تحتوي على رسومات جميلة وأسلوب لعب ممتع يجعلك تستمتع 
                            بكل لحظة في اللعب.
                        </p>
                        
                        <p style="color: var(--text-secondary); margin-bottom: 1rem;">
                            تتميز هذه اللعبة بسهولة التحكم والواجهة البسيطة، مما يجعلها مناسبة للمبتدئين والمحترفين على حد سواء. 
                            استكشف عالم مليء بالتحديات والمتعة واختبر مهاراتك في هذه التجربة الرائعة.
                        </p>
                    </div>

                    <!-- How to Play -->
                    <div style="background: var(--background); padding: 2rem; border-radius: var(--radius-lg); box-shadow: var(--shadow); margin-bottom: 2rem;">
                        <h2 style="color: var(--primary-color); margin-bottom: 1rem;">كيفية اللعب</h2>
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem;">
                            <div style="background: var(--secondary-color); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">⌨️</div>
                                <h4 style="color: white; margin-bottom: 1rem;">التحكم</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    <p>الفأرة: للتحكم</p>
                                    <p>لوحة المفاتيح: للحركة</p>
                                </div>
                            </div>
                            
                            <div style="background: var(--accent-color); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">🎯</div>
                                <h4 style="color: white; margin-bottom: 1rem;">الهدف</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    <p>حقق أفضل النتائج</p>
                                    <p>استمتع باللعب</p>
                                </div>
                            </div>
                            
                            <div style="background: var(--warning); color: white; padding: 1.5rem; border-radius: var(--radius); text-align: center;">
                                <div style="font-size: 2rem; margin-bottom: 1rem;">💡</div>
                                <h4 style="color: white; margin-bottom: 1rem;">نصائح</h4>
                                <div style="font-size: 0.875rem; opacity: 0.9;">
                                    <p>تدرب على التحكم</p>
                                    <p>كن صبوراً</p>
                                </div>
                            </div>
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
                                <span style="color: var(--text-primary); font-weight: 600;">ARABIC_CATEGORY</span>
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
    
    <script>
        function scrollToGame() {
            document.getElementById('gameContainer').scrollIntoView({ 
                behavior: 'smooth',
                block: 'center'
            });
        }

        function toggleFullscreen() {
            const iframe = document.querySelector('iframe');
            if (iframe.requestFullscreen) {
                iframe.requestFullscreen();
            } else if (iframe.webkitRequestFullscreen) {
                iframe.webkitRequestFullscreen();
            } else if (iframe.msRequestFullscreen) {
                iframe.msRequestFullscreen();
            }
        }

        function shareGame(platform) {
            const url = encodeURIComponent(window.location.href);
            const title = encodeURIComponent('لعبة ARABIC_TITLE');
            
            let shareUrl = '';
            switch(platform) {
                case 'facebook':
                    shareUrl = 'https://www.facebook.com/sharer/sharer.php?u=' + url;
                    break;
                case 'twitter':
                    shareUrl = 'https://twitter.com/intent/tweet?url=' + url + '&text=' + title;
                    break;
            }
            
            if (shareUrl) {
                window.open(shareUrl, '_blank', 'width=600,height=400');
            }
        }

        function copyGameLink() {
            navigator.clipboard.writeText(window.location.href).then(function() {
                alert('تم نسخ رابط اللعبة!');
            });
        }
    </script>
</body>
</html>'''
    
    # Replace placeholders
    html_content = html_template.replace('ARABIC_TITLE', arabic_title)
    html_content = html_content.replace('ARABIC_CATEGORY', arabic_category)
    html_content = html_content.replace('ICON_IMAGE', icon_image)
    html_content = html_content.replace('GAME_URL', game_url)
    html_content = html_content.replace('ASPECT_RATIO', str(aspect_ratio))
    
    return html_content

def main():
    csv_file = 'random-games.csv'
    games_dir = 'games'
    
    os.makedirs(games_dir, exist_ok=True)
    
    games_data = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                if len(row) >= 14:
                    games_data.append(row)
    except FileNotFoundError:
        print(f"Error: {csv_file} not found!")
        return
    
    print(f"Found {len(games_data)} games to process...")
    
    # Generate pages for first 29 games (we already have ringo-starfish.html)
    count = 0
    for i, game_data in enumerate(games_data):
        if count >= 29:  # Limit to 29 more games (plus existing one = 30 total)
            break
            
        try:
            slug = clean_field(game_data[2])
            
            # Skip if ringo-starfish (already created manually)
            if slug == 'ringo-starfish':
                continue
                
            english_title = clean_field(game_data[1])
            arabic_title = get_arabic_title(english_title)
            
            html_content = create_game_page(game_data)
            
            filename = f"{games_dir}/{slug}.html"
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(html_content)
            
            print(f"Generated: {filename} - {arabic_title}")
            count += 1
            
        except Exception as e:
            print(f"Error generating page for game {i+1}: {e}")
            continue
    
    print(f"Successfully generated {count} additional game pages!")
    print(f"Total games: {count + 1} (including ringo-starfish.html)")

if __name__ == "__main__":
    main()