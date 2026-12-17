"""Strong password generator.

Usage: python password_generator.py [length]
Example: python password_generator.py 16
"""
import random
import string
import sys


def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(characters) for _ in range(length))


if __name__ == "__main__":
    length = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print("Your password:", generate_password(length))
