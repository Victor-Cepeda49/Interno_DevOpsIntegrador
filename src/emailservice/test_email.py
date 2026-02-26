import os
import pytest
import re

def test_template_exists():
    template_path = os.path.join(os.path.dirname(__file__), 'templates/confirmation.html')
    assert os.path.exists(template_path), "La plantilla confirmation.html no se encuentra."

def is_valid_email(email):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None

def test_valid_email_format():
    assert is_valid_email("cliente@onlineboutique.com") == True
    assert is_valid_email("correo-invalido.com") == False