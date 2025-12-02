import os


def solve_safe_password(input_data):
    # The dial has 100 nums
    MOD = 100

    current_position = 50

    zero_count = 0

    lines = input_data.strip().split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # L or R)
        direction = line[0]
        try:
            amount = int(line[1:])
        except ValueError:
            continue

        # L = toward lower numbers (Sub)
        # R = toward higher numbers (Add)
        if direction == 'L':
            current_position = (current_position - amount) % MOD
        elif direction == 'R':
            current_position = (current_position + amount) % MOD

        if current_position == 0:
            zero_count += 1

    return zero_count


if __name__ == "__main__":
    file_path = os.path.join('../../data', 'day1.txt')

    try:
        with open(file_path, 'r') as f:
            real_input = f.read()
            result = solve_safe_password(real_input)
            print(result)

    except FileNotFoundError:
        print("Could not find the file at")
