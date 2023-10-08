def decode_input(line):
    elf1, elf2 = line.split(",")
    return [int(item) for item in elf1.split("-") + elf2.split("-")]
