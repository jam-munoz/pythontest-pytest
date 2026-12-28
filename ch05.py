import pytest
from cards import Card

# 1. Write out three test functions that make sure any start state results in “in prog” when start() is called:
def test_start_from_in_prog(cards_db):
    index = cards_db.add_card(Card("test in prog", state="in prog"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"


def test_start_from_done(cards_db):
    index = cards_db.add_card(Card("test done", state="done"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"


def test_start_from_todo(cards_db):
    index = cards_db.add_card(Card("test todo", state="todo"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"


# # 2. Write a test_start() function that uses function parametrization to test the three test cases.
@pytest.mark.parametrize("start_state", ["in prog", "done", "todo"])
def test_start_func_param(cards_db, start_state):
    index = cards_db.add_card(Card("test", state=start_state))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"

# 3. Rewrite test_start() using fixture parametrization.
@pytest.fixture(params=["in prog", "done", "todo"])
def start_state(request):
    return request.param


def test_start_fixture_param(cards_db, start_state):
    index = cards_db.add_card(Card("test", state=start_state))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"


# 4. Rewrite test_start() using pytest_generate_tests .
def pytest_generate_tests(metafunc):
    if "start_state_g" in metafunc.fixturenames:
        metafunc.parametrize("start_state_g", ["in prog", "done", "todo"])

def test_start_generate(cards_db, start_state_g):
    index = cards_db.add_card(Card("test", state=start_state_g))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"
