from os import getcwd

def hello():
    with open("hello.txt", "w") as f:
        f.write("Hello World!\n")

# 1. Write a test without fixtures that validates that hello() writes the correct
# content to hello.txt.
def test_hello_1():
    hello()
    file = open('hello.txt')
    assert file.read() == "Hello World!\n"


# 2. Write a second test using fixtures that utilizes a temporary directory and
# monkeypatch.chdir().
# 3. Add a print statement to see where the temporary directory is located.
def test_hello_2(tmp_path, monkeypatch, capsys):
    file = tmp_path / "hello.txt"
    monkeypatch.chdir(tmp_path)
    with capsys.disabled():
        print(f"\ndir: {getcwd()}")
    hello()
    assert file.read_text() == "Hello World!\n"


# Manually check the hello.txt file after a test run. pytest leaves the temporary
# directories around for a while after test runs to help with debugging.
