from fastapi import FastAPI,Query
from pydantic import BaseModel, Field

app = FastAPI()


class product(BaseModel):
    name: str
    price: float = Field(gt=0)


@app.put("/products/{product_id}")
def update_product(product_id: int, notify: bool, data: product):
    return {
        "product_id": product_id,
        "notify": notify,
        "name": data.name,
        "price": data.price,
    }


# Order API


class OrderData(BaseModel):
    customer_name: str
    quantity: int = Field(ge=1)
    price: float = Field(gt=0)


@app.post("/orders/{order_id}")
def order_details(order_id: int, data: OrderData, urgent: bool = False):
    return {
        "order_id": order_id,
        "urgent": urgent,
        "customer_name": data.customer_name,
        "quantity": data.quantity,
        "price": data.price,
    }


@app.patch("/products/{product_id}")
def update_price(product_id: int, new_price: float = Query(gt=0)):
    return {"product_id": product_id, "new_price": new_price}
