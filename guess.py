import random

range1 = int(input('Please input min limit: '))
range2 = int(input('Please input max limit: '))
answer = random.randint(range1, range2)
count = 0

while True:
    num = int(input('Please Input a Number: '))
    count += 1
    if num == answer:
        print('You got the answer.\nThe answer is %s\nIt\'s %s times' %
              (answer, count))
        break
    elif num - answer > 0:
        print('%s is greater than the answer.\nIt\'s %s times' % (num, count))
    elif num - answer < 0:
        print('%s is less than the answer.\nIt\'s %s times' % (num, count))
    else:
        print('Something Wrong.\nPlease input a number again.')
