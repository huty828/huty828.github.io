"""练习9.5：尝试登录次数在为练习9.3 编写的User 类中，
添加一个名为login_attempts的属性。编写一个名为
increment_login_attempts() 的方法，用来将属性
login_attempts的值加1。再编写一个名为
reset_login_attempts() 的方法，用来将属性
login_attempts的值重置为0。

根据User 类创建一个实例，再调用
increment_login_attempts() 方法多次。打印属性
login_attempts的值，确认它正确地递增了。然后，调用方法
reset_login_attempts()，并再次打印属性login_attempts
的值，确认它被重置为0。"""

class User:
    def __init__(self, first_name, last_name,age, address):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.address = address
        self.login_attempts = 0

    def describe_user(self):
        print(f'用户{self.first_name} {self.last_name}, 今年{self.age}岁, 来自{self.address}。')

    def greet_user(self):
        print(f'你好，{self.first_name} {self.last_name}!')

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0

user = User('Sheldon','Cooper',30, 'Texas')
user.increment_login_attempts()
print(f'当前登录次数为{user.login_attempts}')
user.increment_login_attempts()
print(f'当前登录次数为{user.login_attempts}')
user.increment_login_attempts()
print(f'当前登录次数为{user.login_attempts}')
user.reset_login_attempts()
print('登录次数已重置')
print(f'当前登录次数为{user.login_attempts}')
