def navigate_drone(starting_coordinate, instructions):

    x, y, z = starting_coordinate
    total_movement = 0
    # battery=1000

# Process each instruction
    for instruction in instructions:
        distance = int(instruction[:-1])  # Extract the distance part of the instruction
        direction = instruction[-1]  # Extract the direction part of the instruction

    # Update coordinates based on direction
        if direction == 'N':
            y += distance
        elif direction == 'S':
            y -= distance
        elif direction == 'E':
            x += distance
        elif direction == 'W':
            x -= distance
        elif direction == 'U':
            z += distance
        elif direction == 'D':
            z -= distance

    # Update total movement
        total_movement += abs(distance)

    # Stop if total movement reaches 1000
        if total_movement >= 1000:
            break

    return [x, y, z]

if __name__ == '__main__':
    starting_coordinate = [0, 0, 0]
    instructions = ['400N', '500U','300E']
    print(navigate_drone(starting_coordinate, instructions))
