from server import say_hello


def test_say_hello_greets_by_name():
    assert say_hello("Ada") == "Hello, Ada!"
