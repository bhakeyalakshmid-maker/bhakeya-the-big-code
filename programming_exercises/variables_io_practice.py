"""Week 1 Practice: Variables, Data Types, and Input/Output.

Domain 2 - Challenge 93: The Big Code (Google)
"""


def show_basic_types():
    count = 42
    pi_approx = 3.14
    is_active = True
    course_name = "B.E. CSE"

    print("=== Basic Data Types ===")
    print(f"int   : count       = {count} ({type(count).__name__})")
    print(f"float : pi_approx   = {pi_approx} ({type(pi_approx).__name__})")
    print(f"bool  : is_active   = {is_active} ({type(is_active).__name__})")
    print(f"str   : course_name = {course_name!r} ({type(course_name).__name__})")


def show_assignment_vs_equality():
    print("\n=== Assignment (=) vs Equality (==) ===")
    x = 5
    print(f"After x = 5, x == 5 is {x == 5}")
    print(f"After x = 5, x == 10 is {x == 10}")


def show_input_conversion():
    print("\n=== Input/Output Example (Simulated Input) ===")
    raw_score = "88"
    numeric_score = int(raw_score)
    print(f"Raw string score : {raw_score!r} ({type(raw_score).__name__})")
    print(f"Integer score    : {numeric_score} ({type(numeric_score).__name__})")
    print(f"Passed (>= 50)?  : {numeric_score >= 50}")


if __name__ == "__main__":
    show_basic_types()
    show_assignment_vs_equality()
    show_input_conversion()
