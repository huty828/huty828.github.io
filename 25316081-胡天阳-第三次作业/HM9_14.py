"""创建一个列表或元素，其中包含 10 个数和 5 个字母。从这个
列表或元组中随机选择 4 个数或字母，并打印一条消息，指出
只要彩票上是这 4 个数或字母，就中大奖了。"""

from random import sample

number_letter = [1,2,3,4,5,6,7,8,9,'a','b','c','d','e']
print('中奖号码：', sample(number_letter, 4))
print('只要彩票上是这 4 个数或字母，就中大奖了。')