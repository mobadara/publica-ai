# Food Ordering API, NaijaChop
# Global data to simulate a database for meals
meals = {
    "1": {
        "id": 1,
        "name": "Jollof Rice",
        "description": "A popular West African dish made with rice, tomatoes, and spices.",
        "price": 10.99,
        "category": "local",
        "is_available": True
    },
    "2": {
        "id": 2,
        "name": "Fried Plantains",
        "description": "Sweet and ripe plantains fried to perfection.",
        "price": 4.99,
        "category": "snacks",
        "is_available": True
    },
    "3": {
        "id": 3,
        "name": "Egusi Soup",
        "description": "A thick soup made with melon seeds, vegetables, and meat.",
        "price": 12.99,
        "category": "continental",
        "is_available": False
    }
}

orders = {
    "1": {
        "order_id": 1,
        "customer": {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "123-456-7890"
        },
        "delivery_address": {
            "street": "123 Main St",
            "city": "Anytown",
            "state": "CA"
        },
        "items": [
            {
                "id": 1,
                "quantity": 2
            }
        ],
        "total_amount": 21.98,
        "payment_method": "Credit Card",
        "status": "delivered"
    }
}   



from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Food Ordering API", description="NaijaChop", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Welcome to NaijaChop Food Ordering API!"}

@app.get("/health")
def health_status():
    return {"status": "API is healthy and running!"}


# Define a Pydantic model for the Meal Structure

# I need a base meal model that will be used for the order items,
# and a more detailed meal model that includes additional information about the meal.
class MealBase(BaseModel):
    id: int

class Meal(MealBase):
    name: str = Field(..., min_length=2)
    description: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    category: str
    is_available: bool
    
class OrderedMeal(Meal):
    quantity: int = Field(..., gt=0)
    
# Define a Pydantic model for the Customer Structure
class Customer(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    phone: str
    
# Define a Pydantic model for the Delivery Address Structure
class DeliveryAddress(BaseModel):
    street: str
    city: str
    state: str    


# Define a Pydantic model for the Order Structure
class Order(BaseModel):
    order_id: int
    customer: Customer
    delivery_address: DeliveryAddress
    items: list[OrderedMeal] = Field(..., min_length=1)
    total_amount: float
    payment_method: str
    status: str
    
    
# Endpoints for meals
@app.get("/meals", response_model=list[Meal])
def get_meals(category: str | None = None,
              is_available: bool | None = None,
              name: str | None = None):
    filtered_meals = []
    for meal in meals.values():
        if category and meal["category"] != category:
            continue
        if is_available is not None and meal["is_available"] != is_available:
            continue
        if name and meal["name"] != name:
            continue
        filtered_meals.append(meal)
    return filtered_meals

@app.get("/meals/{meal_id}", response_model=Meal)
def get_meal(meal_id: int):
    if meal_id in meals:
        return meals[meal_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal not found")


@app.post("/meals", response_model=Meal, status_code=status.HTTP_201_CREATED)
def create_meal(meal: Meal):
    if str(meal.id) in meals:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Meal with this ID {meal.id} already exists")
    meals[str(meal.id)] = meal.model_dump()
    return meal

@app.put("/meals/{meal_id}", response_model=Meal)
def update_meal(meal_id: int, meal: Meal):
    if str(meal_id) not in meals:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal not found")
    meals[str(meal_id)] = meal.model_dump()
    return meal


@app.delete("/meals/{meal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meal(meal_id: int):
    if str(meal_id) not in meals:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal not found")
    del meals[str(meal_id)]
    return {"message": "Meal deleted successfully"}



# Endpoints for orders
@app.get("/orders", response_model=list[Order])
def get_orders(status: str | None = None, customer_email: EmailStr | None = None):
    filtered_orders = []
    for order in orders.values():
        if status and order["status"] != status:
            continue
        if customer_email and order["customer"].email != customer_email:
            continue
        filtered_orders.append(order)
    return filtered_orders

@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int):
    if str(order_id) in orders:
        return orders[str(order_id)]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")

@app.post("/orders", response_model=Order, status_code=status.HTTP_201_CREATED)
def create_order(order: Order):
    if str(order.order_id) in orders:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Order with this ID {order.order_id} already exists")
    orders[str(order.order_id)] = order.model_dump()
    return order

@app.put("/orders/{order_id}", response_model=Order)
def update_order(order_id: int, order: Order):
    if str(order_id) not in orders:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    orders[str(order_id)] = order.model_dump()
    return order


@app.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int):
    if str(order_id) not in orders:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    del orders[str(order_id)]
    return {"message": "Order deleted successfully"}