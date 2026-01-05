"""Building Programs - Module 03: Testing Basics with pytest
==========================================================

Learn testing fundamentals:
- Writing test functions
- Assertions
- pytest fixtures
- Parametrized tests
- Test organization

Prerequisites: Foundation Layer + Modules 01-02
Time: 2-2.5 hours

To run tests: pytest
"""

import pytest

# ============================================================================
# FUNCTIONS TO TEST
# ============================================================================


def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def is_even(n: int) -> bool:
    """Check if number is even."""
    return n % 2 == 0


def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# ============================================================================
# BASIC TESTS
# ============================================================================


def test_add() -> None:
    """Test addition function."""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_is_even() -> None:
    """Test even check."""
    assert is_even(2) is True
    assert is_even(3) is False
    assert is_even(0) is True


def test_divide() -> None:
    """Test division."""
    assert divide(10, 2) == 5.0
    assert divide(9, 3) == 3.0


def test_divide_by_zero() -> None:
    """Test division by zero raises error."""
    with pytest.raises(ValueError):
        divide(10, 0)


# ============================================================================
# PARAMETRIZED TESTS
# ============================================================================


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (100, 200, 300),
])
def test_add_parametrized(a: int, b: int, expected: int) -> None:
    """Test add with multiple inputs."""
    assert add(a, b) == expected


# ============================================================================
# FIXTURES
# ============================================================================


@pytest.fixture
def sample_numbers() -> list[int]:
    """Provide sample numbers for tests."""
    return [1, 2, 3, 4, 5]


def test_with_fixture(sample_numbers: list[int]) -> None:
    """Test using fixture."""
    assert len(sample_numbers) == 5
    assert sum(sample_numbers) == 15


# ============================================================================
# DEMONSTRATION (NOT ACTUAL TESTS)
# ============================================================================


def demo_tests() -> None:
    """Demonstrate test concepts."""
    print("=" * 70)
    print("PYTEST TESTING BASICS")
    print("=" * 70)

    print("""
To run these tests:
    pytest test_examples.py          # Run this file
    pytest                           # Run all tests
    pytest -v                        # Verbose output
    pytest -k "add"                  # Run tests matching "add"

Test structure:
    - Test files: test_*.py or *_test.py
    - Test functions: test_*()
    - Use assert for checks
    - Use fixtures for setup
    - Use parametrize for multiple cases

✅ What you learned:
   1. Writing test functions
   2. Using assert statements
   3. Testing exceptions with pytest.raises
   4. Parametrized tests
   5. Fixtures for test data

📚 Next: 04_code_quality/ - ruff, mypy, git!

💡 Pro tips:
   - Write tests as you code
   - Test edge cases
   - One assert per test (ideally)
   - Use descriptive test names
    """)


if __name__ == "__main__":
    demo_tests()
