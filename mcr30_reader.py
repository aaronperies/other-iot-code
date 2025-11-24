with open("mcr30_data.bin", "rb") as f:
    data = f.read()
    print(data[:100])