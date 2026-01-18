# pip install pytest
# python3 -m pytest
# pip install pytest-cov
# python3 -m pytest --cov --cov-report=html


import pytest

from main import summarize, factorial
from phonebook import PhoneBook


def test_summarize_1():
    assert summarize(5, 7) == 12


@pytest.mark.xfail
def test_summarize_2():
    assert summarize(0, 7) == 7


@pytest.mark.skipif(True, reason='Боевой сервер')
def test_summarize_3():
    assert summarize(1, 7) == 8


params = (
    (5, 7, 12),
    (-5, 7, 2),
    (5, -7, -2),
)

@pytest.mark.parametrize(
    'x,y,expected',
    params
)
def test_with_params(x, y, expected):
    assert summarize(x, y) == expected


@pytest.fixture
def create_non_empty_phonebook():
    phonebook = PhoneBook()
    phonebook.add_contact('Мама', 124124124)
    phonebook.add_contact('папа', 999999999)
    phonebook.add_contact('братан', 345345623)
    phonebook.add_contact('Васек', 457373434)
    phonebook.add_contact('ПАПА', 888888888)
    yield phonebook
    del phonebook

@pytest.fixture
def create_empty_phonebook():
    phonebook = PhoneBook()
    yield phonebook
    del phonebook



def test_create_empty_phonebook(create_empty_phonebook):
    assert len(create_empty_phonebook.get_all_contacts()) == 0

def test_add_contact(create_non_empty_phonebook):
    assert len(create_non_empty_phonebook.get_all_contacts()) == 4

def test_find_contact_success(create_non_empty_phonebook):
    assert create_non_empty_phonebook.find_contact('Папа') == 888888888

def test_find_contact_failed(create_non_empty_phonebook):
    assert create_non_empty_phonebook.find_contact('Жора') is None



def test_factorial_negative_number():
    with pytest.raises(ValueError):
        factorial(-6)

def test_factorial_non_integer_number():
    with pytest.raises(ValueError):
        factorial(5.8)

def test_factorial_zero():
    assert factorial(0) == 1

def test_factorial_positive():
    assert factorial(8) == 40320