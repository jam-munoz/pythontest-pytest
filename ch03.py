import pytest

@pytest.fixture(scope='module')
def lst() -> list:
    print("\nbefore test")
    yield []
    print("\nafter test")


@pytest.fixture
def dic() -> dict:
    """Fixture for empty dict"""
    return {}


@pytest.fixture
def tpl() -> tuple:
    return ()


def test_list(lst):
    assert type(lst) is list
    assert lst == []
    assert not lst


def test_dict(dic):
    assert type(dic) is dict
    assert dic == {}
    assert not dic


def test_tuple(tpl):
    assert type(tpl) is tuple
    assert tpl == ()
    assert not tpl
