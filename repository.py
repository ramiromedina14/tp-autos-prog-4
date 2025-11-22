from abc import ABC, abstractmethod # Clases abstractas
from typing import List, Optional # Tipos de datos|
from sqlmodel import Session, select # SQLModel y select  
from models import Auto, AutoCreate, AutoUpdate # Importa modelos de Auto
from models import  Venta, VentaCreate, VentaUpdate # Importa modelos de Venta
from fastapi import HTTPException # Excepciones HTTP
from sqlalchemy.orm import selectinload # Carga selectiva de relaciones



class AutoRepositoryInterface(ABC): # Interface para el repositorio de Autos
    @abstractmethod
    def create_auto(self, auto_create: AutoCreate) -> Auto:
        pass

    @abstractmethod
    def get_by_id(self, auto_id: int) -> Optional[Auto]:
        pass

    @abstractmethod
    def get_by_chasis(self, numero_chasis: str) -> Optional[Auto]:
        pass

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Auto]:
        pass

    @abstractmethod
    def update_auto(self, auto_id: int, auto_update: AutoUpdate) -> Optional[Auto]:
        pass

    @abstractmethod
    def delete_auto(self, auto_id: int) -> bool:
        pass


class AutoRepository(AutoRepositoryInterface): # Implementacion del repositorio de Autos

    def __init__(self, session: Session):
        self.session = session

    def create_auto(self, auto_create: AutoCreate) -> Auto:
        auto = Auto.model_validate(auto_create)
        self.session.add(auto)
        self.session.commit()
        self.session.refresh(auto)
        return auto

    def get_by_id(self, auto_id: int) -> Optional[Auto]:
        statement = select(Auto).where(Auto.id == auto_id)
        result = self.session.exec(statement).first()
        return result
    
    def get_by_chasis(self, numero_chasis: str) -> Optional[Auto]:
        statement = select(Auto).where(Auto.numero_chasis == numero_chasis)
        result = self.session.exec(statement).first()
        return result

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Auto]:
        statement = select(Auto).offset(skip).limit(limit)
        results = self.session.exec(statement).all()
        return results

    def update_auto(self, auto_id: int, auto_update: AutoUpdate) -> Optional[Auto]:
        auto = self.get_by_id(auto_id)
        if not auto: 
            return None
        for key, value in auto_update.model_dump(exclude_unset=True).items():
            setattr(auto, key, value)
        self.session.add(auto)
        self.session.commit()
        self.session.refresh(auto)
        return auto

    def delete_auto(self, auto_id: int) -> bool:
        auto = self.get_by_id(auto_id)
        if not auto:
            return False
        self.session.delete(auto)
        self.session.commit()
        return True
    
    def get_by_id_with_ventas(self, auto_id: int) -> Optional[Auto]:
        statement = select(Auto).where(Auto.id == auto_id).options(selectinload(Auto.ventas))
        result = self.session.exec(statement).first()
        return result
    

class VentaRepositoryInterface(ABC): # Interface para el repositorio de Ventas
    @abstractmethod
    def create_venta(self, venta_create: VentaCreate) -> Venta:
        pass

    @abstractmethod
    def get_by_id(self, venta_id: int) -> Optional[Venta]:
        pass

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Venta]:
        pass

    @abstractmethod
    def update(self, venta_id: int, venta_update: VentaUpdate) -> Optional[Venta]:
        pass

    @abstractmethod
    def delete(self, venta_id: int) -> bool:
        pass

    @abstractmethod
    def get_by_auto_id(self, auto_id: int) -> List[Venta]:
        pass

    @abstractmethod
    def get_by_comprador(self, nombre_comprador: str) -> List[Venta]:
        pass

class VentaRepository(VentaRepositoryInterface): # Implementacion del repositorio de Ventas

    def __init__(self, session: Session):
        self.session = session
    

    def create_venta(self, venta_create: VentaCreate) -> Venta:
        auto = self.session.get(Auto, venta_create.auto_id)
        if not auto: 
            raise HTTPException(
                status_code=404,
                detail=f"Auto con ID {venta_create.auto_id} no encontrado"
            )
    
        venta = Venta.model_validate(venta_create)
        self.session.add(venta)
        self.session.commit()
        self.session.refresh(venta)
        return venta
    

    def get_by_id(self, venta_id: int) -> Optional[Venta]:
        statement = select(Venta).where(Venta.id == venta_id)
        result = self.session.exec(statement).first()
        return result
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Venta]:
        statement = select(Venta).offset(skip).limit(limit)
        results = self.session.exec(statement).all()
        return results
    
    def update(self, venta_id: int, venta_update: VentaUpdate) -> Optional[Venta]:
        venta = self.get_by_id(venta_id)
        if not venta: 
            return None
        for key, value in venta_update.model_dump(exclude_unset=True).items():
            setattr(venta, key, value)
        self.session.add(venta)
        self.session.commit()
        self.session.refresh(venta)
        return venta
    
    def delete(self, venta_id: int) -> bool:
        venta = self.get_by_id(venta_id)
        if not venta: 
            return False
        self.session.delete(venta)
        self.session.commit()
        return True
    
    def get_by_auto_id(self, auto_id: int) -> List[Venta]:
        statement = select(Venta).where(Venta.auto_id == auto_id)
        results = self.session.exec(statement).all()
        return results
    
    def get_by_comprador(self, nombre_comprador: str) -> List[Venta]:
        statement = select(Venta).where(Venta.nombre_comprador == nombre_comprador)
        results = self.session.exec(statement).all()
        return results
    
    