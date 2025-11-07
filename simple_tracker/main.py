def read_file(path):
    with open(path, "r") as f:
        interval = f.read()
    interval = interval.split("=")[-1]
    return float(interval)

if __name__ == "__main__":
    path = "config/config.txt"
    interval = read_file(path)
    print(interval)
