from pathlib import Path

from constants import pattern
from custom.typing import Settings


def update_union(old_list: list[str], new_list: list[str]):
    """Заменить содежимое списка содержимым другого списка."""
    old_list.clear()
    old_list.extend(new_list)


class IsNotChapterError(Exception):
    pass


class Folder(Path):
    """Заготовка папки."""
    technical_folders: list[str] = []
    ignored_folders: list[str] = []
    settings = Settings()

    @property
    def union_folders(self):
        """Список технических и игнорируемых папок."""
        return self.technical_folders + self.ignored_folders


class Chapter(Folder):
    """Глава комикса."""
    def is_chapter(self) -> bool:
        """Является ли этот путь главой комикса."""
        if (
            self.name not in self.union_folders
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
        raise IsNotChapterError

    @property
    def rjust_number(self) -> str:
        """Номер главы комикса в виде строки с учетом length_number."""
        return str(self.number).rjust(self.settings['length_number'], '0')


class Comic(Folder):
    """Комикс."""
    def is_comic(self) -> bool:
        """Является ли этот путь комиксом."""
        if (
            self.name not in self.union_folders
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
        """Номер последней главы.

        Возвращает в виде числа наибольший целый номер главы.
        Если глав нет, то возвращает 0."""
        list_number: list[int | float] = [
            chapter.number
            for chapter
            in self.list_chapters
        ]
        number = max(list_number, default=0)
        return int(number)

    def create_chapters(self, quantity=1):
        """Создать несколько глав комикса со всем подпапками.

        Если создается только одна глава, то возвращает ее Path."""
        number = self.number_last_chapter() + 1
        for number in range(number, number + quantity):
            new_chapter = str(number).rjust(
                self.settings['length_number'], '0'
            )
            for folder in self.technical_folders:
                Path(self, new_chapter, folder).mkdir(
                    exist_ok=True, parents=True
                )
        if quantity == 1:
            return Path(self, new_chapter)
