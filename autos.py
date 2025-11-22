from fastapi import APIRouter, Depends, HTTPException, status, Query # Router de autos
from sqlmodel import Session # Sesion de la base de datos
from database import get_session # Obtener sesion de la base de datos
from typing import List # Tipos de datos
from models import AutoCreate, AutoUpdate, AutoResponse, AutoResponseWithVentas, VentaResponse # Modelos 
from repository import AutoRepository, VentaRepository # Repositorios 

router = APIRouter(prefix="/autos", tags=["Autos"]) # Router

@router.post("/", response_model=AutoResponse, status_code=status.HTTP_201_CREATED) # Crear un nuevo auto
def create_auto(
    auto_create: AutoCreate,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    autoExistente = repo.get_by_chasis(auto_create.numero_chasis)
    if autoExistente: 
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un auto con ese número de chasis.",
        )
    autoNuevo = repo.create_auto(auto_create)
    return autoNuevo

@router.put("/{auto_id}", response_model=AutoResponse) # Actualizar un auto existente
def update_auto(
    auto_id: int,
    auto_update: AutoUpdate,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    auto_actual = repo.get_by_id(auto_id)  
    if not auto_actual: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    if auto_update.numero_chasis: # Si se esta actualizando el numero de chasis, verificar que no exista otro auto con ese numero
        auto_existente = repo.get_by_chasis(auto_update.numero_chasis)  
        if auto_existente and auto_existente.id != auto_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe un auto con ese número de chasis.",
            )
    auto_modificado = repo.update_auto(auto_id, auto_update) 
    return auto_modificado


@router.delete("/{auto_id}", status_code=status.HTTP_204_NO_CONTENT) # Eliminar un auto existente
def delete_auto(
    auto_id: int,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    exito = repo.delete_auto(auto_id)  
    if not exito: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return




@router.get("/", response_model=List[AutoResponse]) # Obtiene todos los autos
def get_autos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    autosLista = repo.get_all(skip=skip, limit=limit)  
    return autosLista

@router.get("/{auto_id}", response_model=AutoResponseWithVentas) # BUSCA EL AUTO POR ID
def get_auto_by_id(
    autoId: int,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session) 
    autoEncontrado = repo.get_by_id(autoId) 
    if not autoEncontrado: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return autoEncontrado

@router.get("/{auto_id}/with-ventas", response_model=List[AutoResponseWithVentas]) # BUSCA EL AUTO POR ID CON VENTAS
def get_auto_with_ventas(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    autoYVentas = repo.get_by_id_with_ventas(auto_id)  
    if not autoYVentas: 
        raise HTTPException(404, "Auto no encontrado")
    return [autoYVentas]

@router.get("/chasis/{numero_chasis}", response_model=AutoResponseWithVentas) # BUSCA EL AUTO POR NUMERO DE CHASIS
def get_auto_by_chasis(
    numeroChasis: str,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    auto_chasis = repo.get_by_chasis(numeroChasis)  
    if not auto_chasis: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return auto_chasis