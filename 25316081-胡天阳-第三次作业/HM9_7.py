"""练习9.7：管理员是一种特殊的用户。编写一个名为 Admin 的类，让它继承
你为练习 9.3 或练习 9.5 完成编写的 User 类。添加一个名为
privileges 的属性，用来存储一个由字符串（如 "can add 
post"、"can delete post"、"can ban user" 等）组成的列
表。编写一个名为 show_privileges() 的方法，显示管理员的
权限。创建一个 Admin 实例，并调用这个方法。"""

class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self):
        print(f'用户名称：{self.first_name} {self.last_name}')

class Admin(User):
    def __init__(self, first_name, last_name):
        super( ).__init__ ( first_name, last_name )
        self.privileges = [ "can add post", "can delete post", "can ban user" ]

    def show_privileges ( self ):
        print("privileges: ")
        for privilege in self.privileges:
            print( privilege )

admin = Admin('Hua', 'Li')
admin.describe_user()
admin.show_privileges()