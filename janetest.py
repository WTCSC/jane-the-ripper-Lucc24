import jane
import pytest
def test_hashthing():
    assert jane.crack_passwords('./hashes.txt', './wordlist.txt') == {'e99a18c428cb38d5f260853678922e03': 'abc123',
        'eb0a191797624dd3a48fa681d3061212': 'master',
        'c33367701511b4f6020ec61ded352059': '654321',
        '40be4e59b9a2a2b5dffb918c0e86b3d7': 'welcome',
        '21b72c0b7adc5c7b4a50ffcb90d92dd6': 'matrix',
        'bf779e0933a882808585d19455cd7937': 'charlie',
        'a53f3929621dba1306f8a61588f52f55': 'edward',
        'f4f068e71e0d87bf0ad51e6214ab84e9': 'angel',
        'aa47f8215c6f30a0dcdb2a36a9f4168e': 'daniel',
        'fe546279a62683de8ca334b673420696': 'samsung'}