from sqlalchemy import Column, Integer, String, Numeric, Text, TIMESTAMP, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    correo = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    rol = Column(String(30), default="ADMINISTRADOR")
    estado = Column(String(30), default="ACTIVO")
    fecha_registro = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class Proveedor(Base):
    __tablename__ = "proveedores"
    id = Column(Integer, primary_key=True, index=True)
    nit = Column(String(20), unique=True, nullable=False)
    razon_social = Column(String(150), nullable=False)
    nombre_contacto = Column(String(100), nullable=False)
    telefono = Column(String(20), nullable=False)
    correo = Column(String(100), nullable=False)
    direccion = Column(String(200), nullable=False)
    estado = Column(String(30), default="ACTIVO")
    fecha_registro = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class Material(Base):
    __tablename__ = "materiales"
    id = Column(Integer, primary_key=True, index=True)
    nombre_material = Column(String(100), unique=True, nullable=False)
    categoria = Column(String(50), nullable=False)
    unidad_medida = Column(String(20), nullable=False)
    cantidad_disponible = Column(Numeric(10, 2), default=0.00)
    stock_minimo = Column(Numeric(10, 2), default=0.00)
    ultima_actualizacion = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class AjusteInventario(Base):
    __tablename__ = "ajustes_inventario"
    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("materiales.id", ondelete="RESTRICT"), nullable=False)
    cantidad_anterior = Column(Numeric(10, 2), nullable=False)
    cantidad_nueva = Column(Numeric(10, 2), nullable=False)
    tipo_ajuste = Column(String(30), nullable=False)
    observaciones = Column(Text, nullable=False)
    fecha_ajuste = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class Pedido(Base):
    __tablename__ = "pedidos"
    id = Column(Integer, primary_key=True, index=True)
    numero_pedido = Column(String(50), unique=True, nullable=False)
    proveedor_id = Column(Integer, ForeignKey("proveedores.id", ondelete="RESTRICT"), nullable=False)
    tipo_caseton = Column(String(100), nullable=False)
    cantidad_casetones = Column(Integer, nullable=False)
    estado_actual = Column(String(50), default="Pendiente")
    observaciones = Column(Text)
    fecha_creacion = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class DetallePedido(Base):
    __tablename__ = "detalle_pedidos"
    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id", ondelete="CASCADE"), nullable=False)
    material_id = Column(Integer, ForeignKey("materiales.id", ondelete="RESTRICT"), nullable=False)
    cantidad_solicitada = Column(Numeric(10, 2), nullable=False)