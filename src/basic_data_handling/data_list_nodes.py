from typing import Any
from inspect import cleandoc

try:
    from comfy.comfy_types.node_typing import IO, ComfyNodeABC
except:

    class IO:
        BOOLEAN = "BOOLEAN"
        INT = "INT"
        FLOAT = "FLOAT"
        STRING = "STRING"
        NUMBER = "FLOAT,INT"
        ANY = "*"

    ComfyNodeABC = object

from ._dynamic_input import ContainsDynamicDict
from ._value_utils import as_bool, dynamic_input_values, is_empty_entry

INT_MAX = 2**15 - 1  # the computer can do more but be nice to the eyes


class DataListCreate(ComfyNodeABC):
    """
    Creates a new Data List from items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.ANY,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the items of the Data List. Connect more values to add more items.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The items as a ComfyUI data list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)

    def create_list(self, **kwargs: list[Any]) -> tuple[list]:
        values = dynamic_input_values(kwargs)
        return (values,)


class DataListListCreate(ComfyNodeABC):
    """
    Creates a new Data List from items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.

    Each input can be a list, so you'll get a list of lists.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.ANY,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the items of the Data List; each may itself be a list, producing a list of lists.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The items as a ComfyUI data list of lists.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)
    INPUT_IS_LIST = True

    def create_list(self, **kwargs: list[Any]) -> tuple[list]:
        values = dynamic_input_values(kwargs)
        return (values,)


class DataListCreateFromBoolean(ComfyNodeABC):
    """
    Creates a new Data List from BOOLEAN items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.BOOLEAN,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the boolean items of the Data List. Connect more values to add more items.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.BOOLEAN,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The boolean items as a ComfyUI data list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)

    def create_list(self, **kwargs: list[Any]) -> tuple[list]:
        values = [bool(value) for value in dynamic_input_values(kwargs)]
        return (values,)


class DataListCreateFromFloat(ComfyNodeABC):
    """
    Creates a new Data List from FLOAT items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.FLOAT,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the float items of the Data List. Connect more values to add more items.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.FLOAT,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The float items as a ComfyUI data list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)

    def create_list(self, **kwargs: list[Any]) -> tuple[list]:
        values = [float(value) for value in dynamic_input_values(kwargs)]
        return (values,)


class DataListCreateFromInt(ComfyNodeABC):
    """
    Creates a new Data List from INT items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.INT,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the integer items of the Data List. Connect more values to add more items.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.INT,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The integer items as a ComfyUI data list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)

    def create_list(self, **kwargs: list[Any]) -> tuple[list]:
        values = [int(value) for value in dynamic_input_values(kwargs)]
        return (values,)


class DataListCreateFromString(ComfyNodeABC):
    """
    Creates a new Data List from STRING items.

    This node creates and returns a Data List. The list of items is dynamically
    extended based on the number of inputs provided.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": ContainsDynamicDict(
                {
                    "item_0": (
                        IO.STRING,
                        {
                            "_dynamic": "number",
                            "widgetType": "STRING",
                            "tooltip": "One of the string items of the Data List. Connect more values to add more items.",
                        },
                    ),
                }
            )
        }

    RETURN_TYPES = (IO.STRING,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The string items as a ComfyUI data list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "create_list"
    OUTPUT_IS_LIST = (True,)

    def create_list(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        values = [str(value) for value in dynamic_input_values(kwargs)]
        return (values,)


class DataListAll(ComfyNodeABC):
    """
    Check if all elements in the data list are true.
    Returns true if all elements are true (or if the list is empty).
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to evaluate."}),
            }
        }

    RETURN_TYPES = (IO.BOOLEAN,)
    RETURN_NAMES = ("result",)
    OUTPUT_TOOLTIPS = ("True when every element is truthy (or the list is empty).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "check_all"
    INPUT_IS_LIST = True

    def check_all(self, **kwargs: list[Any]) -> tuple[bool]:
        return (all(kwargs.get("list") or []),)


class DataListAny(ComfyNodeABC):
    """
    Check if any element in the data list is true.
    Returns true if at least one element is true. Returns false if the list is empty.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to evaluate."}),
            }
        }

    RETURN_TYPES = (IO.BOOLEAN,)
    RETURN_NAMES = ("result",)
    OUTPUT_TOOLTIPS = ("True when at least one element is truthy (False for an empty list).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "check_any"
    INPUT_IS_LIST = True

    def check_any(self, **kwargs: list[Any]) -> tuple[bool]:
        return (any(kwargs.get("list") or []),)


class DataListAppend(ComfyNodeABC):
    """
    Adds an item to the end of a list.

    This node takes a list and any item as inputs, then returns the modified
    list with the new item appended.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": {
                "list": (IO.ANY, {"tooltip": "The Data List to append to."}),
                "item": (IO.ANY, {"tooltip": "The item to append at the end."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with the item appended.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "append"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def append(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        result = (kwargs.get("list") or []).copy()
        item = kwargs.get("item") or []
        if len(item) > 0:
            result.append(item[0])
        return (result,)


class DataListContains(ComfyNodeABC):
    """
    Checks if a list contains a specified value.

    This node takes a list and a value as inputs, then returns True if the value
    is present in the list, and False otherwise.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to search."}),
                "value": (IO.ANY, {"tooltip": "The value to look for."}),
            }
        }

    RETURN_TYPES = (IO.BOOLEAN,)
    RETURN_NAMES = ("contains",)
    OUTPUT_TOOLTIPS = ("True when the value is present in the list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "contains"
    INPUT_IS_LIST = True

    def contains(self, **kwargs: list[Any]) -> tuple[bool]:
        value = kwargs.get("value") or []
        if len(value) == 0:
            return (False,)
        return (value[0] in (kwargs.get("list") or []),)


class DataListCount(ComfyNodeABC):
    """
    Counts the number of occurrences of a value in a list.

    This node takes a list and a value as inputs, then returns the number of times
    the value appears in the list.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to count in."}),
                "value": (IO.ANY, {"tooltip": "The value whose occurrences are counted."}),
            }
        }

    RETURN_TYPES = (IO.INT,)
    RETURN_NAMES = ("count",)
    OUTPUT_TOOLTIPS = ("The number of times the value occurs in the list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "count"
    INPUT_IS_LIST = True

    def count(self, **kwargs: list[Any]) -> tuple[int]:
        value = (kwargs.get("value") or [None])[0]
        return ((kwargs.get("list") or []).count(value),)


class DataListEnumerate(ComfyNodeABC):
    """
    Enumerate a data list, returning a list of [index, value] pairs.
    Optionally, specify a starting value for the index.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to enumerate."}),
            },
            "optional": {
                "start": (IO.INT, {"default": 0, "tooltip": "Index assigned to the first element."}),
            },
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A Data List of [index, value] pairs.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "enumerate_list"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def enumerate_list(self, **kwargs: list[Any]) -> tuple[list]:
        input_list = kwargs.get("list") or []
        start = (kwargs.get("start") or [0])[0]
        return ([list(item) for item in enumerate(input_list, start=start)],)


class DataListExtend(ComfyNodeABC):
    """
    Extends a list by appending elements from another list.

    This node takes two lists as input and returns a new list that contains
    all elements from both lists.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": {
                "list_a": (IO.ANY, {"tooltip": "First Data List (kept as-is)."}),
                "list_b": (IO.ANY, {"tooltip": "Second Data List whose elements are appended."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with all elements of both inputs.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "extend"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def extend(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        return ((kwargs.get("list_a") or []) + (kwargs.get("list_b") or []),)


class DataListFilter(ComfyNodeABC):
    """
    Filters a Data List using boolean values.

    This node takes a value Data List and a filter Data List (containing only boolean values).
    It returns a new Data List containing only the elements from the value list where the
    corresponding element in the filter list is False.

    If the lists have different lengths, the last element of the shorter list is repeated
    till the lengths are matching.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "value": (IO.ANY, {"tooltip": "The Data List of values to filter."}),
                "filter": (IO.BOOLEAN, {"forceInput": True, "tooltip": "Data List of booleans; items whose filter is False are kept."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("filtered_list",)
    OUTPUT_TOOLTIPS = ("The values kept where the filter was False.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "filter_data"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def filter_data(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        values = kwargs.get("value") or []
        filters = kwargs.get("filter") or []

        # Create a new list with only items where the filter is False
        result = [_val for _val, _filter in zip(values, filters) if not _filter]

        return (result,)


class DataListFilterEmpty(ComfyNodeABC):
    """
    Removes every empty entry of a Data List.

    This node takes a Data List and returns a new Data List without the entries
    that are empty, i.e. ``None``, an empty STRING and an empty collection
    (empty LIST, DICT, SET, ...). Numbers and booleans are never empty, so ``0``
    and ``False`` are kept.

    When ``treat_whitespace_as_empty`` is enabled, a STRING that consists only of
    whitespace characters (spaces, tabs, line breaks, ...) counts as empty as
    well and is removed, too.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List whose empty entries are removed."}),
            },
            "optional": {
                "treat_whitespace_as_empty": (
                    IO.BOOLEAN,
                    {
                        "default": False,
                        "tooltip": "When enabled, STRINGs that consist only of whitespace (spaces, tabs, line breaks) are removed as well.",
                    },
                ),
            },
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List without the empty entries.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "filter_empty"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def filter_empty(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        treat_whitespace_as_empty = as_bool(kwargs.get("treat_whitespace_as_empty"))
        result = [value for value in (kwargs.get("list") or []) if not is_empty_entry(value, treat_whitespace_as_empty)]
        return (result,)


class DataListFilterSelect(ComfyNodeABC):
    """
    Filters a Data List using boolean values.

    This node takes a value Data List and a filter Data List (containing only boolean values).
    It returns two new Data Lists containing only the elements from the value list where the
    corresponding element in the filter list is true or false.

    If the lists have different lengths, the last element of the shorter list is repeated
    till the lengths are matching.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "value": (IO.ANY, {"tooltip": "The Data List of values to split."}),
                "select": (IO.BOOLEAN, {"tooltip": "Data List of booleans routing each value to the 'true' or 'false' output."}),
            }
        }

    RETURN_TYPES = (IO.ANY, IO.ANY)
    RETURN_NAMES = ("true", "false")
    OUTPUT_TOOLTIPS = ("Values whose selector was True.", "Values whose selector was False.")
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "select"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (
        True,
        True,
    )

    def select(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        values = kwargs.get("value") or []
        selects = kwargs.get("select") or []

        # Create a new list with only items where the filter is False
        result_true, result_false = [], []
        for value, select in zip(values, selects):
            (result_true if select else result_false).append(value)

        return result_true, result_false


class DataListFirst(ComfyNodeABC):
    """
    Returns the first element in a list.

    This node takes a list as input and returns the first element of the list.
    If the list is empty, it returns None.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to read from."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("first_element",)
    OUTPUT_TOOLTIPS = ("The first element of the list (None when empty).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "get_first_element"
    INPUT_IS_LIST = True

    def get_first_element(self, **kwargs: list[Any]) -> tuple[Any]:
        input_list = kwargs.get("list") or []
        return (input_list[0] if input_list else None,)


class DataListGetItem(ComfyNodeABC):
    """
    Retrieves an item at a specified position in a list.

    This node takes a list and an index as inputs, then returns the item at the specified index.
    Negative indices count from the end of the list.
    Out of range indices return None.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to read from."}),
                "index": (IO.INT, {"default": 0, "tooltip": "Position of the item; negative counts from the end."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("item",)
    OUTPUT_TOOLTIPS = ("The item at the index (None when out of range).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "get_item"
    INPUT_IS_LIST = True

    def get_item(self, **kwargs: list[Any]) -> tuple[Any]:
        index = (kwargs.get("index") or [0])[0]
        try:
            return ((kwargs.get("list") or [])[index],)
        except IndexError:
            return (None,)


class DataListIndex(ComfyNodeABC):
    """
    Returns the index of the first occurrence of a value in a list.

    This node takes a list and a value as inputs, then returns the index of the first
    occurrence of the value. Optional start and end parameters limit the search to a slice
    of the list. Returns -1 if the value is not present.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to search."}),
                "value": (IO.ANY, {"tooltip": "The value whose first occurrence is located."}),
            },
            "optional": {
                "start": (IO.INT, {"default": 0, "tooltip": "Start position of the search slice."}),
                "end": (IO.INT, {"default": -1, "tooltip": "End position of the search slice (-1 means the end)."}),
            },
        }

    RETURN_TYPES = (IO.INT,)
    RETURN_NAMES = ("index",)
    OUTPUT_TOOLTIPS = ("Index of the first occurrence (-1 when the value is absent).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "list_index"
    INPUT_IS_LIST = True

    def list_index(self, **kwargs: list[Any]) -> tuple[int]:
        input_list = kwargs.get("list") or []
        value = (kwargs.get("value") or [None])[0]
        start = (kwargs.get("start") or [0])[0]
        end = (kwargs.get("end") or [-1])[0]
        if end == -1:
            end = len(input_list)

        try:
            return (input_list.index(value, start, end),)
        except ValueError:
            return (-1,)


class DataListInsert(ComfyNodeABC):
    """
    Inserts an item at a specified position in a list.

    This node takes a list, an index, and any item as inputs, then returns a new
    list with the item inserted at the specified index.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to insert into."}),
                "index": (IO.INT, {"default": 0, "tooltip": "Position at which to insert the item."}),
                "item": (IO.ANY, {"tooltip": "The item to insert."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with the item inserted at the index.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "insert"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def insert(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        result = (kwargs.get("list") or []).copy()
        result.insert((kwargs.get("index") or [0])[0], (kwargs.get("item") or [None])[0])
        return (result,)


class DataListLast(ComfyNodeABC):
    """
    Returns the last element in a list.

    This node takes a list as input and returns the last element of the list.
    If the list is empty, it returns None.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to read from."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("last_element",)
    OUTPUT_TOOLTIPS = ("The last element of the list (None when empty).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "get_last_element"
    INPUT_IS_LIST = True

    def get_last_element(self, **kwargs: list[Any]) -> tuple[Any]:
        input_list = kwargs.get("list") or []
        return (input_list[-1] if input_list else None,)


class DataListLength(ComfyNodeABC):
    """
    Counts the number of items in a list.

    This node takes a list as input and returns its length as an integer.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to measure."}),
            }
        }

    RETURN_TYPES = (IO.INT,)
    RETURN_NAMES = ("length",)
    OUTPUT_TOOLTIPS = ("The number of items in the list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "length"
    INPUT_IS_LIST = True

    def length(self, **kwargs: list[Any]) -> tuple[int]:
        return (len(kwargs.get("list") or []),)


class DataListMax(ComfyNodeABC):
    """
    Finds the maximum value in a list of numbers.

    This node takes a list of numbers (either FLOAT or INT) and returns
    the maximum value. Returns None if the list is empty or if it contains
    non-numeric values.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.NUMBER, {"tooltip": "The Data List of numbers."}),
            }
        }

    RETURN_TYPES = (IO.NUMBER,)
    RETURN_NAMES = ("max",)
    OUTPUT_TOOLTIPS = ("The maximum value (None when empty or not comparable).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "find_max"
    INPUT_IS_LIST = True

    def find_max(self, **kwargs: list[Any]) -> tuple[Any]:
        values = kwargs.get("list") or []
        if not values:
            return (None,)

        try:
            # Return the same type as found in the maximum value
            return (max(values),)
        except (TypeError, ValueError):
            # Handle case where list contains non-comparable elements
            return (None,)


class DataListMin(ComfyNodeABC):
    """
    Finds the minimum value in a list of numbers.

    This node takes a list of numbers (either FLOAT or INT) and returns
    the minimum value. Returns None if the list is empty or if it contains
    non-numeric values.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.NUMBER, {"tooltip": "The Data List of numbers."}),
            }
        }

    RETURN_TYPES = (IO.NUMBER,)
    RETURN_NAMES = ("min",)
    OUTPUT_TOOLTIPS = ("The minimum value (None when empty or not comparable).",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "find_min"
    INPUT_IS_LIST = True

    def find_min(self, **kwargs: list[Any]) -> tuple[Any]:
        values = kwargs.get("list") or []
        if not values:
            return (None,)

        try:
            # Return the same type as found in the minimum value
            return (min(values),)
        except (TypeError, ValueError):
            # Handle case where list contains non-comparable elements
            return (None,)


class DataListPop(ComfyNodeABC):
    """
    Removes and returns an item at a specified position in a list.

    This node takes a list and an index as inputs, then returns both the new list
    with the item removed and the removed item. If no index is specified,
    removes and returns the last item.
    When the list is empty, the item is None.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to pop from."}),
            },
            "optional": {
                "index": (IO.INT, {"default": -1, "tooltip": "Position of the item to remove (-1 = last item)."}),
            },
        }

    RETURN_TYPES = (IO.ANY, IO.ANY)
    RETURN_NAMES = ("list", "item")
    OUTPUT_TOOLTIPS = ("The list with the item removed.", "The removed item (None when empty or the index is invalid).")
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "pop"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True, False)

    def pop(self, **kwargs: list[Any]) -> tuple[list[Any], Any]:
        result = (kwargs.get("list") or []).copy()
        index = (kwargs.get("index") or [-1])[0]
        try:
            item = result.pop(index)
            return result, item
        except IndexError:
            return result, None


class DataListPopRandom(ComfyNodeABC):
    """
    Removes and returns a random element from a list.

    This node takes a list as input and returns the list with the random element removed
    and the removed element itself. If the list is empty, it returns None for the element.
    An optional seed can be provided for reproducible selection.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to pop a random element from."}),
            },
            "optional": {
                "seed": (
                    IO.INT,
                    {
                        "default": 0,
                        "min": 0,
                        "max": 0xFFFFFFFFFFFFFFFF,
                        "control_after_generate": True,
                        "tooltip": "Seed for reproducible selection. Leave empty to pick randomly each run.",
                    },
                ),
            },
        }

    RETURN_TYPES = (IO.ANY, IO.ANY)
    RETURN_NAMES = ("list", "item")
    OUTPUT_TOOLTIPS = ("The list with a random element removed.", "The removed element (None when the list is empty).")
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "pop_random_element"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True, False)

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        seed = kwargs.get("seed")
        if seed is None:
            return float("NaN")  # Not equal to anything -> trigger recalculation
        # INPUT_IS_LIST wraps scalars in a list
        if isinstance(seed, list):
            seed = seed[0] if seed else None
            if seed is None:
                return float("NaN")
        return seed

    def pop_random_element(self, **kwargs: list[Any]) -> tuple[list[Any], Any]:
        import random

        input_list = (kwargs.get("list") or []).copy()
        seed_values = kwargs.get("seed")
        seed = seed_values[0] if seed_values is not None else None
        rng = random.Random(seed) if seed is not None else random
        if input_list:
            random_element = input_list.pop(rng.randrange(len(input_list)))
            return input_list, random_element
        return input_list, None


class DataListRange(ComfyNodeABC):
    """
    Creates a data list containing a sequence of numbers.

    This node generates a sequence of numbers similar to Python's range() function.
    It takes start, stop, and step parameters to define the sequence.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "start": ("INT", {"default": 0, "tooltip": "First number of the sequence (inclusive)."}),
                "stop": ("INT", {"default": 10, "tooltip": "Stop value of the sequence (exclusive)."}),
            },
            "optional": {
                "step": ("INT", {"default": 1, "tooltip": "Step between numbers; must not be 0."}),
            },
        }

    RETURN_TYPES = ("INT",)
    FUNCTION = "create_range"
    RETURN_NAMES = ("range",)
    OUTPUT_TOOLTIPS = ("The generated numbers as a Data List.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    OUTPUT_IS_LIST = (True,)

    def create_range(self, stop: int, start: int = 0, step: int = 1) -> tuple[list[int]]:
        if step == 0:
            raise ValueError("Step cannot be zero")
        return (list(range(start, stop, step)),)


class DataListRemove(ComfyNodeABC):
    """
    Removes the first occurrence of a specified value from a list.

    This node takes a list and a value as inputs, then returns a new list with
    the first occurrence of the value removed. Raises a ValueError if the value is not present.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to remove from."}),
                "value": (IO.ANY, {"tooltip": "The value whose first occurrence is removed."}),
            }
        }

    RETURN_TYPES = (
        IO.ANY,
        IO.BOOLEAN,
    )
    RETURN_NAMES = (
        "list",
        "success",
    )
    OUTPUT_TOOLTIPS = ("The list with the first occurrence removed.", "True when the value was present and removed.")
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "remove"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (
        True,
        False,
    )

    def remove(self, **kwargs: list[Any]) -> tuple[list[Any], bool]:
        result = (kwargs.get("list") or []).copy()
        value = kwargs.get("value") or []
        try:
            result.remove(value[0])
            return result, True
        except ValueError:
            return result, False


class DataListReverse(ComfyNodeABC):
    """
    Reverses the order of items in a list.

    This node takes a list as input and returns a new list with the items in reversed order.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to reverse."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with the items in reversed order.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "reverse"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def reverse(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        result = (kwargs.get("list") or []).copy()
        result.reverse()
        return (result,)


class DataListSetItem(ComfyNodeABC):
    """
    Sets an item at a specified position in a list.

    This node takes a list, an index, and a value, then returns a new list with
    the item at the specified index replaced by the value.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to modify."}),
                "index": (IO.INT, {"default": 0, "tooltip": "Position of the item to replace."}),
                "value": (IO.ANY, {"tooltip": "The new value."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with the item at the index replaced.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "set_item"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def set_item(self, **kwargs: list[Any]) -> tuple[Any]:
        input_list = kwargs.get("list") or []
        index = (kwargs.get("index") or [0])[0]
        value = (kwargs.get("value") or [None])[0]
        try:
            result = input_list.copy()
            result[index] = value
            return (result,)
        except IndexError:
            raise IndexError(f"Index {index} out of range for list of length {len(input_list)}")


class DataListShuffle(ComfyNodeABC):
    """
    Shuffles the items in a list using a seed for reproducibility.

    This node takes a list and a seed as input and returns a new shuffled list.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to shuffle."}),
                "seed": (IO.INT, {"default": 0, "tooltip": "Seed for reproducible shuffling."}),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new Data List with the items shuffled.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "shuffle_list"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def shuffle_list(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        import random

        input_list = kwargs.get("list") or []
        seed = (kwargs.get("seed") or [0])[0]
        random.seed(seed)
        result = input_list.copy()
        random.shuffle(result)
        return (result,)


class DataListSlice(ComfyNodeABC):
    """
    Creates a slice of a list.

    This node takes a list and start/stop/step parameters, and returns a new list
    containing the specified slice of the original list.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to slice."}),
            },
            "optional": {
                "start": (IO.INT, {"default": 0, "tooltip": "Start index (inclusive)."}),
                "stop": (IO.INT, {"default": INT_MAX, "tooltip": "Stop index (exclusive); INT_MAX means the end."}),
                "step": (IO.INT, {"default": 1, "tooltip": "Step between indices."}),
            },
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The requested slice of the list.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "slice"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def slice(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        input_list = kwargs.get("list") or []
        start = (kwargs.get("start") or [0])[0]
        stop = (kwargs.get("stop") or [INT_MAX])[0]
        step = (kwargs.get("step") or [1])[0]

        return (input_list[start:stop:step],)


class DataListSort(ComfyNodeABC):
    """
    Sorts the items in a list.

    This node takes a list as input and returns a new sorted list.
    Options include sorting in reverse order and using a key function.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to sort."}),
            },
            "optional": {
                "reverse": (["False", "True"], {"default": "False", "tooltip": "Sort in descending order when True."}),
            },
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("A new sorted Data List.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "sort"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def sort(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        # Convert string to boolean
        reverse = (kwargs.get("reverse") or ["False"])[0] == "True"

        result = sorted(kwargs.get("list") or [], reverse=reverse)
        return (result,)


class DataListSum(ComfyNodeABC):
    """
    Sum all elements of the data list.
    Returns 0 for an empty list.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.NUMBER, {"tooltip": "The Data List of numbers to sum."}),
            },
            "optional": {
                "start": (IO.INT, {"default": 0, "tooltip": "Initial value added to the sum."}),
            },
        }

    RETURN_TYPES = (
        IO.INT,
        IO.FLOAT,
    )
    RETURN_NAMES = (
        "int_sum",
        "float_sum",
    )
    OUTPUT_TOOLTIPS = ("The total as an integer.", "The total as a float.")
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "sum_list"
    INPUT_IS_LIST = True

    def sum_list(self, **kwargs: list[Any]) -> tuple[int, float]:
        input_list = kwargs.get("list") or []
        start = (kwargs.get("start") or [0])[0]
        result = sum(input_list, start)
        return int(result), float(result)


class DataListZip(ComfyNodeABC):
    """
    Combines multiple lists element-wise.

    This node takes multiple Data Lists as input and returns a new Data List
    where each item is a list containing the corresponding elements from the input lists.
    The length of the output list will be equal to the length of the shortest input list.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list1": (IO.ANY, {"tooltip": "First Data List."}),
                "list2": (IO.ANY, {"tooltip": "Second Data List."}),
            },
            "optional": {
                "list3": (IO.ANY, {"tooltip": "Optional additional Data List."}),
                "list4": (IO.ANY, {"tooltip": "Optional additional Data List."}),
            },
        }

    RETURN_TYPES = (IO.ANY,)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("Elements combined element-wise; length matches the shortest input.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "zip_lists"
    INPUT_IS_LIST = True
    OUTPUT_IS_LIST = (True,)

    def zip_lists(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        lists = [(kwargs.get("list1") or []), (kwargs.get("list2") or [])]

        if "list3" in kwargs:
            lists.append(kwargs["list3"] or [])

        if "list4" in kwargs:
            lists.append(kwargs["list4"] or [])

        # Zip the lists together and convert each tuple to a list
        result = [list(item) for item in zip(*lists)]
        return (result,)


class DataListToList(ComfyNodeABC):
    """
    Converts a ComfyUI Data List into a LIST object.

    This node takes a Data List input (which is typically a list of items with the same type)
    and converts it to a LIST object (a Python list as a single variable).
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to convert."}),
            }
        }

    RETURN_TYPES = ("LIST",)
    RETURN_NAMES = ("list",)
    OUTPUT_TOOLTIPS = ("The Data List's items as a single Python LIST value.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "convert"
    INPUT_IS_LIST = True

    def convert(self, **kwargs: list[Any]) -> tuple[list[Any]]:
        return (list(kwargs.get("list") or []).copy(),)


class DataListToSet(ComfyNodeABC):
    """
    Converts a ComfyUI Data List into a LIST object.

    This node takes a Data List input (which is typically a list of items with the same type)
    and converts it to a LIST object (a Python list as a single variable).
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "list": (IO.ANY, {"tooltip": "The Data List to convert."}),
            }
        }

    RETURN_TYPES = ("SET",)
    RETURN_NAMES = ("set",)
    OUTPUT_TOOLTIPS = ("A SET of the Data List's unique items.",)
    CATEGORY = "Basic/Data List"
    DESCRIPTION = cleandoc(__doc__ or "")
    FUNCTION = "convert"
    INPUT_IS_LIST = True

    def convert(self, **kwargs: list[Any]) -> tuple[set[Any]]:
        return (set(kwargs.get("list") or []),)


NODE_CLASS_MAPPINGS = {
    "Basic data handling: DataListCreate": DataListCreate,
    "Basic data handling: DataListListCreate": DataListListCreate,
    "Basic data handling: DataListCreateFromBoolean": DataListCreateFromBoolean,
    "Basic data handling: DataListCreateFromFloat": DataListCreateFromFloat,
    "Basic data handling: DataListCreateFromInt": DataListCreateFromInt,
    "Basic data handling: DataListCreateFromString": DataListCreateFromString,
    "Basic data handling: DataListAll": DataListAll,
    "Basic data handling: DataListAny": DataListAny,
    "Basic data handling: DataListAppend": DataListAppend,
    "Basic data handling: DataListContains": DataListContains,
    "Basic data handling: DataListCount": DataListCount,
    "Basic data handling: DataListEnumerate": DataListEnumerate,
    "Basic data handling: DataListExtend": DataListExtend,
    "Basic data handling: DataListFilter": DataListFilter,
    "Basic data handling: DataListFilterEmpty": DataListFilterEmpty,
    "Basic data handling: DataListFilterSelect": DataListFilterSelect,
    "Basic data handling: DataListFirst": DataListFirst,
    "Basic data handling: DataListGetItem": DataListGetItem,
    "Basic data handling: DataListIndex": DataListIndex,
    "Basic data handling: DataListInsert": DataListInsert,
    "Basic data handling: DataListLast": DataListLast,
    "Basic data handling: DataListLength": DataListLength,
    "Basic data handling: DataListMax": DataListMax,
    "Basic data handling: DataListMin": DataListMin,
    "Basic data handling: DataListPop": DataListPop,
    "Basic data handling: DataListPopRandom": DataListPopRandom,
    "Basic data handling: DataListRange": DataListRange,
    "Basic data handling: DataListRemove": DataListRemove,
    "Basic data handling: DataListReverse": DataListReverse,
    "Basic data handling: DataListSetItem": DataListSetItem,
    "Basic data handling: DataListShuffle": DataListShuffle,
    "Basic data handling: DataListSlice": DataListSlice,
    "Basic data handling: DataListSort": DataListSort,
    "Basic data handling: DataListSum": DataListSum,
    "Basic data handling: DataListZip": DataListZip,
    "Basic data handling: DataListToList": DataListToList,
    "Basic data handling: DataListToSet": DataListToSet,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Basic data handling: DataListCreate": "create Data List",
    "Basic data handling: DataListListCreate": "create Data List of Lists",
    "Basic data handling: DataListCreateFromBoolean": "create Data List from BOOLEANs",
    "Basic data handling: DataListCreateFromFloat": "create Data List from FLOATs",
    "Basic data handling: DataListCreateFromInt": "create Data List from INTs",
    "Basic data handling: DataListCreateFromString": "create Data List from STRINGs",
    "Basic data handling: DataListAll": "all",
    "Basic data handling: DataListAny": "any",
    "Basic data handling: DataListAppend": "append",
    "Basic data handling: DataListContains": "contains",
    "Basic data handling: DataListCount": "count",
    "Basic data handling: DataListEnumerate": "enumerate",
    "Basic data handling: DataListExtend": "extend",
    "Basic data handling: DataListFilter": "filter",
    "Basic data handling: DataListFilterEmpty": "filter empty",
    "Basic data handling: DataListFilterSelect": "filter select",
    "Basic data handling: DataListFirst": "first",
    "Basic data handling: DataListGetItem": "get item",
    "Basic data handling: DataListIndex": "index",
    "Basic data handling: DataListInsert": "insert",
    "Basic data handling: DataListLast": "last",
    "Basic data handling: DataListLength": "length",
    "Basic data handling: DataListMax": "max",
    "Basic data handling: DataListMin": "min",
    "Basic data handling: DataListPop": "pop",
    "Basic data handling: DataListPopRandom": "pop random",
    "Basic data handling: DataListRange": "range",
    "Basic data handling: DataListRemove": "remove",
    "Basic data handling: DataListReverse": "reverse",
    "Basic data handling: DataListSetItem": "set item",
    "Basic data handling: DataListShuffle": "shuffle",
    "Basic data handling: DataListSlice": "slice",
    "Basic data handling: DataListSort": "sort",
    "Basic data handling: DataListSum": "sum",
    "Basic data handling: DataListZip": "zip",
    "Basic data handling: DataListToList": "convert to LIST",
    "Basic data handling: DataListToSet": "convert to SET",
}
