from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models

# Nota: Como ya ejecutaste tu script SQL con Procedimientos e Índices, 
# no es estrictamente necesario create_all, pero lo dejamos por si el profe lo corre limpio
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Casetech - Control de Producción e Inventarios")

# ==================== RUTAS: USUARIOS ====================
@app.post("/usuarios", tags=["Usuarios"])
def crear_usuario(correo: str, password: str, rol: str = "ADMINISTRADOR", db: Session = Depends(get_db)):
    nuevo = models.Usuario(correo=correo, password=password, rol=rol)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Usuario registrado ✅", "data": nuevo.__dict__}

@app.get("/usuarios", tags=["Usuarios"])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(models.Usuario).all()


# ==================== RUTAS: PROVEEDORES ====================
@app.post("/proveedores", tags=["Proveedores"])
def crear_proveedor(nit: str, razon_social: str, nombre_contacto: str, telefono: str, correo: str, direccion: str, db: Session = Depends(get_db)):
    nuevo = models.Proveedor(nit=nit, razon_social=razon_social, nombre_contacto=nombre_contacto, telefono=telefono, correo=correo, direccion=direccion)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Proveedor registrado ✅", "data": nuevo.__dict__}

@app.get("/proveedores", tags=["Proveedores"])
def listar_proveedores(db: Session = Depends(get_db)):
    return db.query(models.Proveedor).all()


# ==================== RUTAS: MATERIALES ====================
@app.post("/materiales", tags=["Materiales"])
def crear_material(nombre_material: str, categoria: str, unidad_medida: str, cantidad_disponible: float, stock_minimo: float, db: Session = Depends(get_db)):
    nuevo = models.Material(nombre_material=nombre_material, categoria=categoria, unidad_medida=unidad_medida, cantidad_disponible=cantidad_disponible, stock_minimo=stock_minimo)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Material añadido al inventario ✅", "data": nuevo.__dict__}

@app.get("/materiales", tags=["Materiales"])
def listar_materiales(db: Session = Depends(get_db)):
    return db.query(models.Material).all()


# ==================== RUTAS: AJUSTES INVENTARIO ====================
@app.post("/ajustes-inventario", tags=["Ajustes de Inventario"])
def crear_ajuste(material_id: int, cantidad_anterior: float, cantidad_nueva: float, tipo_ajuste: str, observaciones: str, db: Session = Depends(get_db)):
    nuevo = models.AjusteInventario(material_id=material_id, cantidad_anterior=cantidad_anterior, cantidad_nueva=cantidad_nueva, tipo_ajuste=tipo_ajuste, observaciones=observaciones)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Auditoría de ajuste registrada ✅", "data": nuevo.__dict__}

@app.get("/ajustes-inventario", tags=["Ajustes de Inventario"])
def listar_ajustes(db: Session = Depends(get_db)):
    return db.query(models.AjusteInventario).all()


# ==================== RUTAS: PEDIDOS ====================
@app.post("/pedidos", tags=["Pedidos"])
def crear_pedido(numero_pedido: str, proveedor_id: int, tipo_caseton: str, cantidad_casetones: int, observaciones: str = None, db: Session = Depends(get_db)):
    nuevo = models.Pedido(numero_pedido=numero_pedido, proveedor_id=proveedor_id, tipo_caseton=tipo_caseton, cantidad_casetones=cantidad_casetones, observaciones=observaciones)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Pedido de producción creado ✅", "data": nuevo.__dict__}

@app.get("/pedidos", tags=["Pedidos"])
def listar_pedidos(db: Session = Depends(get_db)):
    return db.query(models.Pedido).all()


# ==================== RUTAS: DETALLE PEDIDOS ====================
@app.post("/detalle-pedidos", tags=["Detalle de Pedidos"])
def crear_detalle_pedido(pedido_id: int, material_id: int, cantidad_solicitada: float, db: Session = Depends(get_db)):
    nuevo = models.DetallePedido(pedido_id=pedido_id, material_id=material_id, cantidad_solicitada=cantidad_solicitada)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Detalle de consumo asociado ✅", "data": nuevo.__dict__}

@app.get("/detalle-pedidos", tags=["Detalle de Pedidos"])
def listar_detalles(db: Session = Depends(get_db)):
    return db.query(models.DetallePedido).all()