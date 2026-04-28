from app.models.subscription import Subscription
from app.models.user import*
from app.enumOptions import*
from sqlmodel import select, Session
from datetime import date, timedelta, datetime
import requests


quotation = {}
last_quote = None


def get_monthly_cost_in_brl(sub: Subscription, exchange_rate: dict):

    if sub.billing_cycle == BillingEnum.YEARLY:
        monthly_price = sub.price / 12
    else:
        monthly_price = sub.price
    
    rate = exchange_rate[sub.currency]

    return float(monthly_price) * rate

def get_dashboard(session: Session, user_id: int):



    global quotation, last_quote

    if last_quote == None or datetime.now() - last_quote > timedelta(minutes=10): 

        try:
            response = requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL")

            quotation = response.json()
            last_quote = datetime.now()

            exchange_rate = {
                "BRL": 1.00,
                "USD": quotation["USDBRL"]["bid"],
                "EUR": quotation["EURBRL"]["bid"]
            }
        except requests.exceptions.RequestException:
            exchange_rate = {
                "BRL": 1.00,
                "USD": 5.50,
                "EUR": 6.00
            }
    else:
        exchange_rate = {
                "BRL": 1.00,
                "USD": quotation["USDBRL"]["bid"],
                "EUR": quotation["EURBRL"]["bid"]
            }


    statement = select(Subscription).where(
        Subscription.user_id == user_id,
        Subscription.status == StatusEnum.ACTIVATE,
    )

    subscription = session.exec(statement).all()

    # Somando o valor dos meses
    total_monthly = sum(get_monthly_cost_in_brl(sub, exchange_rate) for sub in subscription)

    upcoming = sorted([s for s in subscription if s.renewal_date >= date.today()], 
                      key=lambda s: s.renewal_date)[:3]
    
    return {
        "total_monthly": round(total_monthly, 2),
        "upcoming_renewals": upcoming
    }

def send_expiration_email(session: Session, user_id: int):

    statement = select(Subscription).where(Subscription.renewal_date == date.today() + timedelta(days=2))

    result = session.exec(statement)

    for sub in result:

        user = session.exec(select(User).where(User.user_id == sub.user_id)).first()
        if not user:
            continue
        else:
            print(f"Enviando email para {user.email} sobre a assinatura {sub.name} que vence em 2 dias!")

        
    
        





        


    





    
