import os


def solve_part2(input_data):
    # The dial has numbers 0 through 99 (100 total positions)
    # Start pointing at 50
    current_position = 50
    zero_hits = 0

    lines = input_data.strip().split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        direction = line[0]
        try:
            amount = int(line[1:])
        except ValueError:
            continue  # Skip invalid lines

        if direction == 'R':
            # Moving Right (increasing numbers).
            # We hit 0 every time we cross a multiple of 100 (100, 200, 300...).
            # We want to find how many multiples of 100 exist in the range:
            # (current_position + 1) to (current_position + amount)

            # Mathematical formula for multiples of N in [A, B]:
            # count = floor(B / N) - floor((A - 1) / N)

            start_check = current_position + 1
            end_check = current_position + amount

            hits = (end_check // 100) - ((start_check - 1) // 100)
            zero_hits += hits

            # Update position
            current_position = (current_position + amount) % 100

        elif direction == 'L':
            # Moving Left (decreasing numbers).
            # We hit 0 every time we cross a multiple of 100 going down (0, -100, -200...).
            # We want to find how many multiples of 100 exist in the range:
            # (current_position - amount) to (current_position - 1)

            start_check = current_position - amount
            end_check = current_position - 1

            hits = (end_check // 100) - ((start_check - 1) // 100)
            zero_hits += hits

            # Update position
            current_position = (current_position - amount) % 100

    return zero_hits


# --- Main execution ---
if __name__ == "__main__":
    file_path = os.path.join('../../data', 'day1.txt')

    try:
        with open(file_path, 'r') as f:
            real_input = f.read()

            # Solve Part 2
            result = solve_part2(real_input)
            print(f"Part 2 Password: {result}")

    except FileNotFoundError:
        print(f"Error: Could not find the file at '{file_path}'")
        print("Please ensure you have a folder named 'data' and a file named 'data1.txt' inside it.")