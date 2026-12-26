import json
from pathlib import Path

from constants import default_settings
from custom.klass import Folder
from custom.typing import Settings


def custom_object_hook(dct: dict):
    """
    Замена содержимого 'base_dir' на Path-объект.

    Если указанный адрес существует, то он будет использоваться,
    иначе будет использоваться текущий адрес.
    Остальной словарь обрабатывается как обычно.
    """
    # Проверка существования 'base_dir'
    if dct.get('base_dir'):
        if Path(dct['base_dir']).exists():
            dct['base_dir'] = Path(dct['base_dir'])
        else:
            dct['base_dir'] = Path().cwd()
    return dct


def load_settings(path: Path) -> Settings:
    """
    Загрузить настройки из json-файла.

    Поле 'base_dir' обрабатывается отдельно, см. object_hook.
    """
    try:
        with open(path, 'r', encoding='utf-8') as fl:
            settings: Settings = json.load(fl, object_hook=custom_object_hook)
    except FileNotFoundError:
        # FileNotFoundError - если файл с настройками не существует
        settings = default_settings

    settings['technical_folder'] = (
        settings['other_folder'] + [settings['original']]
    )

    for key in default_settings:
        if key not in settings:
            settings[key] = default_settings[key]
    Folder.settings = settings

    return settings
