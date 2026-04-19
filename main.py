from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import httpx
from enum import Enum
from pydantic import EmailStr

class Currency(str, Enum):
    USD_BRL = "USD-BRL"
    EUR_BRL = "EUR-BRL"
    BTC_BRL = "BTC-BRL"


# 1. Configuração do Banco de Dados (SQLite)
DATABASE_URL = "sqlite:///./alerts.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Modelo do Banco de Dados
class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    currency_pair = Column(String)  # Ex: USD-BRL
    target_price = Column(Float)
    email = Column(String)
    is_active = Column(Boolean, default=True)

Base.metadata.create_all(bind=engine)

# 3. Schema de Validação (Pydantic)
class AlertCreate(BaseModel):
    currency_pair: Currency 
    target_price: float
    email: EmailStr # Isso valida automaticamente o formato do e-mail!

app = FastAPI()

async def get_exchange_rate(pair: str):
    url = f"https://economia.awesomeapi.com.br/last/{pair}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code != 200:
            return None
        data = response.json()
        # A API retorna algo como {'USDBRL': {'bid': '5.05'}}
        key = pair.replace("-", "")
        return float(data[key]["bid"])
    

@app.post("/alerts")
def create_alert(alert: AlertCreate):
    db = SessionLocal()
    db_alert = Alert(**alert.dict())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return {"message": "Alerta criado com sucesso", "id": db_alert.id}

@app.get("/check-prices")
async def check_prices():
    db = SessionLocal()
    alerts = db.query(Alert).filter(Alert.is_active == True).all()
    notifications = []

    for alert in alerts:
        current_price = await get_exchange_rate(alert.currency_pair)
        
        if current_price and current_price <= alert.target_price:
            # Aqui simulamos o envio de e-mail
            msg = f"ALERTA: {alert.currency_pair} atingiu {current_price}! Notificando {alert.email}"
            notifications.append(msg)
            print(msg)
            
            # Desativa o alerta para não repetir
            alert.is_active = False
    
    db.commit()
    return {"processed_alerts": len(alerts), "notifications_sent": notifications}

@app.get("/")
def home():
    return {"status": "Monitor de Câmbio Online", "version": "1.0"}