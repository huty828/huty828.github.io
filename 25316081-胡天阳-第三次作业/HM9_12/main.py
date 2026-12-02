from HM9_12.admin import Admin

admin = Admin("Hua", "Li")
print(f'管理员名称：{admin.first_name} {admin.last_name}')
admin.privileges.show_privileges()