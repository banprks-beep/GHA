from app import add_numbers


def test_app_numbers():
    assert add_numbers(2, 3) == 5
    assert add_numbers(0,7) == 7
    assert add_numbers(1, -1) == 0
    assert add_numbers(1, -1) == 1