#security.py
import hashlib


def hash_card_number(card_number):
    card_number = str(card_number)
    return hashlib.sha256(card_number.encode()).hexdigest()

