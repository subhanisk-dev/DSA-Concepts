#Insert At Begin
#using insert() method

'''arr=list(map(int,input("Enter Numbers: ").split()))
x=int(input("Enter Insert element: "))
print("Before Insert: ",arr)
arr.insert(0,x)
print("After Insert: ",arr)'''

#using travesaral()

n=int(input("Enter number: "))
arr=list(map(int,input("Enter Numbers: ").split()))
x=int(input("Enter Insert Element: "))
print(arr)
arr.append(0)
for i in range(len(arr)-1,0,-1):
    arr[i]=arr[i-1]
arr[0]=x
print(arr)
