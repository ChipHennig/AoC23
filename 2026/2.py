data = open("input.txt", "r")

def part1(content):
    color_dict = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    distance = 0
    pos = 0

    for color in content:
        next_pos = color_dict[color]
        diff = next_pos - pos
        if diff <= 0:
            distance += (6 + diff)
        else:
            distance += diff
        pos = next_pos

    print(distance)


def part2(content):
    color_list = ['r', 'o', 'y', 'g', 'b', 'v']
    color_count = {}

    for color in content:
        if color in color_count:
            color_count[color] += 1
        else:
            color_count[color] = 1

    distance = 0
    pos = 0
    colors_counted = 0

    while colors_counted < len(color_count.keys()):
        color = color_list[pos]
        if color in color_count and color_count[color] > 0:
            distance += (6 * color_count[color])
            color_count[color] = 0
            colors_counted += 1
        else:
            next_found = False
            i = 1
            while not next_found:
                next_pos = pos - i
                if next_pos < 0:
                    next_pos = 6 + next_pos
                next_color = color_list[next_pos]
                if next_color in color_count and color_count[next_color] > 0:
                    diff = next_pos - pos
                    if diff <= 0:
                        distance += (6 + diff)
                    else:
                        distance += diff
                    pos = next_pos
                    color_count[next_color] -= 1
                    next_found = True
                elif pos == next_pos:
                    next_found = True
                    color_count[color] = 0
                    colors_counted += 1
                else:
                    i += 1
    
    print(distance)


with open("input.txt", "r") as f:
    content = f.readlines()

    part2(content[0])

    



