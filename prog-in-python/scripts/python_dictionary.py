# my_d = {1: 'True', 'Name': 'Abbas', 1: 'Not a test'}
my_d = {1: 'True', 'Name': 'Abbas'}

# del my_d[1]

# my_d[2] = 'Test 2'
# my_d[1] = 'Not a test!'

# print(type(my_d))
# print(my_d)

# for x in my_d:
#   print(x)

for key, value in my_d.items():
  print(str(key) + " : " + value)

# print(my_d[1])
# print(my_d['Name'])
