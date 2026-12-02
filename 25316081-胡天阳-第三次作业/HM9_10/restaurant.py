class Restaurant :

    def __init__ ( self , restaurant_name , cuisine_type ) :
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant ( self ) :
        print ( f"{self.restaurant_name} 是一家{self.cuisine_type}餐馆。" )

    def open_restaurant ( self ) :
        print ( f"{self.restaurant_name} 正在营业。" )