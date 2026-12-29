from pathlib import Path

from constants import pattern
from custom.typing import Settings


def rjust_number(number: int, length_number: int):
    return str(number).rjust(length_number, '0')


class Folder(Path):
    """Заготовка папки."""
    settings = Settings()


class Chapter(Folder):
    """Глава комикса."""
    def is_chapter(self) -> bool:
        """
        Является ли этот путь главой комикса.

        Путь является главой комикса, если это папка,
        если её имя начинается с числа
        и если её имя не входит в число технических папок.
        """
        if (
            self.name not in self.settings['technical_folder']
            and self.name[0].isdecimal()
            and self.is_dir()
        ):
            return True
        return False

    @property
    def number(self) -> int | float:
        """Номер главы комикса в виде числа."""
        if self.is_chapter():
            number = pattern.match(self.name).group()
            return float(number) if '.' in number else int(number)

    @property
    def rjust_number(self) -> str:
        """Номер главы комикса в виде строки с учетом length_number."""
        return rjust_number(self.number, self.settings['length_number'])


class Comic(Folder):
    """Комикс."""
    def is_comic(self) -> bool:
        """
        Является ли этот путь комиксом.

        Путь является комиксом, если это папка
        и если его имя не входит в число игнорируемых папок.
        """
        if (
            self.name not in self.settings['ignore_folder']
            and self.is_dir()
        ):
            return True
        return False

    def list_chapters(self) -> list[Chapter]:
        """Список глав комикса."""
        chapters = [
            Chapter(chapter)
            for chapter
            in self.iterdir()
            if Chapter(chapter).is_chapter()
        ]
        return chapters

    def number_last_chapter(self) -> int:
        """
        Номер последней главы.

        Возвращает в виде числа наибольший целый номер главы.
        Если глав нет, то возвращает 0.
        """
        list_number: list[int | float] = [
            chapter.number
            for chapter
            in self.list_chapters()
        ]
        number = max(list_number, default=0)
        return int(number)

    def create_chapters(self, quantity=1):
        """
        Создать несколько глав комикса со всем подпапками.

        Если создается только одна глава, то возвращает ее Path.
        """
        number = self.number_last_chapter() + 1
        for number in range(number, number + quantity):
            new_chapter = rjust_number(number, self.settings['length_number'])
            for folder in self.settings['technical_folder']:
                Path(self, new_chapter, folder).mkdir(
                    exist_ok=True, parents=True
                )
        if quantity == 1:
            return Path(self, new_chapter)
