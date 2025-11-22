import re
from typing import List, Optional
from pydantic import field_validator
from sqlmodel import Relationship, SQLModel, Field
from datetime import datetime, timezone


class AutoBase(SQLModel): # Modelo base Auto
    marca: str = Field(min_length=1, max_length=50, description="Marca del auto") 
    modelo: str = Field(min_length=1, max_length=50, description="Modelo del auto")
    anio: int = Field(le=2025, ge=1900, description="Año del auto")
    numero_chasis: str = Field(
        max_length=50,
        description="Número de chasis del auto",
        unique=True, 
    )
    
    @field_validator('numero_chasis')
    def validar_chasis_alfanumerico(cls, v):
        if not re.match(r'^[A-Za-z0-9\-_]+$', v):
            raise ValueError("El número de chasis debe ser alfanumérico")
        return v

class Auto(AutoBase, table=True): # Modelo de tabla para Auto
   id: Optional[int] = Field(default=None, primary_key=True)
   ventas: List["Venta"] = Relationship(back_populates="auto")

class AutoCreate(AutoBase): # Modelo para crear un Auto
    pass

class AutoUpdate(SQLModel):# Modelo para actualizar un Auto
    marca: Optional[str] = Field(default=None, min_length=1, max_length=50, description="Marca del auto")
    modelo: Optional[str] = Field(default=None, min_length=1, max_length=50, description="Modelo del auto")
    anio: Optional[int] = Field(le=2025, ge=1900, description="Año del auto") 
    numero_chasis: Optional[str] = Field(
        default=None,
        max_length=50,
        description="Número de chasis",
        unique=True,
    )

class AutoResponse(AutoBase): # Modelo de respuesta para Auto
    id: int

class AutoResponseWithVentas(AutoResponse): 
    ventas: List["VentaResponse"] = []




class VentaBase(SQLModel): # Modelo base para Venta
    nombre_comprador: str = Field(min_length=1, max_length=50, description="Nombre del comprador")
    precio : float = Field(gt=0, description="Precio de venta")
    auto_id: int = Field(foreign_key="auto.id")
    fecha_venta: datetime = Field(description="Fecha de la venta")
    
    @field_validator('fecha_venta')
    def validar_fecha_no_futura(cls, v):
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        
        if v > datetime.now(timezone.utc):
            raise ValueError("La fecha de venta no puede superar la fecha actual")
        return v
    
class Venta(VentaBase, table=True): # Modelo de tabla para Venta
    id: Optional[int] = Field(default=None, primary_key=True) 
    auto: Optional[Auto] = Relationship(back_populates="ventas") 

class VentaCreate(VentaBase):# Modelo para crear una Venta
    pass

class VentaUpdate(SQLModel):# Modelo para actualizar una Venta
    nombre_comprador: Optional[str] = Field(default=None, min_length=1, max_length=50, description="Nombre del comprador")
    precio : Optional[float] = Field(default=None, gt=0, description="Precio de venta")
    auto_id: Optional[int] = Field(default=None, foreign_key="auto.id")
    fecha_venta: Optional[datetime] = Field(default=None, description="Fecha de la venta")
    
    @field_validator('fecha_venta')
    def validar_fecha_no_futura(cls, v):
        if v and v > datetime.now(timezone.utc):
            raise ValueError("La fecha de venta no puede ser superior a la fecha actual")
        return v

class VentaResponse(VentaBase):# Modelo de respuesta para Venta
    id: int

class VentaResponseWithAuto(VentaResponse):
    auto: AutoResponse = None 



