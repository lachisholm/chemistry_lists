# test_chemistry_1.py
# Test file for CSE 111 - 07 Prove Milestone: Lists

from chemistry import make_periodic_table


def test_make_periodic_table():
    """Verify that the make_periodic_table function works correctly."""
    table = make_periodic_table()

    # Check that there are 94 elements in the list
    assert len(table) == 94

    # Spot check a few known elements
    assert table[0] == ["Ac", "Actinium", 227]
    assert table[12] == ["C", "Carbon", 12.0107]
    assert table[55] == ["Pm", "Promethium", 145]
    assert table[-1] == ["Zr", "Zirconium", 91.224]
