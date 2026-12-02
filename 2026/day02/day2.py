import argparse

def load_input(file_path: str) -> str:
    with open(file_path, 'r') as f:
        return f.readlines()[0]

def path_length(instructions: str, pattern: str = 'roygbv') -> int:
    steps = 0
    start = pattern[0]
    for i in instructions:
        split = pattern.split(start)
        view = split[1] + split[0] + start
        steps += view.index(i) + 1
        start = i

    return steps

def longest_distance(instructions: str, pattern: str = 'roygbv') -> int:
    rearrange = ''
    pattern_length = len(pattern)
    for i in range(pattern_length):
        if i == 0:
            color = pattern[i]
        else:
            split = pattern.split(color)
            view = split[1] + split[0]
            idx = -1
            count = 0
            while count == 0:
                if -idx > len(view):
                    return path_length(rearrange)
                count = instructions.count(view[idx])
                idx += -1
            color = view[idx+1]
        rearrange += color * instructions.count(color)
        instructions = instructions.replace(color, '')
    return path_length(rearrange)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Multiply most and least IDs')
    parser.add_argument('-i', '--input', type=str, required=True, help='Path to the input files containing IDs.')
    parser.add_argument('-n', '--pattern', type=str, default='roygbv', help='Number of most and least common numbers to consider.')
    args = parser.parse_args()

    instructions = load_input(args.input)

    print(f'Without reorganization, the path length of the robot is {path_length(instructions, args.pattern)}')
    print(f'After reorganization, the longest path is {longest_distance(instructions, args.pattern)}')