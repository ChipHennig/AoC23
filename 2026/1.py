data = open("input.txt", "r")

def part1(content):
    id_count = {}
    
    for line in content:
        id = int(line)
        if id in id_count:
            id_count[id] += 1
        else:
            id_count[id] = 1

    sorted_ids = []
    for id, count in id_count.items():
        if len(sorted_ids) >= 1 and count > id_count[sorted_ids[0]]:
            sorted_ids.insert(0, id)
        elif len(sorted_ids) >= 2 and count <= id_count[sorted_ids[0]] and count > id_count[sorted_ids[1]]:
            sorted_ids.insert(1, id)
        elif len(sorted_ids) >= 3 and count <= id_count[sorted_ids[1]] and count > id_count[sorted_ids[2]]:
            sorted_ids.insert(2, id)
        elif len(sorted_ids) < 3:
            sorted_ids.append(id)

    print(sorted_ids[0] * sorted_ids[1] * sorted_ids[2])

def part2(content):
    id_count = {}
        
    for line in content:
        id = int(line)
        if id in id_count:
            id_count[id] += 1
        else:
            id_count[id] = 1

    sorted_ids = []
    for id, count in id_count.items():
        if len(sorted_ids) >= 1 and count < id_count[sorted_ids[0]]:
            sorted_ids.insert(0, id)
        elif len(sorted_ids) >= 2 and count >= id_count[sorted_ids[0]] and count < id_count[sorted_ids[1]]:
            sorted_ids.insert(1, id)
        elif len(sorted_ids) >= 3 and count >= id_count[sorted_ids[1]] and count < id_count[sorted_ids[2]]:
            sorted_ids.insert(2, id)
        elif len(sorted_ids) < 3:
            sorted_ids.append(id)

    print(sorted_ids[0] * sorted_ids[1] * sorted_ids[2])


with open("input.txt", "r") as f:
    content = f.readlines()

    part2(content)

    



