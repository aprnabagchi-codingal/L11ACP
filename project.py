# Prompt the user for input
user_input = input("Enter a number: ")

# Strip the negative sign if the user enters a negative number
clean_input = user_input.lstrip('-')

# Calculate and display the total digits
total_digits = len(clean_input)
print(f"Total digits: {total_digits}")