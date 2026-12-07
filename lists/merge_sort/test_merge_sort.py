import ast
from pathlib import Path

import pytest

try:
    import merge_sort as merge_sort_module
    from merge_sort import merge_sort
except ImportError:
    merge_sort_module = None
    merge_sort = None

pytestmark = pytest.mark.skipif(
    merge_sort is None, reason="merge_sort function not implemented"
)


def nodes_inside_functions(tree):
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            yield from ast.walk(node)


def test_no_sort_shortcuts():
    source = Path(merge_sort_module.__file__).read_text(encoding="utf-8")
    for node in nodes_inside_functions(ast.parse(source)):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id != "sorted", "sorted() is not allowed"
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in {"sort", "sorted"}, (
                    f".{node.func.attr}() is not allowed"
                )


@pytest.mark.parametrize(
    "list1, list2, expected",
    [
        ([], [], []),
        ([], [2, 3, 5], [2, 3, 5]),
        ([2, 3, 5], [], [2, 3, 5]),
        ([5], [3], [3, 5]),
        ([2, 3], [5, 7], [2, 3, 5, 7]),
        ([2, 5, 11], [3, 7, 13], [2, 3, 5, 7, 11, 13]),
        ([1, 5, 9], [2, 6, 10], [1, 2, 5, 6, 9, 10]),
        ([1, 3, 3], [2, 3, 4], [1, 2, 3, 3, 3, 4]),
    ],
)
def test_merge_sort(list1, list2, expected):
    original1 = list1.copy()
    original2 = list2.copy()
    assert merge_sort(list1, list2) == expected
    assert list1 == original1, "list1 should not be modified"
    assert list2 == original2, "list2 should not be modified"
