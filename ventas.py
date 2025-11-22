from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session
from typing import List
from database import get_session
from models import Venta, VentaCreate, VentaUpdate, VentaResponse
from repository import VentaRepository

router = APIRouter(prefix="/ventas", tags=["Ventas"]) # Router 

@router.post("/", response_model=VentaResponse, status_code=status.HTTP_201_CREATED) # Crea una nueva venta
def create_venta(
    venta_create: VentaCreate,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    venta = repo.create_venta(venta_create)
    return venta

@router.get("/", response_model=List[VentaResponse])  # Obtiene todas las ventas
def get_ventas(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    ventas = repo.get_all(skip=skip, limit=limit)
    return ventas  

@router.get("/{venta_id}", response_model=VentaResponse) # Obtiene una venta por ID
def get_venta_by_id(
    venta_id: int,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    venta = repo.get_by_id(venta_id)
    if not venta: # Si no se encuentra la venta, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venta no encontrada.",
        )
    return venta

@router.get("/auto/{auto_id}", response_model=List[VentaResponse]) # Endpoint para obtener ventas por ID de auto
def get_ventas_by_auto_id(
    auto_id: int,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    ventas = repo.get_by_auto_id(auto_id)
    return ventas

@router.get("/comprador/{nombre_comprador}", response_model=List[VentaResponse]) # Endpoint para obtener ventas por nombre del comprador
def get_ventas_by_comprador(
    nombre_comprador: str,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    ventas = repo.get_by_comprador(nombre_comprador)
    return ventas
 
@router.put("/{venta_id}", response_model=VentaResponse) # Endpoint para actualizar una venta
def update_venta(
    venta_id: int,
    venta_update: VentaUpdate,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    venta = repo.update(venta_id, venta_update)
    if not venta: # Si no se encuentra la venta, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venta no encontrada.",
        )
    return venta

@router.delete("/{venta_id}", status_code=status.HTTP_204_NO_CONTENT) # Endpoint para eliminar una venta
def delete_venta(   
    venta_id: int,
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    success = repo.delete(venta_id)
    if not success: # Si no se encuentra la venta, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venta no encontrada.",
        )   
    
@router.get("/with-auto/", response_model=List[VentaResponse]) # Endpoint para obtener ventas con autos relacionados
def get_ventas_with_auto(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    session: Session = Depends(get_session),
):
    repo = VentaRepository(session)
    ventas = repo.get_all(skip=skip, limit=limit)
    return ventas