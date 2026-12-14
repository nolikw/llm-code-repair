def maximum(numbers: list[int]) -> int:
    result = numbers[0]

    for number in numbers:
        if number > result:
            result = number

    return result
