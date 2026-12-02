"""可以使用一个循环来理解中前述彩票大奖有多难。为此，创建一
个名为 my_ticket 的列表或元组，再编写一个循环，不断地随
机选择数或字母，直到中大奖为止。请打印一条消息，报告执行
多少次循环才中了大奖。"""

from random import sample

number_letter = [1,2,3,4,5,6,7,8,9,'a','b','c','d','e']

win = sample(number_letter, 4)

try_times = 0
while True:
    my_ticket = sample(number_letter, 4)
    try_times += 1
    if set(my_ticket) == set(win):
        break

print(f'执行了{try_times}次循环才中了大奖。')

