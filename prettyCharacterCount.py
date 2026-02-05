```python
# Import the pprint module for pretty printing the dictionary
import pprint

# Define a string message
message = 'It was a bright cold day in April, and the clocks were striking thirteen.'

# Initialize an empty dictionary to store character counts
count = {}

# Iterate over each character in the message
for character in message:
    # Use setdefault to set the count of the character to 0 if it's not already in the dictionary
    count.setdefault(character, 0)
    
    # Increment the count of the character by 1
    count[character] = count[character] + 1

# Pretty print the dictionary containing character counts
pprint.pprint(count)
```