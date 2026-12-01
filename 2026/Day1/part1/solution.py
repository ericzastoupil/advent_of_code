def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append(int(line.split("\n")[0]))

    return file_list

def play_game(file_list):
    counts = {}
    three_highest = [0, 0, 0]

    for id in file_list:
        counts[id] = counts.get(id, 0) + 1

    print("Counts: ", counts)

    three_highest = sorted(counts, key=counts.get, reverse=True)[:3]

    print("Three highest: ", three_highest)

    result = 1
    for num in three_highest:
        result *= num
    return result        

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))