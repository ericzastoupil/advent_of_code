def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append([char for char in line.strip()])

    return file_list

def evaluate_list(file_list):

    for row in range(len(file_list)-2, -1, -1):
        for col in range(0, len(file_list[row])):
            if file_list[row][col] == '.':
                file_list[row][col] = file_list[row + 1][col]
            if file_list[row][col - 1] == '^':
                file_list[row - 1][col - 1] = file_list[row][col - 2] + file_list[row][col]

    return file_list

def play_game(file_list):

    file_list[-1] = [1 for _ in range(0, len(file_list[-1]))]

    evaluate_list(file_list)
    
    return file_list[1][file_list[0].index('S')]

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))
    #print("Solution: ", play_game(get_input("test_input.txt")))