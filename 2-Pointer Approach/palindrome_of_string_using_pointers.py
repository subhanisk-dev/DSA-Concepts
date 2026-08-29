text=input("Enter string: ")
left=0
right=len(text)-1
while left<right:
    if text[left]!=text[right]:
        print(text,"is not palindrome")
        break
    left+=1
    right-=1
else:
    print(text,"is palindrome")
