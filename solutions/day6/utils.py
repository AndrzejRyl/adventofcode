def find_distinct_packet(input, size):
    window = [*input[:size]]
    if len(set(window)) == size:
        return size

    for i in range(size, len(input)):
        window.pop(0)
        window.append(input[i])
        if len(set(window)) == len(window):
            return i + 1

    return len(input) + 1
