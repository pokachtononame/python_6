#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def deep_equal(a, b):
    """Рекурсивное сравнение словарей или списков."""
    if type(a) != type(b):
        return False

    if not isinstance(a, (dict, list)):
        return a == b

    if isinstance(a, list):
        if len(a) != len(b):
            return False
        for i in range(len(a)):
            if not deep_equal(a[i], b[i]):
                return False
        return True

    if isinstance(a, dict):
        if set(a.keys()) != set(b.keys()):
            return False
        for key in a:
            if not deep_equal(a[key], b[key]):
                return False
        return True

    return False

if __name__ == "__main__":
    first_list = [{"a": {"b": 23}}]
    second_list = [{"a": {"b": 23}}]
    print(
        f"deep_equal({first_list}, {second_list}) = ",
        deep_equal(first_list, second_list)
    )