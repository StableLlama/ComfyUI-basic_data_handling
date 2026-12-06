import pytest
from src.basic_data_handling.list_nodes import (
    ListAll,
    ListAny,
    ListAppend,
    ListContains,
    ListCount,
    ListCreate,
    ListCreateFromBoolean,
    ListCreateFromFloat,
    ListCreateFromInt,
    ListCreateFromString,
    ListCreateFromJSONString,
    ListEnumerate,
    ListExtend,
    ListFilterEmpty,
    ListFirst,
    ListGetItem,
    ListIndex,
    ListInsert,
    ListLast,
    ListLength,
    ListMax,
    ListMin,
    ListPop,
    ListPopRandom,
    ListRange,
    ListRemove,
    ListReverse,
    ListSetItem,
    ListShuffle,
    ListSlice,
    ListSort,
    ListSum,
    ListToDataList,
    ListToSet,
)


def test_list_append():
    node = ListAppend()
    assert node.append([1, 2, 3], 4) == ([1, 2, 3, 4],)
    assert node.append([], "item") == (["item"],)
    assert node.append(["a", "b"], {"key": "value"}) == (["a", "b", {"key": "value"}],)


def test_list_extend():
    node = ListExtend()
    assert node.extend([1, 2], [3, 4]) == ([1, 2, 3, 4],)
    assert node.extend([], [1, 2, 3]) == ([1, 2, 3],)
    assert node.extend([1, 2], []) == ([1, 2],)


def test_list_insert():
    node = ListInsert()
    assert node.insert([1, 3, 4], 1, 2) == ([1, 2, 3, 4],)
    assert node.insert([], 0, "first") == (["first"],)
    assert node.insert([1, 2], 10, "out_of_bounds") == ([1, 2, "out_of_bounds"],)


def test_list_remove():
    node = ListRemove()
    assert node.remove([1, 2, 3, 2], 2) == ([1, 3, 2], True)
    assert node.remove([1, 2, 3], 4) == ([1, 2, 3], False)
    assert node.remove([], "not_in_list") == ([], False)


def test_list_pop():
    node = ListPop()
    assert node.pop([1, 2, 3], 1) == ([1, 3], 2)
    assert node.pop([1, 2, 3]) == ([1, 2], 3)  # Default: last item
    assert node.pop([], 0) == ([], None)  # Empty list pop


def test_list_pop_random():
    node = ListPopRandom()
    # Test with single item - must remove that item
    result, item = node.pop_random_element([42])
    assert result == [] and item == 42

    # Test with multiple items - can't predict which one will be popped
    # but we can check the result list length and that the popped item was from the original list
    original_list = [1, 2, 3, 4]
    result, item = node.pop_random_element(original_list)
    assert len(result) == len(original_list) - 1
    assert item in original_list
    assert item not in result

    # Test with empty list
    assert node.pop_random_element([]) == ([], None)

    # Same seed should produce the same popped item
    result1, item1 = node.pop_random_element(original_list, seed=42)
    result2, item2 = node.pop_random_element(original_list, seed=42)
    assert item1 == item2
    assert result1 == result2
    assert original_list == [1, 2, 3, 4]  # Input not mutated


def test_list_first():
    node = ListFirst()
    assert node.get_first_element([1, 2, 3]) == (1,)
    assert node.get_first_element(["a", "b", "c"]) == ("a",)
    assert node.get_first_element([]) == (None,)  # Empty list


def test_list_last():
    node = ListLast()
    assert node.get_last_element([1, 2, 3]) == (3,)
    assert node.get_last_element(["a", "b", "c"]) == ("c",)
    assert node.get_last_element([]) == (None,)  # Empty list


def test_list_index():
    node = ListIndex()
    assert node.index([1, 2, 3, 2], 2) == (1,)
    assert node.index([1, 2, 3, 2], 2, 2) == (3,)
    assert node.index([1, 2, 3, 2], 4) == (-1,)


def test_list_count():
    node = ListCount()
    assert node.count([1, 2, 3, 2], 2) == (2,)
    assert node.count([], 1) == (0,)
    assert node.count(["a", "b", "a"], "a") == (2,)


def test_list_sort():
    node = ListSort()
    assert node.sort([3, 1, 2]) == ([1, 2, 3],)
    assert node.sort([3, 1, 2], "True") == ([3, 2, 1],)  # Reverse
    assert node.sort(["b", "a", "c"]) == (["a", "b", "c"],)
    assert node.sort([1, "a"]) == ([1, "a"],)  # Unsortable list


def test_list_reverse():
    node = ListReverse()
    assert node.reverse([1, 2, 3]) == ([3, 2, 1],)
    assert node.reverse([]) == ([],)
    assert node.reverse(["a", "b", "c"]) == (["c", "b", "a"],)


def test_list_length():
    node = ListLength()
    assert node.length([1, 2, 3]) == (3,)
    assert node.length([]) == (0,)
    assert node.length(["a", "b", "c", "d"]) == (4,)


def test_list_slice():
    node = ListSlice()
    assert node.slice([1, 2, 3, 4], 1, 3) == ([2, 3],)
    assert node.slice([1, 2, 3, 4], 0, -1) == ([1, 2, 3],)
    assert node.slice([1, 2, 3, 4], 0, 4, 2) == ([1, 3],)


def test_list_get_item():
    node = ListGetItem()
    assert node.get_item([1, 2, 3], 0) == (1,)
    assert node.get_item([1, 2, 3], -1) == (3,)
    assert node.get_item([], 0) == (None,)


def test_list_set_item():
    node = ListSetItem()
    assert node.set_item([1, 2, 3], 1, 42) == ([1, 42, 3],)
    with pytest.raises(IndexError):
        node.set_item([1, 2, 3], 3, 42) == ([1, 2, 3],)  # Out of range


def test_shuffle():
    node = ListShuffle()

    # Test determinism: Same seed should produce the same shuffle
    original_list = [1, 2, 3, 4, 5]
    result1 = node.shuffle_list(list=original_list, seed=42)
    result2 = node.shuffle_list(list=original_list, seed=42)
    assert result1 == result2  # Same seed, same output

    # Verify the output is a permutation of the input
    assert sorted(result1[0]) == sorted(original_list)
    assert len(result1[0]) == len(original_list)

    # Test different seeds produce different shuffles (not guaranteed, but likely for this list)
    result3 = node.shuffle_list(list=original_list, seed=123)
    assert result1 != result3  # Different seed, likely different output

    # Test empty list
    assert node.shuffle_list(list=[], seed=0) == ([],)

    # Test single-item list
    assert node.shuffle_list(list=[42], seed=99) == ([42],)

    # Test mixed data types
    mixed_list = ["apple", 3.14, True, 42]
    result4 = node.shuffle_list(list=mixed_list, seed=7)
    assert sorted(result4[0], key=str) == sorted(mixed_list, key=str)  # Sort for comparison since types may not be directly comparable
    assert len(result4[0]) == len(mixed_list)

    # Test that the original list is not modified (node should return a copy)
    original_copy = original_list.copy()
    node.shuffle_list(list=original_list, seed=1)
    assert original_list == original_copy  # Original should remain unchanged


def test_list_contains():
    node = ListContains()
    assert node.contains([1, 2, 3], 2) == (True,)
    assert node.contains([1, 2, 3], 4) == (False,)
    assert node.contains([], "value") == (False,)


def test_list_min():
    node = ListMin()
    assert node.find_min([1, 2, 3]) == (1,)
    assert node.find_min(["b", "a", "c"]) == ("a",)
    assert node.find_min([]) == (None,)


def test_list_max():
    node = ListMax()
    assert node.find_max([1, 2, 3]) == (3,)
    assert node.find_max(["b", "a", "c"]) == ("c",)
    assert node.find_max([]) == (None,)


def test_list_create():
    node = ListCreate()
    assert node.create_list(item_0=1, item_1=2, item_2=3, item_3="") == ([1, 2, 3],)
    assert node.create_list() == ([],)  # Empty list
    assert node.create_list(item_0="test", item_1="") == (["test"],)


def test_list_create_from_boolean():
    node = ListCreateFromBoolean()
    assert node.create_list(item_0=True, item_1=False, item_2=True, item_3="") == ([True, False, True],)
    assert node.create_list(item_0=True, item_1="") == ([True],)
    assert node.create_list() == ([],)


def test_list_create_from_float():
    node = ListCreateFromFloat()
    assert node.create_list(item_0=1.1, item_1=2.2, item_2=3.3, item_3="") == ([1.1, 2.2, 3.3],)
    assert node.create_list(item_0=0.0, item_1="") == ([0.0],)
    assert node.create_list() == ([],)


def test_list_create_from_int():
    node = ListCreateFromInt()
    assert node.create_list(item_0=1, item_1=2, item_2=3, item_3="") == ([1, 2, 3],)
    assert node.create_list(item_0=0, item_1="") == ([0],)
    assert node.create_list() == ([],)


def test_list_create_from_string():
    node = ListCreateFromString()
    assert node.create_list(item_0="a", item_1="b", item_2="c", item_3="") == (["a", "b", "c"],)
    assert node.create_list(item_0="test", item_1="") == (["test"],)
    assert node.create_list() == ([],)


def test_list_create_from_copied_node():
    # Issue #68: copying a node keeps all its inputs but loses the links, so the
    # extra unconnected inputs must not become empty items of the list.
    assert ListCreate().create_list(item_0=1, item_1="", item_2="", item_3="") == ([1],)
    assert ListCreateFromBoolean().create_list(item_0=True, item_1="", item_2="", item_3="") == ([True],)
    assert ListCreateFromFloat().create_list(item_0=1.5, item_1="", item_2="", item_3="") == ([1.5],)
    assert ListCreateFromInt().create_list(item_0=7, item_1="", item_2="", item_3="") == ([7],)
    assert ListCreateFromString().create_list(item_0="a", item_1="", item_2="", item_3="") == (["a"],)


def test_list_create_keeps_interior_empty_string():
    node = ListCreate()
    assert node.create_list(item_0="a", item_1="", item_2="b", item_3="") == (["a", "", "b"],)


def test_list_create_from_json_string():
    node = ListCreateFromJSONString()
    # Multiline JSON array
    assert node.create_from_json("[\n  1,\n  2,\n  3\n]") == ([1, 2, 3],)
    # Empty array
    assert node.create_from_json("[]") == ([],)
    # Mix of JSON types
    assert node.create_from_json('["a", 1, true, null]') == (["a", 1, True, None],)
    # JSON object is not a valid array -> error
    with pytest.raises(ValueError, match="JSON array"):
        node.create_from_json('{"a": 1}')
    # Malformed JSON -> error
    with pytest.raises(ValueError):
        node.create_from_json("[1, 2,")


def test_list_to_data_list():
    node = ListToDataList()
    input_list = [1, 2, 3]
    # The output should be the same list but marked as a data list by the OUTPUT_IS_LIST = (True,) flag
    assert node.convert(input_list) == (input_list,)


def test_list_to_set():
    node = ListToSet()
    assert node.convert([1, 2, 3, 2, 1]) == ({1, 2, 3},)
    assert node.convert([]) == (set(),)
    assert node.convert(["a", "b", "a", "c"]) == ({"a", "b", "c"},)


def test_list_range():
    node = ListRange()
    # Basic range with default step=1
    assert node.create_range(start=0, stop=5) == ([0, 1, 2, 3, 4],)

    # Range with custom step
    assert node.create_range(start=0, stop=10, step=2) == ([0, 2, 4, 6, 8],)

    # Negative step (counting down)
    assert node.create_range(start=5, stop=0, step=-1) == ([5, 4, 3, 2, 1],)

    # Start > stop with positive step (empty list)
    assert node.create_range(start=10, stop=5) == ([],)

    # Empty range
    assert node.create_range(start=0, stop=0) == ([],)

    # Test with negative indices
    assert node.create_range(start=-5, stop=0) == ([-5, -4, -3, -2, -1],)

    # Test error case: step=0
    with pytest.raises(ValueError, match="Step cannot be zero"):
        node.create_range(start=0, stop=5, step=0)


def test_list_all():
    node = ListAll()
    # All true values
    assert node.check_all([True, True, True]) == (True,)

    # Mixed values (all truthy)
    assert node.check_all([1, "text", [1, 2]]) == (True,)

    # Contains a false value
    assert node.check_all([True, False, True]) == (False,)

    # Contains a falsy value
    assert node.check_all([True, 0, True]) == (False,)

    # Empty list (returns True according to Python's all() behavior)
    assert node.check_all([]) == (True,)


def test_list_any():
    node = ListAny()
    # All true values
    assert node.check_any([True, True, True]) == (True,)

    # Mixed values with at least one true
    assert node.check_any([False, True, False]) == (True,)

    # Mixed values with at least one truthy
    assert node.check_any([0, "", 1]) == (True,)

    # All false values
    assert node.check_any([False, False, False]) == (False,)

    # All falsy values
    assert node.check_any([0, "", []]) == (False,)

    # Empty list (returns False according to Python's any() behavior)
    assert node.check_any([]) == (False,)


def test_list_enumerate():
    node = ListEnumerate()

    # Basic enumeration with default start=0
    result = node.enumerate_list(["a", "b", "c"])
    assert result == ([[(0, "a"), (1, "b"), (2, "c")]],)

    # Enumeration with custom start
    result = node.enumerate_list(["x", "y", "z"], start=10)
    assert result == ([[(10, "x"), (11, "y"), (12, "z")]],)

    # Enumeration of empty list
    result = node.enumerate_list([])
    assert result == ([[]],)

    # Enumeration of list with mixed types
    result = node.enumerate_list([1, "text", True])
    assert result == ([[(0, 1), (1, "text"), (2, True)]],)


def test_list_sum():
    node = ListSum()

    # Sum of integers
    int_result, float_result = node.sum_list([1, 2, 3, 4])
    assert int_result == 10
    assert float_result == 10.0

    # Sum with default start value (0)
    int_result, float_result = node.sum_list([5, 10, 15])
    assert int_result == 30
    assert float_result == 30.0

    # Sum with custom start value
    int_result, float_result = node.sum_list([1, 2, 3], start=10)
    assert int_result == 16
    assert float_result == 16.0

    # Sum of floats (should still return both int and float)
    int_result, float_result = node.sum_list([1.5, 2.5, 3.0])
    assert int_result == 7.0  # Note: This will be a float, but returned as first value
    assert float_result == 7.0

    # Sum of empty list
    int_result, float_result = node.sum_list([])
    assert int_result == 0
    assert float_result == 0.0

    # Sum of mixed numbers
    int_result, float_result = node.sum_list([1, 2.5, 3])
    assert int_result == 6.5
    assert float_result == 6.5


def test_list_filter_empty():
    node = ListFilterEmpty()
    assert node.filter_empty([1, None, 2, "", 3]) == ([1, 2, 3],)
    assert node.filter_empty([None, [], {}, set(), "a"]) == (["a"],)
    assert node.filter_empty([0, False, 0.0, [], None]) == ([0, False, 0.0],)  # 0 and False are not empty
    assert node.filter_empty(["", " ", "\t", "a"]) == ([" ", "\t", "a"],)  # whitespace is kept by default
    assert node.filter_empty(["", " ", "\t", "a"], True) == (["a"],)
    assert node.filter_empty(["  \n  "], "True") == ([],)  # tolerant with legacy combo widgets
    assert node.filter_empty([]) == ([],)
    assert node.filter_empty(None) == ([],)


def test_list_none_source():
    """Graceful behaviour when the input LIST source is None."""
    assert ListAll().check_all(None) == (True,)
    assert ListAny().check_any(None) == (False,)
    assert ListAppend().append(None, "item") == (["item"],)
    assert ListContains().contains(None, "value") == (False,)
    assert ListCount().count(None, "value") == (0,)
    assert ListEnumerate().enumerate_list(None) == ([[]],)
    assert ListExtend().extend(None, None) == ([],)
    assert ListFilterEmpty().filter_empty(None) == ([],)
    assert ListFirst().get_first_element(None) == (None,)
    assert ListGetItem().get_item(None, 0) == (None,)
    assert ListIndex().index(None, "value") == (-1,)
    assert ListInsert().insert(None, 0, "item") == (["item"],)
    assert ListLast().get_last_element(None) == (None,)
    assert ListLength().length(None) == (0,)
    assert ListMax().find_max(None) == (None,)
    assert ListMin().find_min(None) == (None,)
    assert ListPop().pop(None) == ([], None)
    assert ListPopRandom().pop_random_element(None) == ([], None)
    assert ListRemove().remove(None, "value") == ([], False)
    assert ListReverse().reverse(None) == ([],)
    assert ListShuffle().shuffle_list(None, seed=0) == ([],)
    assert ListSlice().slice(None) == ([],)
    assert ListSort().sort(None) == ([],)
    assert ListSum().sum_list(None) == (0, 0.0)
    assert ListToDataList().convert(None) == ([],)
    assert ListToSet().convert(None) == (set(),)
