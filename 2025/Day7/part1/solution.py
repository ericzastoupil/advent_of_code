def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append([char for char in line.strip()])

    return file_list

def evaluate_row(upper_row, lower_row):
    splits = 0

    for i in range(0, len(lower_row)):
        if lower_row[i] == '.' and (upper_row[i] == '|' or upper_row[i] == 'S') :
            lower_row[i] = '|'
        elif lower_row[i] == '^' and upper_row[i] == '|':
            splits += 1
            lower_row[i - 1] = '|'
            lower_row[i + 1] = '|'

    return [splits, lower_row]


def play_game(file_list):

    total_solution = 0

    for row in range(0, len(file_list[0])):
        output = evaluate_row(file_list[row], file_list[row + 1])
        total_solution += output[0]
        file_list[row + 1] = output[1]
    
    return total_solution

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))