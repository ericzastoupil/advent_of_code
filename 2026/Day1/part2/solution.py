def get_input(file_name):
    file_list = []
    with(open(file_name, 'r')) as file:
        for line in file:
            file_list.append(int(line.split("\n")[0]))

    return file_list

def play_game(file_list):
    counts = {}

    for id in file_list:
        counts[id] = counts.get(id, 0) + 1

    result = 1
    for num in sorted(counts, key=counts.get, reverse=False)[:3]:
        result *= num
    return result        

if __name__ == "__main__":
    print("Solution: ", play_game(get_input("input.txt")))