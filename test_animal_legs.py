import pytest
from animal_legs import count_four_legged

# --------------------
# Normal test cases
# --------------------

def test_example_1():
    animals = ["lion", "monkey", "deer", "snake", "elephant"]
    assert count_four_legged(animals) == 3

def test_example_2():
    animals = ["frog", "horse", "spider", "ant"]
    assert count_four_legged(animals) == 1

def test_all_four_legged():
    animals = ["dog", "cat", "horse", "lion"]
    assert count_four_legged(animals) == 4

# --------------------
# Edge test cases
# --------------------

def test_empty_list():
    assert count_four_legged([]) == 0

def test_case_and_whitespace():
    animals = [" Lion ", "DEER", " elephant", "Monkey"]
    assert count_four_legged(animals) == 3

def test_invalid_values_ignored():
    animals = ["lion", None, 123, "cat"]
    assert count_four_legged(animals) == 2

def test_none_input_raises_error():
    with pytest.raises(TypeError):
        count_four_legged(None)
