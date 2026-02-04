# Python Data Structures Lab

# This file contains practice exercises using:
# - lists
# - tuples
# - dictionaries
# - loops
# - indexing and slicing

# Each exercise is written to be easy to read
# and understand for beginners.


# Exercise 0: Example

# Create a list and print each item using a loop.

def example_list_function():
    # Create a list with three elements
    example_list = ['element1', 'element2', 'element3']

    # Loop through the list and print each element
    for element in example_list:
        print(element)


# Call the function
example_list_function()


# Exercise 1: List and Indexing

# Create a list of students.
# Get the second student and the last student.

def manage_students():
    # Create a list of student names
    students = ['Ashley', 'Troy', 'Stephanie']

    # Lists start counting at index 0
    # Index 1 = second item in the list
    first_student = students[1]

    # Index -1 always gives the last item
    last_student = students[-1]

    # Return both values as a tuple
    return first_student, last_student


# Print the result
print('Exercise 1:', manage_students())


# Exercise 2: Loop and String Concatenation

# Combine foods into a single string using a loop.

def combine_foods():
    # Create a tuple of foods
    foods = ('Pizza', 'Tacos', 'Pasta')

    # Start with an empty string
    meal = ''

    # Loop through each food in the tuple
    for food in foods:
        # Add the food and a space to the string
        meal = meal + food + ' '

    # Remove the extra space at the end
    return meal.strip()


# Print the result
print('Exercise 2:', combine_foods())


# Exercise 3: Slicing Tuples

# Get the last two foods from the tuple.

def slice_foods():
    # Create the foods tuple
    foods = ('Pizza', 'Tacos', 'Pasta')

    # Use slicing to get the last two items
    last_two_foods = foods[-2:]

    # Return the new tuple
    return last_two_foods


# Print the result
print('Exercise 3:', slice_foods())


# Exercise 4: Dictionaries and String Formatting

# Store hometown information in a dictionary
# and use it to create a sentence.

def hometown_info():
    # Create a dictionary with hometown details
    home_town = {
        'city': 'Baltimore',
        'state': 'MD',
        'population': 585708
    }

    # Build a message using the dictionary values
    home_town_message = (
        'I was born in ' + home_town['city'] + ', ' +
        home_town['state'] + ' - population of ' +
        str(home_town['population'])
    )

    # Return the message
    return home_town_message


# Print the result
print('Exercise 4:', hometown_info())


# Exercise 5: Iterating Over Dictionary Items

# Loop through dictionary key/value pairs
# and store formatted strings in a list.

def list_home_town_items():
    # Recreate the dictionary
    home_town = {
        'city': 'Baltimore',
        'state': 'MD',
        'population': 585708
    }

    # Create an empty list
    home_town_items = []

    # Loop through each key and value in the dictionary
    for key, value in home_town.items():
        # Format the string and add it to the list
        item = key + ' = ' + str(value)
        home_town_items.append(item)

    # Return the list
    return home_town_items


# Print the result
print('Exercise 5:', list_home_town_items())
