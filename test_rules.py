from rules import can_create, order_status

LIMIT_CASES = [
    ((6, 100), True),   # TC1
    ((7, 100), False),  # TC2
]

SPECIAL_CASES = [
    ((99,), "on_hold"), # TC3
    ((100,), "ready"),  # TC4
]


def run_tests():
    for inputs, expected in LIMIT_CASES:
        actual = can_create(*inputs)
        print(f"can_create{inputs}: expected={expected}, actual={actual}")
        assert actual == expected

    for inputs, expected in SPECIAL_CASES:
        actual = order_status(*inputs)
        print(f"order_status{inputs}: expected={expected}, actual={actual}")
        assert actual == expected


if __name__ == "__main__":
    run_tests()
    print("All tests passed!")
