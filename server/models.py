from config import db
from sqlalchemy_serializer import SerializerMixin
from sqlalchemy.orm import validates 


class Restaurant(db.Model, SerializerMixin):

    __tablename__ = "restaurants"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    address = db.Column(db.String)

    restaurant_pizzas = db.relationship(
        "RestaurantPizza",
        backref="restaurant",
        cascade="all, delete-orphan"
    )

    serialize_rules = ("-restaurant_pizzas.restaurant",)

class Pizza(db.Model, SerializerMixin):

    __tablename__ = "pizzas"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    ingredients = db.Column(db.String)

    restaurant_pizzas = db.relationship(
        "RestaurantPizza",
        backref="pizza"
    )

    serialize_rules = ("-restaurant_pizzas.pizza",)

class RestaurantPizza(db.Model, SerializerMixin):

    __tablename__ = "restaurant_pizzas"

    id = db.Column(db.Integer, primary_key=True)

    price = db.Column(db.Integer)

    pizza_id = db.Column(
        db.Integer,
        db.ForeignKey("pizzas.id")
    )

    restaurant_id = db.Column(
        db.Integer,
        db.ForeignKey("restaurants.id")
    )

    serialize_rules = (
        "-restaurant.restaurant_pizzas",
        "-pizza.restaurant_pizzas",
    )

    @validates("price")
    def validate_price(self, key, price):

        if price < 1 or price > 30:
            raise ValueError("Price must be between 1 and 30")

        return price  
    
