def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append(line.split("\n")[0])

    return file_list

def find_distance(instructions):
    pattern = 'roygbv'
    pos = 0
    
    for i in instructions:
        if pattern[pos] == i:
            pattern += 'roygbv'
            pos += len('roygbv')
            continue
        while pattern[pos] != i:
            if pos >= len(pattern) - 1:
                pattern += 'roygbv'
            pos += 1

    return pos

def play_game(file_list):
    instructions = file_list[0]

    return find_distance(instructions)

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))