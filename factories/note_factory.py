import random
import string

class NoteFactory:
    @staticmethod
    def valid_note():
        return {
            'title': ''.join(random.choice(string.ascii_letters) for _ in range(10)),
            'content': ''.join(random.choice(string.ascii_letters + ' ') for _ in range(50))
        }

    @staticmethod
    def invalid_note():
        return {
            'title': '',  # пустое поле недопустимо
            'content': ''.join(random.choice(string.digits) for _ in range(5))  # некорректный контент
        }