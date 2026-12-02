class Privileges:
    def __init__(self):
        self.privileges = [ "can add post", "can delete post", "can ban user" ]

    def show_privileges ( self ):
        print('privileges: ')
        for privilege in self.privileges:
            print( privilege )

class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self):
        print(f'用户名称：{self.first_name} {self.last_name}')

class Admin(User):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.privileges = Privileges()

admin = Admin("Hua", "Li")
admin.describe_user()
admin.privileges.show_privileges()
