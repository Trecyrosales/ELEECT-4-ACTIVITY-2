def get_score(test_number):
    while True:
        try:
            score = int(input(f"Input score {test_number}: "))
            if 0 <= score <= 100:
                return score
            else:
                print("❌ Invalid! Score must be between 0 and 100.")
        except ValueError:
            print("❌ Invalid input! Please enter an integer number only.")

# Input 5 scores
scores = []
for i in range(1, 6):
    scores.append(get_score(i))

# Compute average
average = sum(scores) / len(scores)

# Determine grade equivalent
if 95 <= average <= 100:
    numerical = 1.0
    percentage = "95-100%"
    remarks = "Very Superior"
    letter = "A"
elif 90 <= average <= 94:
    numerical = 1.25
    percentage = "90-94%"
    remarks = "Superior"
    letter = "A-"
elif 85 <= average <= 89:
    numerical = 1.75
    percentage = "85-89%"
    remarks = "Above Average"
    letter = "B"
elif 80 <= average <= 84:
    numerical = 2.25
    percentage = "80-84%"
    remarks = "Average"
    letter = "B-"
elif 75 <= average <= 79:
    numerical = 2.75
    percentage = "75-79%"
    remarks = "Passing"
    letter = "C"
else:
    numerical = 5.0
    percentage = "Below 75%"
    remarks = "Failure"
    letter = "C-"

print("\n--- RESULT ---")
print(f"Your Average: {average:.2f}")
print(f"Numerical Rating: {numerical}")
print(f"Percentage Equivalent: {percentage}")
print(f"Adjectival Marks: {remarks}")
print(f"Letter Grade: {letter}")
