import argparse

def load_input(file_path:str) -> list[str]:
    with open(file_path, 'r') as f:
        forest = []
        for i, line in enumerate(f.readlines()):
            for j, square in enumerate(line):
                forest.append([square for square in line.strip()])
        return forest

def load_input(file_path:str) -> list[str]:
    with open(file_path, 'r') as f:
        forest = []
        for i, line in enumerate(f.readlines()):
            for j, square in enumerate(line.strip()):
                if square == '#':
                    forest.append(tuple([i,j]))
        return forest

def count_squares(forest:list[tuple]) -> int:
    horizontal = {}
    vertical = {}
    n = 0
    for idx, tree in enumerate(forest):
        horizontal[tree] = [a for a in forest[idx:] if a[0] == tree[0] and a != tree]
        vertical[tree] = [b for b in forest[idx:] if b[1] == tree[1] and b != tree]
    for a in forest:
        for b in horizontal[a]:
            dis = b[1] - a[1]
            c = (a[0] + dis, a[1])
            d = (a[0] + dis, a[1] + dis)
            if c in forest and d in forest:
                n +=1

    return n

def count_rotated_squares(forest:list[tuple]) -> int:
    seen = []
    for idx, a in enumerate(forest):
        for b in forest[idx:]:
            if a == b:
                pass
            else:
                ver_dis = b[0] - a[0]
                hor_dis = b[1] - a[1]
                c = (b[0] + hor_dis, b[1] - ver_dis)
                d = (c[0] - ver_dis, c[1] - hor_dis)
                if c in forest and d in forest and sorted([a,b,c,d]) not in seen:
                    seen.append(sorted([a,b,c,d]))

    return len(seen)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Find squares in forest')
    parser.add_argument('-i', '--input', type=str, required=True, help='Path to the input files containing forest layout.')
    args = parser.parse_args()

    forest = load_input(args.input) 
    print(f"There are {count_squares(forest)} square layouts in the forest.")
    print(f"There are {count_rotated_squares(forest)} rotated square layouts in the forest.")