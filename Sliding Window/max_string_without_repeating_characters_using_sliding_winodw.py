#Sliding window with variable length slide
#Find the longest substring without repeating characters

s=input("Enter the string: ")
left=0
seen=set()
max_len=0
for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left+=1
    seen.add(s[right])
    max_len=max(max_len,right-left+1)
print(max_len)
