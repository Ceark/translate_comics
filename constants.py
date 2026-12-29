from pathlib import Path
from re import compile

from custom.typing import Settings

path_settings = Path('settings.json')
path_site_and_selectors = Path('site_and_selectors')

default_settings: Settings = {
    'base_dir': Path().cwd(),
    'original': 'Original',
    'other_folder': ['Редактор', 'Перевод', 'Текст'],
    'technical_folder': ['Original', 'Редактор', 'Перевод', 'Текст'],
    'delete': False,
    'length_number': 2,
    'ignore_folder': ['.git'],
    'move_images': {
        'where': 'Original',
        'to': 'Редактор',
        'suffix': '*.png',
    }
}

strings: list[str] = [
    'Комиксы',
    'Оригинал',
    'Доп. папки',
    'Игнорировать',
    'Удалить файлы',
    'Длина числа',
    'Откуда',
    'Куда',
    'Суффикс'
]

pattern = compile(r'^\d+(?:\.\d+)?')

text = {
    'copy': 'Копировать',
    'union': 'Объединить',
    'extract': 'Извлечь',
    'add_chapter': 'Добавить часть',
    'move': 'Переместить',
    'create': 'Создать ярлыки',
    'settings': 'Настройки'
}
