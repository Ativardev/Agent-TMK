from dataclasses import dataclass
from datetime import datetime
from typing import Dict


@dataclass
class Class_:
    _id: str
    clave: str
    idPais: str
    descripcion: str
    fechaCreacion: datetime
    activo: bool
    checked: bool
    descriptions: Dict[str, str]
