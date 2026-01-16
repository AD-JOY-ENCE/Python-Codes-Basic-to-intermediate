secrect_word= "Tiger"
guess=""
guess_count=0
guess_limit=3
out_of_guess =False
while secrect_word!=guess and not out_of_guess :
    if guess_count<guess_limit :
     print(f"\nTry {guess_count+1}")
     guess=input("Enter your guesses = ")
     guess_count+=1
    else:
       out_of_guess=True

if out_of_guess:
   print("You lose, Out of limit")
else:
   print("You Won!!")



