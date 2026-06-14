import unittest 
from driver import can_drive 

class TestCanDrive(unittest.TestCase): 
    def test_age_greater_than_18(self): 
        self.assertEqual( can_drive(20), "You can drive" ) 
        
    def test_age_less_than_18(self): 
        self.assertEqual( can_drive(16), "You can not drive" ) 
        
        
        
        
if __name__ == "__main__": 
    unittest.main()



# Run Command 
# python test_driver_unittest.py

# Successful Output (unittest)
# ..
# ----------------------------------------------------------------------
# Ran 2 tests in 0.001s

# OK

# Explanation:

# . = First test passed
# . = Second test passed
# OK = All tests passed


# Failed Output (unittest)

# Suppose the function is wrong:

# def can_drive(age):
#     return "You can drive"

# Running the tests may produce:

# .F

# ======================================================================
# FAIL: test_age_less_than_18
# ----------------------------------------------------------------------
# AssertionError:
# 'You can drive'
# !=
# 'You can not drive'

# Explanation:

# F = Test Failed
