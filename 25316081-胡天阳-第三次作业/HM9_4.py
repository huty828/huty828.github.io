"""在练习9.1 的Restaurant 上继续加:
01 添加number_served 属性，默认值0
02 打印初始人数
03 添加set_number_served() 设置人数
04 添加increment_number_served() 让人数递增
05 调用两个方法并分别打印"""

class Restaurant :

    def __init__ ( self , restaurant_name , cuisine_type ) :
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant ( self ) :
        print ( f"{self.restaurant_name} 是一家{self.cuisine_type}餐馆。" )

    def open_restaurant ( self ) :
        print ( f"{self.restaurant_name} 正在营业。" )

    def set_number_served ( self, number ) :
        self.number_served = number

    def increment_number_served ( self, add ) :
        self.number_served += add
        print(f'就餐人数增加{add}人')

restaurant = Restaurant ( '江南小馆' , '江浙菜' )
restaurant.set_number_served(10)
print(f'当前就餐人数为{restaurant.number_served}人')
restaurant.increment_number_served(5)
print(f'当前就餐人数为{restaurant.number_served}人')
