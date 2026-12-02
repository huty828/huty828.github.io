"""练习9.3：用户创建一个名为User 的类，其中包含属性
first_name和last_name，还有用户简介中通常会有的其他
几个属性。在类User 中定义一个名为describe_user() 的
方法，用于打印用户信息摘要。再定义一个名为greet_user()
的方法，用于向用户发出个性化的问候。"""

class User:
    def __init__(self, first_name, last_name,age, address):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.address = address

    def describe_user(self):
        print(f'用户{self.first_name} {self.last_name}, 今年{self.age}岁, 来自{self.address}。')

    def greet_user(self):
        print(f'你好，{self.first_name} {self.last_name}!')

user1 = User('Sheldon','Cooper',30, 'Texas')
user2 = User('Leonard','Hofstadter','31','New Jersey')

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()