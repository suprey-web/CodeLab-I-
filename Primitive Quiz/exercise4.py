# Dictionary mapping countries to capitals
quiz = {"France": "Paris", "Germany": "Berlin", "Italy": "Rome", "Spain": "Madrid", "UK": "London"}

# Iterate through dictionary to prompt user
for country, capital in quiz.items():
    # Request answer and check case-insensitive match
    answer = input(f"What is the capital of {country}? ")
    if answer.lower() == capital.lower():
        print("Correct!")
    else:
        print(f"Wrong! The answer is {capital}")