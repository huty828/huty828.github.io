"""练习9.6：冰激凌小店是一种特殊的餐馆。编写一个名为 IceCreamStand
的类，让它继承你为练习 9.1 或练习 9.4 编写的 Restaurant
类。这两个版本的 Restaurant 类都可以，挑选你更喜欢的那个
即可。添加一个名为 flavors 的属性，用于存储一个由各种口味
的冰激凌组成的列表。编写一个显示这些冰激凌口味的方法。创建
一个 IceCreamStand 实例，并调用这个方法。"""

class Restaurant :

    def __init__ ( self , restaurant_name , cuisine_type ) :
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant ( self ) :
        print ( f"{self.restaurant_name} 是一家{self.cuisine_type}餐馆。" )

    def open_restaurant ( self ) :
        print ( f"{self.restaurant_name} 正在营业。" )

class IceCreamStand( Restaurant ):
    def __init__ ( self, restaurant_name, cuisine_type ):
        super( ).__init__ ( restaurant_name, cuisine_type )
        self.flavors = ['草莓', '抹茶', '巧克力']

    def show_flavors ( self ):
        for flavor in self.flavors:
            print (f'本店提供{flavor}口味的冰淇淋')

ice_cream_stand = IceCreamStand('蜜雪冰城', '冰淇淋')
ice_cream_stand.describe_restaurant()
ice_cream_stand.show_flavors ()