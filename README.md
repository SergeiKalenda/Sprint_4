# BooksCollector — тестовое покрытие

Проект содержит класс `BooksCollector` (файл `main.py`), реализующий логику учёта книг по жанрам и избранному, и набор автоматических тестов для него (файл `tests.py`).

## Список реализованных тестов

| Метод | Тест | Что проверяет |
| :--- | :--- | :--- |
| `add_new_book` | `test_add_new_book_add_two_books` | Добавление двух книг и корректное увеличение длины словаря `books_genre` |
| `add_new_book` | `test_add_new_book_name_length_boundaries` *(параметризован)* | Граничные значения длины названия: пустая строка (не добавляется), 1 символ (добавляется), 40 символов (добавляется), 41 символ (не добавляется) |
| `add_new_book` | `test_add_new_book_duplicate_not_added` | Повторное добавление книги с тем же именем не изменяет словарь |
| `set_book_genre` | `test_set_book_genre_valid` | Успешная установка жанра для существующей книги, когда жанр есть в списке допустимых |
| `set_book_genre` / `get_book_genre` | `test_set_book_genre_invalid` *(параметризован)* | Попытка установить жанр книге, которой нет в словаре, и попытка установить жанр, отсутствующий в списке `genre` |
| `get_book_genre` | `test_get_book_genre_returns_genre` | Возвращает установленный жанр по имени книги |
| `get_books_with_specific_genre` | `test_get_books_with_specific_genre` | Формирование списка книг с заданным жанром (проверяется на примере «Фантастика») |
| `get_books_genre` | `test_get_books_genre` | Возврат актуального словаря `books_genre` после добавления книги |
| `get_books_for_children` | `test_get_books_for_children_excludes_age_rating` | Книги с возрастным рейтингом («Ужасы», «Детективы») отсутствуют в списке для детей, а книги допустимых жанров («Фантастика», «Мультфильмы») — присутствуют |
| `add_book_in_favorites` | `test_add_book_in_favorites_and_no_duplicate` | Добавление книги в избранное и проверка, что повторное добавление не создаёт дубликатов |
| `delete_book_from_favorites` | `test_delete_book_from_favorites` | Удаление книги из избранного |
| `get_list_of_favorites_books` | `test_get_list_of_favorites_books` | Возврат списка избранных книг после добавления |

## Запуск тестов

Из корня репозитория:

```bash
pytest -v tests.py

