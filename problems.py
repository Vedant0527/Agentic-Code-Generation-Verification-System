PROBLEMS = [
    {
        "name": "Two Sum",
        "description": "Given a list of integers and a target, return indices of two numbers that add up to target.",
        "tests": [
            (([2, 7, 11, 15], 9), [0, 1]),
            (([3, 2, 4], 6), [1, 2]),
            (([3, 3], 6), [0, 1]),
        ]
    },
    {
        "name": "Reverse String",
        "description": "Return the reverse of a given string.",
        "tests": [
            (("hello",), "olleh"),
            (("world",), "dlrow"),
        ]
    },
    {
        "name": "Fibonacci",
        "description": "Return the nth Fibonacci number (0-indexed).",
        "tests": [
            ((0,), 0),
            ((1,), 1),
            ((6,), 8),
            ((10,), 55),
        ]
    },
    {
        "name": "Longest Substring Without Repeating Characters",
        "description": "Return length of longest substring without repeating characters.",
        "tests": [
            (("abcabcbb",), 3),
            (("bbbbb",), 1),
            (("pwwkew",), 3),
        ]
    }
]
