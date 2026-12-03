# Ruth Rodriguez
# December 1, 2026
# P4HW1
# Use loop to collect each score. Also after displaying the average score, the program displays a letter grade.

'''Ask the user for the number of scores to enter.
Create a loop to collect the scores and store them in a list.
Evaluate whether each score is valid (between 0 and 100); if not, ask the user to re-enter it.
'''

# 1. Ask user to enter the number of scores
num = int(input("How many scores do you want to enter? "))
print()

scores = []

# 2. Collect scores using loop and validate each score
for score in range(1, num + 1):
    score = float(input(f"Enter score #{score}: "))

    # Check if the score is valid (between 0 and 100)
    while score < 0 or score > 100:
        print()
        print("INVALID Score entered!!!!")
        print("Score should be between 0 and 100")
        score = float(input(f"Enter score #{score} again: "))

    scores.append(score)

# 4. Find the lowest score and remove it to make the modified list
lowest_score = min(scores)
# I had to use google to figure this part out because I was having trouble understanding how to drop the lowest score from the list. 
modified_list = scores.copy()
modified_list.remove(lowest_score)

# 5. Calculate the average using len(modified_list)
average = sum(modified_list) / len(modified_list)

if average >= 90:
    letter_grade = "A"
elif average >= 80:
    letter_grade = "B"
elif average >= 70:
    letter_grade = "C"
elif average >= 60:
    letter_grade = "D"
else:
    letter_grade = "F"

print()
print()
print("--------------Results-----------")
print("Lowest Score  :", lowest_score)
print("Modified List :", modified_list)
print(f"Scores Average: {average:.2f}")
print("Grade         :", letter_grade)
print("----------------------------------")

# I used google and the following video to help me understand the append funstion https://www.youtube.com/watch?v=1632tzJlez8 

