my_list = [1,2,3,4]
print(my_list)
my_list4 = ['1','70','21','100']
y = my_list.sort()
print(my_list4)
print(y) #sort() returns none and made changes to original list

my_list3 = ['cats','SHEEP','DOGS','dogs','horses']
print(sorted(my_list3))

print(sorted(my_list3, reverse=True))
print(my_list3)

print('{}'.format(my_list3.sort()))

#sort by lowercase
sorted(my_list3)