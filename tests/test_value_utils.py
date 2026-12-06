"""Tests for the shared helpers in ``_value_utils``."""

from src.basic_data_handling._value_utils import dynamic_input_values


def test_dynamic_input_values_drops_trailing_placeholder():
    assert dynamic_input_values({"item_0": 1, "item_1": 2, "item_2": ""}) == [1, 2]


def test_dynamic_input_values_drops_extra_trailing_placeholders():
    # A copied node keeps all its slots but loses its links, so several empty
    # placeholders can be passed (issue #68). Only real items may remain.
    assert dynamic_input_values({"item_0": 1, "item_1": "", "item_2": "", "item_3": ""}) == [1]


def test_dynamic_input_values_keeps_interior_empty_strings():
    assert dynamic_input_values({"item_0": "a", "item_1": "", "item_2": "b", "item_3": ""}) == ["a", "", "b"]


def test_dynamic_input_values_without_items():
    assert dynamic_input_values({}) == []
    assert dynamic_input_values({"item_0": ""}) == []


def test_dynamic_input_values_accepts_non_string_items():
    assert dynamic_input_values({"item_0": [1, 2], "item_1": [3], "item_2": ""}) == [[1, 2], [3]]


def test_dynamic_input_values_drops_wrapped_trailing_placeholders():
    # Nodes with ``INPUT_IS_LIST`` get their widget values wrapped in a list, so
    # an empty placeholder arrives as `[""]` instead of `""`.
    assert dynamic_input_values({"item_0": [1], "item_1": [""], "item_2": [""]}) == [[1]]
    assert dynamic_input_values({"item_0": [1], "item_1": [""]}) == [[1]]
    assert dynamic_input_values({"item_0": [1], "item_1": ""}) == [[1]]
