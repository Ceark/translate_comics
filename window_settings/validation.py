import re


def check_suffix(newval):
    """Валидация введенного в поле суффикса."""
    return re.match(r'^\*\..*$', newval) is not None
