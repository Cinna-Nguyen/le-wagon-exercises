# Start with some pseudo-code!
# for i in range 0 - 100
#     if i is divisible by 3 and by 5
#         print 'fizzbuzz'
#     else if i is divisible by 3
#         print 'fizz'
#     else if i is divisble by 5
#         print 'buzz'
#     else
#         print i

#actual code
for n in range(1, 100 +1):
    if n % 3 == 0 and n % 5 == 0:
        print("fizzbuzz")
    elif n % 3 == 0:
        print("fizz")
    elif n % 5 == 0:
        print("buzz")
    else:
        print(n)