from pydantic import BaseModel


class DistributorInquirySchema(BaseModel):
    name: str
    email: str
    phone: str
    state: str
    stateHead: str
    statePhone: str
    stateEmail: str
    timestamp: str