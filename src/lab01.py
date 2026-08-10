"""Lab 01 public functions.

Implement the published contract without changing the function names or
parameters. Keep this module free of input(), print(), files, and UI code.
"""


def classify_score(score: int) -> str:
    """Return ``red``, ``amber``, or ``green`` for a score from 0 to 100."""

    if type(score) is not int:
        raise TypeError

    if score < 0 or score > 100:
        raise ValueError

    if score < 60:
        return "red"

    if 60 <= score < 80:
        return "amber"

    if 80 <= score <= 100:
        return "green"
    
    raise NotImplementedError("TODO: implement the Lab 01 score contract")


def format_student_record(name: str, score: int) -> str:
    """Return ``<trimmed name> | <score> | <classification>``."""

    if type(name) is not str:
        raise TypeError

    if type(score) is bool:
        raise TypeError

    if type(score) is not int:
        raise TypeError
    
    if score < 0 or score > 100:
        raise ValueError

    if not name.strip():
        raise ValueError

    color = classify_score(score)

    return f"{name.strip()} | {score} | {color}"

    """raise NotImplementedError("TODO: implement the Lab 01 record contract")"""

