#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def merge_dicts(*args):
    """Объединение словарей с сохранением наибольших значений."""
    result = {}
    for arg in args:
        if isinstance(arg, dict):
            for key, value in arg.items():
                if key not in result or value > result[key]:
                    result[key] = value
    return result

if __name__ == "__main__":
    first_dict = {"a": 4, "b": 3, "c": 6}
    second_dict = {"b": 4, "c": 4, "d": 7}
    merge_result = merge_dicts(first_dict, second_dict)
    print(f"merge_dicts({first_dict}, {second_dict}) = {merge_result}")