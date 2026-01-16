word = input('Enter a word: ')
vow_cnt = 0
vow = "aeiouAEIOU"

for char in word:
    if char in vow:
        vow_cnt += 1

print("Number of vowels:", vow_cnt)

    
