"""练习9.2：三家餐馆根据为练习9.1 编写的类创建三个实例，
并对每个实例调用describe_restaurant() 方法。"""

class Restaurant :

    def __init__ ( self , restaurant_name , cuisine_type ) :
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant ( self ) :
        print ( f"{self.restaurant_name} 是一家{self.cuisine_type}餐馆。" )

    def open_restaurant ( self ) :
        print ( f"{self.restaurant_name} 正在营业。" )

restaurant1 = Restaurant ( '江南小馆' , '江浙菜' )

restaurant2 = Restaurant ( '文通冰室' , '粤式点心' )

restaurant3 = Restaurant ( '费大厨' , '湖南菜' )

for restaurant in (restaurant1 , restaurant2 , restaurant3) :
    restaurant.describe_restaurant ( )

