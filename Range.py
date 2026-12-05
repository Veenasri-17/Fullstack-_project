# 5 table
# n=5
# for i in range(1,11):
#     print(n*i)

#Code For tables
# n=int(input("enter a number:"))
# for i in range(1,11):
#     print(n, 'x', i, '=', n*i)


# for i in range(3, 11, 3):
#     print(i)
    
# n=int(input("enter a number:"))
# total=0
# for i in range(1, n+1):
#     total=total+i
# print("sum=", total)


# for i in range(15, 6, -1):
#     print(i)



# start=int(input("enter strating number:"))
# end=int(input("enter ending number:"))
# total=0
# for i in range(start, end+1):
#     total=total+i

# print("sum=", total)


# for i in range(5):
#     for k in range(5-i):
#         print(' ', end='')
#     for j in range(i):
#         print('*', end=" ")
#     print()


# rows=5
# for i in range(1, rows+1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

# rows=5
# for i in range(rows, 0,-1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()


# n=5
# for i in range(n):
#     for j in range(n):
#         print('*', end=" ")
#     print()



# a="kavya"
# b="meghana"
# c=a+(b)
# print(c)

# data="hello python"
# print(data[6])
# print(data[-3])
# print(data[0:5])
# print(data[0::3])
# print(data[-1::-1])  //reverse of a whole string   
# print(data[1::2])     //odd index elements
# print(data[-1:-7:-1])   //reverse of python
# print(data[-8:-13:-1])     //reverse of hello
# print(data[-8::-1])
# print(data[0::3])
# print(data[-3::-3])
# print(data[0::5])


# data= "hello10"
# name=data.split("  ")
# print(name)
# print(data.find("c"))
# print(data.count("n"))
# print(data.startswith("vee"))
# print(data.endswith("na"))
# print(data.isalpha())
# print(data.is_integer())
# print(data.isalnum())

# data="he123llo p2y5t78h3on"
# for i in data:
#     if i.isalpha() or i.isspace():
#         print(i, end="")
#     else:
#         pass


data="he123llo p2y5t78h3on"
for i in data:
    if i.isdigit():
        print(i, end="")
    else:
        pass




        
