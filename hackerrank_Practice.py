# Read the number of participants
n = int(input("Enter the number of participants: "))

# Read the list of scores and split them into a list of integers
scores = list(map(int, input("Enter the scores separated by spaces: ").split()))

# Find the maximum score
max_score = max(scores)

# Remove all instances of the maximum score from the list
while max_score in scores:
    scores.remove(max_score)

# The runner-up score will be the new maximum score in the modified list
runner_up_score = max(scores)

# Print the runner-up score
print("The runner-up score is:", runner_up_score)

 