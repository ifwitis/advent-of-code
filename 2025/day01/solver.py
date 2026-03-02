import sys

def solve(input_file):
    pos = 50
    count = 0
    with open(input_file, "r") as f:
        for line in f:
            direction = line[0]
            strength = int(line[1:])
            match direction:
                case "L":
                    pos = (pos - strength) % 100
                case "R":
                    pos = (pos + strength) % 100
            print(f"The dial is pointed {line} to point at {pos}")
            if pos == 0:
                count += 1
    return count

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python solver.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    print(f"The password is: {solve(input_file)}")
