from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime



class PaymentVerify(BaseModel):
    razorpay_order_id:str
    razorpay_payment_id:str
    razorpay_signature:str


class PaymentResponse(BaseModel):
    id:int
    booking_id:int
    razorpay_order_id:str | None
    razorpay_payment_id: str | None
    amount:int
    status:str
    created_at:datetime

    model_config = ConfigDict(from_attributes=True)


    