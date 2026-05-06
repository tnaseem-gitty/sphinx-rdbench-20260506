from my_extension import RoundedTimeDelta
from datetime import timedelta

def test_rounded_timedelta_serialization():
    td_field = RoundedTimeDelta(precision="milliseconds")

    # Test case 1: 345 milliseconds
    obj = {"td_field": timedelta(milliseconds=345)}
    result = td_field.serialize("td_field", obj)
    assert result == 345, f"Expected 345, but got {result}"

    # Test case 2: 344.9 milliseconds (should round up to 345)
    obj = {"td_field": timedelta(milliseconds=344.9)}
    result = td_field.serialize("td_field", obj)
    assert result == 345, f"Expected 345, but got {result}"

    # Test case 3: 344.4 milliseconds (should round down to 344)
    obj = {"td_field": timedelta(milliseconds=344.4)}
    result = td_field.serialize("td_field", obj)
    assert result == 344, f"Expected 344, but got {result}"

    print("All tests passed successfully!")

if __name__ == "__main__":
    test_rounded_timedelta_serialization()
