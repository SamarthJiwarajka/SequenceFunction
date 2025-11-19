sequence = input("Enter a sequence of numbers separated by commas or spaces: ")

cleaned_sequence = sequence.replace(',', ' ').split()
number_list = [int(x) for x in cleaned_sequence]
sequence = set(number_list)

max_value = max(sequence)
min_value = min(sequence)

expected_length = max_value - min_value + 1
actual_length = len(sequence)

print("Number of Missing Values = ", expected_length - actual_length)