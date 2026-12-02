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

def make_long_instructions(instructions):
    long_pattern = 'rvbgyo'
    long_instructions = ''
    char_counts = {}
    for c in instructions:
        char_counts[c] = char_counts.get(c, 0) + 1

    for i in long_pattern:
        if i in char_counts:
            long_instructions += (i * char_counts[i])

    return long_instructions

def play_game(file_list):
    instructions = file_list[0]
    long_instructions = make_long_instructions(instructions)

    return find_distance(long_instructions)

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))