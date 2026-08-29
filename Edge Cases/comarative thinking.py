#String lengths maximum : printing an maximum string length in array

n=int(input("Enter the number of words: "))
if n<=0:
    print("The array is empty. No maximum string length.")
else:
    words=[]
    for _ in range(n):
        word=input("Enter string : ")
        if word=="":
            print("Invalid Input. Empty word is not accepetable.....")
            exit() 
#break keyword can be used to break the loop but it will not terminate the program.
#So, exit() is used to terminate the program.
        words.append(word)

    longest=words[0]
    for word in words:
        if len(word)>=len(longest):
            longest=word

print("The maximum string length is:", longest)