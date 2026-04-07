list=[1,4,7,6,8,4,3,2]
print("Original list:",list)
count=0
for i in list:
    count+=i
avg=count/len(list)
print("Sum:",count)
print("Average",avg)
list.sort()
print("The smallest number in the list is:",list[0])
print("The largest number in the list is:",list[-1])
print("The number 4 has occured",list.count(4),"times")