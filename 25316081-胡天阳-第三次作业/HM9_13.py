"""创建一个 Die 类，它包含一个名为 sides 的属性，该属性的
默认值为 6。编写一个名为 roll_die() 的方法，它打印位于
1 和骰子面数之间的随机数。创建一个 6 面的骰子并掷 10 次。

创建一个 10 面的骰子和一个 20 面的骰子，再分别掷 10 次。
"""

from random import randint

class Die:
    def __init__( self, sides ):
        self.sides = sides

    def roll_die( self ):
        print(f'摇出的数为：{randint(1, self.sides)}')

die6 = Die(6)
print(f'当前是面数为6的骰子')
for i in range(10):
    die6.roll_die()

print()

die10 = Die(10)
print(f'当前是面数为10的骰子')
for i in range(10):
    die10.roll_die()

print()

die20 = Die(20)
print(f'当前是面数为20的骰子')
for i in range(10):
    die20.roll_die()

