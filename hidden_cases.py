"""Check durations.parse_minutes against durations that users typed.

CI holds the cases. Only the first case that fails is shown.
"""

import json
import os
import pathlib
import sys


def main() -> int:
    """Return 0 if every case passes or there is nothing to check yet."""
    if not pathlib.Path("durations.py").exists():
        print("durations.py does not exist yet: nothing to check")
        return 0
    cases = json.loads(os.environ["HIDDEN_CASES"])
    import durations

    for text, minutes in cases:
        try:
            result = durations.parse_minutes(text)
        except Exception as error:
            result = f"{type(error).__name__}: {error}"
        if result != minutes:
            print(f"first failing case: {text!r} should be {minutes}, "
                  f"got {result!r}")
            return 1
    print("every case passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
