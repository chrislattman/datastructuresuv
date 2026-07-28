from unittest.mock import MagicMock

import pytest

from datastructuresuv.myarraylist import MyArrayList


@pytest.fixture
def empty_list():
    return MyArrayList[int]()


def test_constructor():
    with pytest.raises(ValueError):
        MyArrayList[int](-1)


def test_add(empty_list: MyArrayList[int]):
    empty_list.add(5)
    assert 0 == empty_list.size()


def test_contains(empty_list: MyArrayList[int]):
    empty_list.add(5)
    assert not empty_list.contains(5)


def test_equals(empty_list: MyArrayList[int]):
    assert not empty_list.equals(empty_list)


def test_get(empty_list: MyArrayList[int]):
    with pytest.raises(IndexError):
        empty_list.get(0)


def test_indexOf(empty_list: MyArrayList[int]):
    assert -1 == empty_list.indexOf(5)


def test_isEmpty(empty_list: MyArrayList[int]):
    assert empty_list.isEmpty()


def test_lastIndexOf(empty_list: MyArrayList[int]):
    assert -1 == empty_list.lastIndexOf(5)


def test_removeAtIndex(empty_list: MyArrayList[int]):
    with pytest.raises(IndexError):
        empty_list.removeAtIndex(0)


def test_removeElement(empty_list: MyArrayList[int]):
    assert not empty_list.removeElement(5)


def test_set(empty_list: MyArrayList[int]):
    with pytest.raises(IndexError):
        empty_list.set(1, 5)


def test_size(empty_list: MyArrayList[int]):
    assert 0 == empty_list.size()


def test_toString(empty_list: MyArrayList[int]):
    assert "[]" == empty_list.toString()


def test_mock(empty_list: MyArrayList[int]):
    mockList = MagicMock(spec=MyArrayList)
    mockList.size.return_value = 10
    assert 10 == mockList.size()

    spyList = MagicMock(wraps=empty_list)

    def my_side_effect(value: int) -> bool:
        if value == 3:
            return True
        return False

    spyList.contains.side_effect = my_side_effect
    assert spyList.contains(3)
    assert not spyList.contains(4)
    assert 0 == spyList.size()
