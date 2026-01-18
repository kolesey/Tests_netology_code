import unittest

from phonebook import PhoneBook


class TestPhonebook(unittest.TestCase):
    def setUp(self):
        self.phonebook = PhoneBook()
        self.phonebook.add_contact('Мама', 124124124)
        self.phonebook.add_contact('папа', 999999999)
        self.phonebook.add_contact('братан', 345345623)
        self.phonebook.add_contact('Васек', 457373434)
        self.phonebook.add_contact('ПАПА', 888888888)

    def tearDown(self):
        del self.phonebook

    def test_create_empty_phonebook(self):
        phonebook = PhoneBook()
        self.assertEqual(len(phonebook.get_all_contacts()), 0)

    def test_add_contact(self):
        self.assertEqual(len(self.phonebook.get_all_contacts()), 4)

    def test_find_contact_success(self):
        self.assertEqual(self.phonebook.find_contact('Папа'), 888888888)

    def test_find_contact_failed(self):
        self.assertIs(self.phonebook.find_contact('Жора'), None)
