import statistics


# Function 1: Calculate the sum
def calculate_sum(numbers):
    return sum(numbers)


# Function 2: Calculate the mean (average)
def calculate_mean(numbers):
    return statistics.mean(numbers)


# Function 3: Calculate the median and mode
def calculate_median_mode(numbers):
    median = statistics.median(numbers)
    mode = statistics.multimode(numbers)

    return median, mode


# Main program
numbers = [10, 20, 30, 40, 50, 20]

print("Numbers:", numbers)

print("Sum:", calculate_sum(numbers))

print("Mean:", calculate_mean(numbers))

median, mode = calculate_median_mode(numbers)

print("Median:", median)
print("Mode:", mode)