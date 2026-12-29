import tkinter as tk
from functools import partial

from constants import strings
from custom.typing import Settings, SettingsVar

from .functions import button_choose, update_settings
from .widgets import (tk_button, tk_checkbutton, tk_combobox, tk_entry,
                      tk_entry_suffix, tk_frame, tk_labels, tk_spinbox,
                      window_settings)


def open_settings(root: tk.Tk, settings: Settings):
    variable: SettingsVar = {
        'base_dir': tk.StringVar(value=str(settings['base_dir'])),
        'original': tk.StringVar(value=settings['original']),
        'other_folder': tk.StringVar(
            value=', '.join(settings['other_folder'])
        ),
        'ignore_folder': tk.StringVar(
            value=', '.join(settings['ignore_folder'])
        ),
        'delete': tk.BooleanVar(value=settings['delete']),
        'length_number': tk.IntVar(value=settings['length_number']),
        'move_images': {
            'where': tk.StringVar(value=settings['move_images']['where']),
            'to': tk.StringVar(value=settings['move_images']['to']),
            'suffix': tk.StringVar(value=settings['move_images']['suffix'])
        }
    }
    window = window_settings(root, 'Настройки', '300x300')
    quantity_row = len(strings) + 1
    mainframe = tk_frame(window, column=2, row=quantity_row)
    iterator = (i for i in range(quantity_row))
    # Строки сбоку
    tk_labels(
        mainframe, strings,
        **{'column': 0, 'padx': '5', 'sticky': 'w'}
    )
    # Поле адреса главной папки; двойное нажатие - выбор адреса папки
    tk_entry(
        mainframe, variable['base_dir'],
        **{'column': 1, 'row': next(iterator)}
    ).bind('<Double-1>', lambda x: button_choose(variable['base_dir']))
    # Поле папки оригинала
    tk_entry(
        mainframe, variable['original'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Поле для других папок
    tk_entry(
        mainframe, variable['other_folder'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Поле игнорируемых папок
    tk_entry(
        mainframe, variable['ignore_folder'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Флажок удаления
    tk_checkbutton(
        mainframe, variable['delete'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Спин-бокс длины числа
    tk_spinbox(
        mainframe, variable['length_number'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Перемещение файлов
    folders_settings = settings['technical_folder']
    # Откуда перемещать файлы
    tk_combobox(
        mainframe, variable['move_images']['where'], folders_settings,
        **{'column': 1, 'row': next(iterator)}
    )
    # Куда перемещать файлы
    tk_combobox(
        mainframe, variable['move_images']['to'], folders_settings,
        **{'column': 1, 'row': next(iterator)}
    )
    # Суффикс
    tk_entry_suffix(
        mainframe, variable['move_images']['suffix'],
        **{'column': 1, 'row': next(iterator)}
    )
    # Кнопка сохранения
    command_save = partial(update_settings, settings, variable)
    tk_button(
        mainframe, 'Сохранить',
        **{'column': 1, 'row': next(iterator)}
    )['command'] = command_save
    # Запуск
    window.mainloop()
