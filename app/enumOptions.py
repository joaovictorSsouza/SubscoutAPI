from enum import Enum

class StatusEnum(str, Enum):
    ACTIVATE = "activate"
    CANCELED = "canceled"
    PENDING = "pending"

class BillingEnum(str, Enum):
    MONTHLY = "monthly"
    YEARLY = "yearly"

    