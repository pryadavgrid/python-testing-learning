from driver import can_drive 


def test_age_greater_than_18(): 
    assert can_drive(20) == "You can drive" 
    
def test_age_less_than_18(): 
    assert can_drive(16) == "You can not drive"




# Run Command
# pip install pytest

# Run pytest
# Run all tests:
# pytest

# Run a specific file:
# pytest test_driver_pytest.py

# Verbose output:
# pytest -v




# Successful Output (pytest)
# ================= test session starts =================

# test_driver_pytest.py::test_age_greater_than_18 PASSED
# test_driver_pytest.py::test_age_less_than_18 PASSED

# ================= 2 passed =================

# Failed Output (pytest)
# Suppose the function is incorrect:

# def can_drive(age):
#     return "You can drive"

# Output:

# ================================ FAILURES ================================

# def test_age_less_than_18():
# >       assert can_drive(16) == "You can not drive"

# E       AssertionError:
# E       assert 'You can drive' == 'You can not drive'

# ===================== 1 failed, 1 passed =====================