import argparse

def load_input(file_path:str) -> list[int]:
    with open(file_path, 'r') as f:
        return [int(line.strip()) for line in f.readlines()]

def count_numbers(numbers: list[int]) -> list[tuple]:
    number_count = {}
    for number in numbers:
        if number not in number_count.keys():
            number_count[number] = 1
        else:
            number_count[number] += 1
    sort_count = sorted([i[::-1] for i in number_count.items()])
    return sort_count

def multiply_n_most_common(sort_count: list[tuple], n: int = 3) -> int:
    multiple = 1
    for i in sort_count[-n:]:
        multiple *= i[1]
    return multiple

def multiply_n_least_common(sort_count: list[tuple], n: int = 3) -> int:
    multiple = 1
    for i in sort_count[:n]:
        multiple *= i[1]
    return multiple

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Multiply most and least IDs')
    parser.add_argument('-i', '--input', type=str, required=True, help='Path to the input files containing IDs.')
    parser.add_argument('-n', '--number', type=int, default=3, help='Number of most and least common numbers to consider.')
    args = parser.parse_args()

    n = args.number
    numbers = load_input(args.input)
    sort_count = count_numbers(numbers)
    most_product = multiply_n_most_common(sort_count)
    least_product = multiply_n_least_common(sort_count)

    print(f'Multiplication of {n} most common IDs is {most_product}')
    print(f'Multiplication of {n} least common IDs is {least_product}')
