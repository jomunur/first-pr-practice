from greet import greet


def test_greet_returns_hello_message():
    assert greet("World") == "Hello, World!"
