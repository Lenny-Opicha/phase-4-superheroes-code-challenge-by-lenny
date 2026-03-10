from config import create_app, db
from models import Restaurant, Pizza, RestaurantPizza

app = create_app()

with app.app_context():
    # Clear existing data
    RestaurantPizza.query.delete()
    Restaurant.query.delete()
    Pizza.query.delete()

    # Create restaurants
    r1 = Restaurant(name="Pizza Palace", address="123 Main St")
    r2 = Restaurant(name="Slice Heaven", address="456 High St")
    r3 = Restaurant(name="Cheesy Bites", address="789 Oak Ave")

    db.session.add_all([r1, r2, r3])
    db.session.commit()

    # Create pizzas
    p1 = Pizza(name="Margherita", ingredients="Tomato, Mozzarella, Basil")
    p2 = Pizza(name="Pepperoni", ingredients="Tomato, Mozzarella, Pepperoni")
    p3 = Pizza(name="Veggie", ingredients="Tomato, Mozzarella, Peppers, Olives")

    db.session.add_all([p1, p2, p3])
    db.session.commit()

    # Link pizzas to restaurants with prices
    rp1 = RestaurantPizza(price=10, restaurant_id=r1.id, pizza_id=p1.id)
    rp2 = RestaurantPizza(price=12, restaurant_id=r1.id, pizza_id=p2.id)
    rp3 = RestaurantPizza(price=8,  restaurant_id=r2.id, pizza_id=p1.id)
    rp4 = RestaurantPizza(price=11, restaurant_id=r2.id, pizza_id=p3.id)
    rp5 = RestaurantPizza(price=9,  restaurant_id=r3.id, pizza_id=p2.id)
    rp6 = RestaurantPizza(price=7,  restaurant_id=r3.id, pizza_id=p3.id)

    db.session.add_all([rp1, rp2, rp3, rp4, rp5, rp6])
    db.session.commit()

    print("Database seeded successfully!") 