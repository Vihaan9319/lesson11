total = 4
orginal = total
print("You have ",total, "chores to finish today")
count = 0
chore_number = 1
while chore_number <= total:
    if chore_number == 1:
        next_chore = "Make Your Bed"
    elif chore_number == 2:
        next_chore = "Feed Your Pet"
    elif chore_number == 3:
        next_chore = "Take Out The Trash"
    else:
        next_chore = "Wash The Dishes"
    answer = input(f"Have you finished: {next_chore} (yes,no)")
    if answer == "yes":
        chore_number += 1
        count += 1
        print("Great job, chore completed")
    elif answer == "no":
        print("Okay, finish it and check again")
    else:
        print("INVALID CHOICE")
    d = total - count
    print("You have", d, "chores remaining")
print("==========ALL CHORES COMPLETED==========")
print("Great job completing all your chores")
print("Now lets safely take a peek into an infinite loop")
test = 0
satisfy = 0
while test == 0:
    print("This condition never changes, so it will run forever!")
    satisfy += 1
    if satisfy == 3:
        print("Stopping on purpose to avoid crash")
        break
print("==========CHECKLIST SUMMARY==========")
print("Chores assigned today: ",total)
print("Completed chores today: ",count)
print("Chores remaining today: ",d)
print("======================================")
