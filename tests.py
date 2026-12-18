import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('name, expected_added', [
        ('', False),
        ('А', True),
        ('Я' * 40, True),
        ('Я' * 41, False)
    ])
    def test_add_new_book_name_length_boundaries(self, name, expected_added):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert (name in collector.get_books_genre()) == expected_added

    def test_add_new_book_duplicate_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_new_book('Война и мир')
        assert len(collector.get_books_genre()) == 1

    def test_set_book_genre_valid(self):
        collector = BooksCollector()
        collector.add_new_book('Мастер и Маргарита')
        collector.set_book_genre('Мастер и Маргарита', 'Фантастика')
        assert collector.get_book_genre('Мастер и Маргарита') == 'Фантастика'

    @pytest.mark.parametrize('name, genre, expected_genre', [
        ('Несуществующая', 'Фантастика', None),
        ('Три товарища', 'Роман', '')
    ])
    def test_set_book_genre_invalid(self, name, genre, expected_genre):
        collector = BooksCollector()
        collector.add_new_book('Три товарища')
        collector.set_book_genre(name, genre)
        assert collector.get_book_genre(name) == expected_genre

    def test_get_book_genre_returns_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        collector.add_new_book('Алиса в Стране чудес')
        collector.set_book_genre('Алиса в Стране чудес', 'Фантастика')
        fantasy_books = collector.get_books_with_specific_genre('Фантастика')
        assert fantasy_books == ['Алиса в Стране чудес']

    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('1984')
        assert collector.get_books_genre() == {'1984': ''}

    def test_get_books_for_children_excludes_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.add_new_book('Звонок')
        collector.set_book_genre('Звонок', 'Ужасы')
        collector.add_new_book('Элементарно')
        collector.set_book_genre('Элементарно', 'Детективы')
        collector.add_new_book('Король Лев')
        collector.set_book_genre('Король Лев', 'Мультфильмы')
        children_books = collector.get_books_for_children()
        assert 'Гарри Поттер' in children_books
        assert 'Король Лев' in children_books
        assert 'Звонок' not in children_books
        assert 'Элементарно' not in children_books

    def test_add_book_in_favorites_and_no_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Маленький принц')
        collector.add_book_in_favorites('Маленький принц')
        collector.add_book_in_favorites('Маленький принц')
        assert collector.get_list_of_favorites_books() == ['Маленький принц']

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Три мушкетера')
        collector.add_book_in_favorites('Три мушкетера')
        collector.delete_book_from_favorites('Три мушкетера')
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Пикник на обочине')
        collector.add_book_in_favorites('Пикник на обочине')
        assert collector.get_list_of_favorites_books() == ['Пикник на обочине']