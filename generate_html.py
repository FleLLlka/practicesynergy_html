#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Программа для генерации HTML-страницы с информацией об Университете «Синергия»
Кейс-задача № 5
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
        # Для каждого шрифта добавляем link
        links.append(
            f'    <link href="https://fonts.googleapis.com/css2?family={family}:wght@300;400;500;600;700;900&display=swap" rel="stylesheet">'
        )
    # Удаляем дубликаты (если одинаковые шрифты)
    return '\n'.join(sorted(set(links)))


def generate_css(fonts):
    """Генерирует CSS-стили для страницы"""
    
    # Базовые стили
    css = """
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
        }

        .container {
            max-width: 1100px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
            padding: 50px 60px;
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
            font-family: 'Roboto', sans-serif;
            font-weight: 900;
            font-size: 36px;
            color: #1a237e;
            letter-spacing: 1px;
        }

        .header .organization-name span {
            color: #e53935;
        }

        .header .subtitle {
            font-family: 'Roboto', sans-serif;
            font-weight: 300;
            font-size: 16px;
            color: #666;
            margin-top: 8px;
            letter-spacing: 2px;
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
            transition: transform 0.2s, box-shadow 0.2s;
        }

        .info-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(26, 35, 126, 0.15);
        }

        .info-card .label {
            font-family: 'Roboto', sans-serif;
            font-weight: 600;
            font-size: 12px;
            color: #1a237e;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            margin-bottom: 5px;
        }

        .info-card .value {
            font-family: 'Roboto', sans-serif;
            font-weight: 400;
            font-size: 15px;
            color: #333;
            line-height: 1.6;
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
            font-family: 'Roboto', sans-serif;
            font-weight: 500;
            font-size: 20px;
            color: #333;
            margin-bottom: 20px;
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
            border: 1px solid #e8e8e8;
            transition: border-color 0.2s, box-shadow 0.2s;
        }

        .font-item:hover {
            border-color: #1a237e;
            box-shadow: 0 2px 10px rgba(26, 35, 126, 0.1);
        }

        .font-item .label {
            font-size: 11px;
            font-weight: 600;
            color: #999;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 6px;
        }

        .font-item .sample {
            font-size: 20px;
            color: #222;
        }
"""
    
    # Добавляем CSS-классы для каждого шрифта
    for font in fonts:
        css += f"""
        .{font['css_class']} .sample {{
            font-family: '{font['family']}', {font['type']};
        }}
"""
    
    # Добавляем адаптивные стили
    css += """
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

        .footer {
            margin-top: 40px;
            padding-top: 25px;
            border-top: 2px solid #e8eaf6;
            text-align: center;
            font-family: 'Roboto', sans-serif;
            font-size: 13px;
            color: #999;
            letter-spacing: 0.5px;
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
    """
    
    return css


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
        html += f"""
                <div class="font-item {font['css_class']}">
                    <div class="label">{star}{font['name']}</div>
                    <div class="sample">Синергия — университет будущего</div>
                </div>"""
    
    return html


def generate_html(data, fonts):
    """Генерирует полную HTML-страницу"""
    
    font_links = generate_font_links(fonts)
    css_styles = generate_css(fonts)
    info_cards = generate_info_cards(data)
    font_items = generate_font_items(fonts)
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
             ИНФОРМАЦИЯ ОБ ОРГАНИЗАЦИИ
             ==================================================== -->
        <div class="info-grid">
{info_cards}
        </div>

        <!-- ====================================================
             ДЕМОНСТРАЦИЯ ШРИФТОВ
             ==================================================== -->
        <div class="fonts-section">
            <h2>🎨 Демонстрация шрифтов</h2>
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
</body>
</html>"""
    
    return html


def main():
    """Основная функция программы"""
    
    print("=" * 60)
    print("ГЕНЕРАТОР HTML-СТРАНИЦЫ ДЛЯ КЕЙСА №5")
    print("=" * 60)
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
    print(f"   - Или выполните: open {output_file} (macOS)")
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