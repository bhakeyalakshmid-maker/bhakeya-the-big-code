"""Week 1 Mandatory Practice: Five Conditional and Loop Exercises.

Domain 2 - Challenge 93: The Big Code (Google)
"""


def exercise_1_number_sign(number):
    """Classify a number as Positive, Negative, or Zero using if/elif/else."""
    if number > 0:
        return f"{number} is Positive"
    elif number < 0:
        return f"{number} is Negative"
    else:
        return f"{number} is Zero"


def exercise_2_find_largest(numbers):
    """Find the largest number in a non-empty list using a loop."""
    largest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
    return largest


def exercise_3_fizz_buzz_short(limit):
    """Return a short FizzBuzz sequence from 1 to limit."""
    result = []
    for i in range(1, limit + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def exercise_4_factorial(n):
    """Calculate n! using a while loop."""
    product = 1
    current = 1
    while current <= n:
        product *= current
        current += 1
    return product


def exercise_5_count_even_numbers(numbers):
    """Count how many numbers in a list are even."""
    even_count = 0
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
    return even_count


def main():
    print("=== Domain 2: Week 1 Conditional & Loop Exercises ===\n")

    print("Exercise 1 - Number Sign Check:")
    for value in [10, -4, 0]:
        print(" ", exercise_1_number_sign(value))

    print("\nExercise 2 - Find Largest Number:")
    sample_list = [4, 9, 2, 7]
    print(f"  Largest in {sample_list} = {exercise_2_find_largest(sample_list)}")

    print("\nExercise 3 - FizzBuzz (1 to 15):")
    print(" ", ", ".join(exercise_3_fizz_buzz_short(15)))

    print("\nExercise 4 - Factorial (while loop):")
    for n in [0, 5]:
        print(f"  {n}! = {exercise_4_factorial(n)}")

    print("\nExercise 5 - Count Even Numbers:")
    values = [3, 4, 8, 11, 16, 21]
    print(f"  Even numbers in {values} = {exercise_5_count_even_numbers(values)}")


if __name__ == "__main__":
    main()
