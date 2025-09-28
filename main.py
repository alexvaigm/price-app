from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import PlainTextResponse

app = FastAPI()

# Example product prices
db = {
    1: 10.99,
    2: 15.49,
    3: 7.99,
    4: 20.00,
    5: 5.50
}


@app.get("/price", response_class=PlainTextResponse)
def get_price(product_id: int = Query(..., description="Product ID")):
    price = db.get(product_id)
    if price is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return str(price)
