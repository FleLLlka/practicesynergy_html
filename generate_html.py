#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Программа для генерации интерактивной HTML-страницы с информацией об Университете «Синергия»
Кейс-задача № 5
При клике на шрифт он применяется ко всей странице
"""

import os
import sys
from datetime import datetime


def get_organization_data():
    """Возвращает словарь с данными об организации"""
    return {
        'full_name': 'Негосударственное образовательное частное учреждение высшего образования «Московский финансово-промышленный университет «Синергия»',
        'short_name': 'Университет «Синергия»',
        'legal_form': 'Негосударственное образовательное частное учреждение',
        'founded_year': '1995',
        'legal_address': '129090, г. Москва, ул. Мещанская, д. 9/14, стр. 1',
        'website': 'synergy.ru',
        'website_url': 'https://synergy.ru',
        'students_count': 'более 200 000',
        'faculties_count': '47',
        'regions_count': '67',
        'license': 'Л035-00115-77/00096836',
        'activities': 'Высшее образование (бакалавриат, специалитет, магистратура, аспирантура), дополнительное профессиональное образование, научно-исследовательская деятельность'
    }


def get_fonts_data():
    """Возвращает список шрифтов для демонстрации"""
    return [
        {
            'id': 'official',
            'name': 'Официальный шрифт (Roboto)',
            'family': 'Roboto',
            'type': 'sans-serif',
            'css_class': 'font-official',
            'is_official': True
        },
        {
            'id': 'variant1',
            'name': 'Вариант 1: Montserrat',
            'family': 'Montserrat',
            'type': 'sans-serif',
            'css_class': 'font-montserrat',
            'is_official': False
        },
        {
            'id': 'variant2',
            'name': 'Вариант 2: Open Sans',
            'family': 'Open Sans',
            'type': 'sans-serif',
            'css_class': 'font-opensans',
            'is_official': False
        },
        {
            'id': 'variant3',
            'name': 'Вариант 3: Lora',
            'family': 'Lora',
            'type': 'serif',
            'css_class': 'font-lora',
            'is_official': False
        },
        {
            'id': 'variant4',
            'name': 'Вариант 4: Playfair Display',
            'family': 'Playfair Display',
            'type': 'serif',
            'css_class': 'font-playfair',
            'is_official': False
        },
        {
            'id': 'variant5',
            'name': 'Вариант 5: Comfortaa',
            'family': 'Comfortaa',
            'type': 'sans-serif',
            'css_class': 'font-comfortaa',
            'is_official': False
        }
    ]


def generate_font_links(fonts):
    """Генерирует теги link для подключения шрифтов из Google Fonts"""
    links = []
    for font in fonts:
        family = font['family'].replace(' ', '+')
        links.append(
            f'    <link href="https://fonts.googleapis.com/css2?family={family}:wght@300;400;500;600;700;900&display=swap" rel="stylesheet">'
        )
    return '\n'.join(sorted(set(links)))


def generate_css():
    """Генерирует CSS-стили для страницы"""
    return """
        /* ====================================================
           ОБЩИЕ СТИЛИ
           ==================================================== */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
            padding: 40px 20px;
            font-family: 'Roboto', sans-serif;
            transition: font-family 0.3s ease;
        }

        .container {
            max-width: 1100px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
            padding: 50px 60px;
            transition: font-family 0.3s ease;
        }

        /* ====================================================
           ЗАГОЛОВОК
           ==================================================== */
        .header {
            text-align: center;
            border-bottom: 3px solid #1a237e;
            padding-bottom: 25px;
            margin-bottom: 35px;
        }

        .header .organization-name {
            font-weight: 900;
            font-size: 36px;
            color: #1a237e;
            letter-spacing: 1px;
            transition: font-family 0.3s ease;
        }

        .header .organization-name span {
            color: #e53935;
        }

        .header .subtitle {
            font-weight: 300;
            font-size: 16px;
            color: #666;
            margin-top: 8px;
            letter-spacing: 2px;
            transition: font-family 0.3s ease;
        }

        /* ====================================================
           ИНФОРМАЦИЯ ОБ ОРГАНИЗАЦИИ
           ==================================================== */
        .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin: 30px 0 40px;
        }

        .info-card {
            background: #f8f9ff;
            border-radius: 12px;
            padding: 18px 24px;
            border-left: 4px solid #1a237e;
            transition: transform 0.2s, box-shadow 0.2s, font-family 0.3s ease;
        }

        .info-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(26, 35, 126, 0.15);
        }

        .info-card .label {
            font-weight: 600;
            font-size: 12px;
            color: #1a237e;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            margin-bottom: 5px;
            transition: font-family 0.3s ease;
        }

        .info-card .value {
            font-weight: 400;
            font-size: 15px;
            color: #333;
            line-height: 1.6;
            transition: font-family 0.3s ease;
        }

        .info-card .value a {
            color: #1a237e;
            text-decoration: none;
            font-weight: 500;
        }

        .info-card .value a:hover {
            text-decoration: underline;
        }

        .info-card.full-width {
            grid-column: 1 / -1;
        }

        /* ====================================================
           ДЕМОНСТРАЦИЯ ШРИФТОВ
           ==================================================== */
        .fonts-section {
            margin: 35px 0 20px;
            padding: 30px 35px;
            background: #fafafa;
            border-radius: 16px;
            border: 1px solid #e8e8e8;
        }

        .fonts-section h2 {
            font-weight: 500;
            font-size: 20px;
            color: #333;
            margin-bottom: 20px;
            transition: font-family 0.3s ease;
        }

        .fonts-section h2 .hint {
            font-size: 14px;
            font-weight: 300;
            color: #999;
        }

        .font-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }

        .font-item {
            background: white;
            border-radius: 10px;
            padding: 14px 20px;
            border: 2px solid #e8e8e8;
            cursor: pointer;
            transition: border-color 0.3s, box-shadow 0.3s, transform 0.2s, background 0.3s;
            position: relative;
        }

        .font-item:hover {
            border-color: #1a237e;
            box-shadow: 0 4px 15px rgba(26, 35, 126, 0.15);
            transform: translateY(-2px);
        }

        .font-item.active {
            border-color: #1a237e;
            background: #e8eaf6;
            box-shadow: 0 4px 15px rgba(26, 35, 126, 0.2);
        }

        .font-item .label {
            font-size: 11px;
            font-weight: 600;
            color: #999;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 6px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .font-item .label .active-badge {
            display: none;
            background: #1a237e;
            color: white;
            padding: 2px 10px;
            border-radius: 12px;
            font-size: 9px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .font-item.active .label .active-badge {
            display: inline-block;
        }

        .font-item .sample {
            font-size: 20px;
            color: #222;
            transition: font-family 0.3s ease;
        }

        /* ----- Классы для демонстрации шрифтов в карточках ----- */
        .font-official .sample { font-family: 'Roboto', sans-serif; }
        .font-montserrat .sample { font-family: 'Montserrat', sans-serif; }
        .font-opensans .sample { font-family: 'Open Sans', sans-serif; }
        .font-lora .sample { font-family: 'Lora', serif; }
        .font-playfair .sample { font-family: 'Playfair Display', serif; }
        .font-comfortaa .sample { font-family: 'Comfortaa', sans-serif; }

        /* ====================================================
           ИНДИКАТОР ТЕКУЩЕГО ШРИФТА
           ==================================================== */
        .current-font-indicator {
            text-align: center;
            padding: 12px;
            margin-bottom: 20px;
            background: #e8eaf6;
            border-radius: 10px;
            font-size: 14px;
            color: #1a237e;
            transition: font-family 0.3s ease;
        }

        .current-font-indicator strong {
            font-weight: 700;
        }

        .current-font-indicator .font-name {
            font-weight: 700;
            color: #e53935;
        }

        /* ====================================================
           ФУТЕР
           ==================================================== */
        .footer {
            margin-top: 40px;
            padding-top: 25px;
            border-top: 2px solid #e8eaf6;
            text-align: center;
            font-size: 13px;
            color: #999;
            letter-spacing: 0.5px;
            transition: font-family 0.3s ease;
        }

        .footer .badge {
            display: inline-block;
            background: #1a237e;
            color: white;
            padding: 4px 16px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 500;
            letter-spacing: 0.5px;
        }

        /* ====================================================
           АДАПТИВНОСТЬ
           ==================================================== */
        @media (max-width: 768px) {
            .container {
                padding: 25px 20px;
            }
            .info-grid {
                grid-template-columns: 1fr;
            }
            .font-grid {
                grid-template-columns: 1fr;
            }
            .header .organization-name {
                font-size: 26px;
            }
        }
    """


def generate_javascript(fonts):
    """Генерирует JavaScript для смены шрифтов при клике"""
    
    # Создаем массив объектов со шрифтами
    fonts_json = []
    for font in fonts:
        fonts_json.append({
            'id': font['id'],
            'name': font['name'],
            'family': font['family'],
            'type': font['type'],
            'isOfficial': font.get('is_official', False)
        })
    
    # Преобразуем в JSON строку
    import json
    fonts_json_str = json.dumps(fonts_json, ensure_ascii=False)
    
    return f"""
    <script>
        // Данные о шрифтах
        const fonts = {fonts_json_str};
        
        // Текущий активный шрифт
        let currentFont = fonts[0]; // По умолчанию официальный
        
        // Функция для применения шрифта ко всей странице
        function applyFont(font) {{
            // Обновляем текущий шрифт
            currentFont = font;
            
            // Применяем шрифт ко всем элементам на странице
            const elements = document.querySelectorAll('body, .container, .organization-name, .subtitle, .info-card, .info-card .label, .info-card .value, .fonts-section h2, .footer, .current-font-indicator');
            elements.forEach(el => {{
                el.style.fontFamily = `'${{font.family}}', ${{font.type}}`;
            }});
            
            // Обновляем индикатор текущего шрифта
            const indicator = document.getElementById('currentFontIndicator');
            if (indicator) {{
                const nameSpan = indicator.querySelector('.font-name');
                if (nameSpan) {{
                    nameSpan.textContent = font.name;
                }}
            }}
            
            // Обновляем активные классы у карточек шрифтов
            document.querySelectorAll('.font-item').forEach(item => {{
                item.classList.remove('active');
                const fontId = item.getAttribute('data-font-id');
                if (fontId === font.id) {{
                    item.classList.add('active');
                }}
            }});
        }}
        
        // Функция для восстановления официального шрифта
        function resetToOfficial() {{
            const official = fonts.find(f => f.isOfficial === true);
            if (official) {{
                applyFont(official);
            }}
        }}
        
        // Инициализация при загрузке страницы
        document.addEventListener('DOMContentLoaded', function() {{
            // Находим официальный шрифт
            const official = fonts.find(f => f.isOfficial === true);
            if (official) {{
                applyFont(official);
            }}
            
            // Добавляем обработчики кликов на карточки шрифтов
            document.querySelectorAll('.font-item').forEach(item => {{
                item.addEventListener('click', function() {{
                    const fontId = this.getAttribute('data-font-id');
                    const font = fonts.find(f => f.id === fontId);
                    if (font) {{
                        applyFont(font);
                    }}
                }});
                
                // Добавляем стиль курсора
                item.style.cursor = 'pointer';
            }});
            
            // Добавляем обработчик для кнопки сброса
            const resetBtn = document.getElementById('resetFontBtn');
            if (resetBtn) {{
                resetBtn.addEventListener('click', resetToOfficial);
            }}
        }});
    </script>
    """


def generate_info_cards(data):
    """Генерирует HTML-код карточек с информацией об организации"""
    cards = [
        {'label': 'Полное наименование', 'value': data['full_name']},
        {'label': 'Сокращенное наименование', 'value': data['short_name']},
        {'label': 'Организационно-правовая форма', 'value': data['legal_form']},
        {'label': 'Год основания', 'value': data['founded_year']},
        {'label': 'Юридический адрес', 'value': data['legal_address']},
        {'label': 'Официальный сайт', 'value': f'<a href="{data["website_url"]}" target="_blank">{data["website"]}</a>'},
        {'label': 'Основные направления деятельности', 'value': data['activities'], 'full': True},
        {'label': 'Ключевые факты', 'value': f'• {data["students_count"]} студентов<br>• {data["faculties_count"]} факультетов<br>• {data["regions_count"]} регионов присутствия<br>• Лицензия № {data["license"]}', 'full': True}
    ]
    
    html = ''
    for card in cards:
        full_class = ' full-width' if card.get('full', False) else ''
        html += f"""
            <div class="info-card{full_class}">
                <div class="label">{card['label']}</div>
                <div class="value">{card['value']}</div>
            </div>"""
    
    return html


def generate_font_items(fonts):
    """Генерирует HTML-код для демонстрации шрифтов"""
    html = ''
    for font in fonts:
        star = '⭐ ' if font.get('is_official', False) else ''
        is_official = font.get('is_official', False)
        html += f"""
                <div class="font-item {font['css_class']}" data-font-id="{font['id']}" data-font-family="{font['family']}" data-font-type="{font['type']}">
                    <div class="label">
                        <span>{star}{font['name']}</span>
                        <span class="active-badge">✓ Активен</span>
                    </div>
                    <div class="sample">Синергия — университет будущего</div>
                </div>"""
    
    return html


def generate_html(data, fonts):
    """Генерирует полную HTML-страницу"""
    
    font_links = generate_font_links(fonts)
    css_styles = generate_css()
    info_cards = generate_info_cards(data)
    font_items = generate_font_items(fonts)
    javascript = generate_javascript(fonts)
    current_year = datetime.now().year
    
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{data['short_name']}</title>
    
    <!-- Подключение шрифтов Google Fonts -->
{font_links}
    
    <style>
{css_styles}
    </style>
</head>
<body>
    <div class="container">
        <!-- ====================================================
             ЗАГОЛОВОК
             ==================================================== -->
        <div class="header">
            <div class="organization-name">
                {data['short_name']}
            </div>
            <div class="subtitle">{data['legal_form']}</div>
        </div>

        <!-- ====================================================
             ИНДИКАТОР ТЕКУЩЕГО ШРИФТА
             ==================================================== -->
        <div class="current-font-indicator" id="currentFontIndicator">
            🔤 Текущий шрифт: <strong class="font-name">Официальный шрифт (Roboto)</strong>
            <span style="margin-left: 15px;">
                <button id="resetFontBtn" style="
                    background: #1a237e;
                    color: white;
                    border: none;
                    padding: 4px 16px;
                    border-radius: 12px;
                    cursor: pointer;
                    font-size: 12px;
                    transition: background 0.3s;
                " onmouseover="this.style.background='#e53935'" onmouseout="this.style.background='#1a237e'">
                    🔄 Сбросить
                </button>
            </span>
        </div>

        <!-- ====================================================
             ИНФОРМАЦИЯ ОБ ОРГАНИЗАЦИИ
             ==================================================== -->
        <div class="info-grid">
{info_cards}
        </div>

        <!-- ====================================================
             ДЕМОНСТРАЦИЯ ШРИФТОВ (КЛИКАБЕЛЬНЫЕ КАРТОЧКИ)
             ==================================================== -->
        <div class="fonts-section">
            <h2>
                🎨 Демонстрация шрифтов
                <span class="hint">(нажмите на любой шрифт, чтобы применить его ко всей странице)</span>
            </h2>
            <div class="font-grid">
{font_items}
            </div>
        </div>

        <!-- ====================================================
             ФУТЕР
             ==================================================== -->
        <div class="footer">
            <span class="badge">Отчет о производственной практике</span>
            <br><br>
            © {current_year} {data['short_name']} • Все права защищены
        </div>
    </div>

    <!-- ====================================================
         JAVASCRIPT ДЛЯ СМЕНЫ ШРИФТОВ
         ==================================================== -->
{javascript}
</body>
</html>"""
    
    return html


def main():
    """Основная функция программы"""
    
    print("=" * 60)
    print("ГЕНЕРАТОР ИНТЕРАКТИВНОЙ HTML-СТРАНИЦЫ ДЛЯ КЕЙСА №5")
    print("=" * 60)
    print()
    print("📌 Особенности:")
    print("   • При клике на шрифт он применяется ко всей странице")
    print("   • Текущий шрифт отображается в индикаторе")
    print("   • Активная карточка подсвечивается")
    print("   • Кнопка 'Сбросить' возвращает официальный шрифт")
    print()
    
    # Получаем данные
    print("📊 Загрузка данных об организации...")
    data = get_organization_data()
    
    print("🔤 Загрузка данных о шрифтах...")
    fonts = get_fonts_data()
    
    # Генерируем HTML
    print("🔄 Генерация HTML-кода...")
    html_content = generate_html(data, fonts)
    
    # Определяем имя файла
    output_file = 'index.html'
    
    # Сохраняем файл
    print(f"💾 Сохранение в файл: {output_file}")
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print("✅ Файл успешно сохранен!")
    except Exception as e:
        print(f"❌ Ошибка при сохранении: {e}")
        sys.exit(1)
    
    # Получаем абсолютный путь
    abs_path = os.path.abspath(output_file)
    
    print()
    print("=" * 60)
    print("✅ ГЕНЕРАЦИЯ УСПЕШНО ЗАВЕРШЕНА!")
    print("=" * 60)
    print(f"📄 Файл: {output_file}")
    print(f"📁 Путь: {abs_path}")
    print(f"📏 Размер: {len(html_content)} символов")
    print()
    print("🌐 Чтобы открыть страницу в браузере:")
    print(f"   - Дважды кликните на файл {output_file}")
    print(f"   - Или выполните: start {output_file} (Windows)")
    print()
    print("📊 Интерактивные функции:")
    print("   • Нажмите на любую карточку шрифта → шрифт меняется на всей странице")
    print("   • Активная карточка подсвечивается синим")
    print("   • Кнопка 'Сбросить' → возвращает официальный шрифт")
    print("   • Вверху отображается текущий шрифт")
    print()
    print("📊 Информация о шрифтах:")
    print(f"   • Официальный шрифт: {fonts[0]['family']}")
    print(f"   • Дополнительных шрифтов: {len(fonts) - 1}")
    for i, font in enumerate(fonts[1:], 1):
        print(f"      {i}. {font['family']}")
    print()
    print("=" * 60)


if __name__ == '__main__':
    main()
