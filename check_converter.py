"""Six automated checks for the EdBytes-required conversion functions."""
import contextlib
import io
import math
import converter

CHECKS = [
    ("100 C to F", converter.celsius_to_fahrenheit, 100, 212.0),
    ("-40 C to F", converter.celsius_to_fahrenheit, -40, -40.0),
    ("0 C to F", converter.celsius_to_fahrenheit, 0, 32.0),
    ("10 km to miles", converter.km_to_miles, 10, 6.21371),
    ("0 km to miles", converter.km_to_miles, 0, 0.0),
    ("5 kg to pounds", converter.kg_to_pounds, 5, 11.0231),
]

def main():
    passed = 0
    for name, function, value, expected in CHECKS:
        output = io.StringIO()
        try:
            with contextlib.redirect_stdout(output):
                actual = function(value)
            if output.getvalue():
                raise AssertionError("function printed output; it should only return a number")
            if not isinstance(actual, (int, float)):
                raise AssertionError(f"expected a number, received {type(actual).__name__}")
            if not math.isclose(actual, expected, rel_tol=0, abs_tol=0.001):
                raise AssertionError(f"expected {expected}, received {actual}")
            print(f"PASS: {name}")
            passed += 1
        except Exception as error:
            print(f"FAIL: {name} - {error}")
    print(f"\nResult: {passed}/{len(CHECKS)} checks passed.")
    return 0 if passed == len(CHECKS) else 1

if __name__ == "__main__":
    raise SystemExit(main())
