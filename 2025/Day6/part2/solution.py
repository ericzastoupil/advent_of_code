def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append(line)

    return file_list

def evaluate_row(row):
    if row[-1] == '*':
        final = 1
        for elem in row[:-1]:
            final *= int(elem)
    else:
        final = 0
        for elem in row[:-1]:  
            final += int(elem)

    return final

def convert_row_to_ints(row):
    s = ''
    for i in range(0, len(row) - 1):
        if row[i] != ' ':
            s += row[i]
    return int(s)

def evaluate_rows(rows):
    new_row = []
    operator = rows[0][-1]

    for row in rows:
        new_row.append(convert_row_to_ints(row))

    new_row.append(operator)
    return evaluate_row(new_row)


def play_game(file_list):

    total_solution = 0
    rows_to_evaluate = []

    transposed_list = [list(row) for row in zip(*file_list)]

    for row in range(0, len(transposed_list)):
        if transposed_list[row] != [' ' for _ in range(0, len(transposed_list[row]))]:
            rows_to_evaluate.append(transposed_list[row])
        else:
            total_solution += evaluate_rows(rows_to_evaluate)
            rows_to_evaluate = []

    total_solution += evaluate_rows(rows_to_evaluate)
    
    return total_solution

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))