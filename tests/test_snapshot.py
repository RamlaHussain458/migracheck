from migracheck.snapshot import find_lost_values


def test_unchanged_data_is_safe():
    assert find_lost_values({1: "a", 2: None}, {1: "a", 2: None}) == []


def test_emptied_value_is_reported():
    assert find_lost_values({1: "a"}, {1: None}) == [1]


def test_changed_value_is_reported():
    assert find_lost_values({1: "a"}, {1: "b"}) == [1]


def test_missing_row_is_reported():
    assert find_lost_values({1: "a", 2: "b"}, {1: "a"}) == [2]


def test_new_row_is_not_reported():
    assert find_lost_values({1: "a"}, {1: "a", 2: "b"}) == []
