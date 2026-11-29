# Food Ordering API, NaijaChop
# Global data to simulate a database for meals
meals = {
    "1": {
        "id": 1,
        "name": "Jollof Rice",
        "description": "A popular West African dish made with rice, tomatoes, and spices.",
        "price": 10.99,
        "category": "Main Course",
        "is_available": True
    },
    "2": {
        "id": 2,
        "name": "Fried Plantains",
        "description": "Sweet and ripe plantains fried to perfection.",
        "price": 4.99,
        "category": "Side Dish",
        "is_available": True
    },
    "3": {
        "id": 3,
        "name": "Egusi Soup",
        "description": "A thick soup made with melon seeds, vegetables, and meat.",
        "price": 12.99,
        "category": "Soup",
        "is_available": False
    }
}          



from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, HTTPException, status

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
    quantity: int = Field(..., gt=0)


class Meal(MealBase):
    name: str = Field(..., min_length=2)
    description: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    category: str
    is_available: bool
    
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
    items: list[MealBase] = Field(..., min_length=1)
    total_amount: float
    payment_method: str
    status: str
    
    
# Endpoints for meals
@app.get("/meals", response_model=list[Meal])
def get_meals():
    return meals.values()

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
