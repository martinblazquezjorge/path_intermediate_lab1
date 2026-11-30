"""Entidades de dominio e invariantes del Lab 1.

Una entidad de dominio representa información relevante para el negocio. Las
validaciones viven aquí para que se apliquen igual desde el CSV, el CLI o un
test. En un sistema bancario real, esta capa evita que un dato imposible avance
hasta una clasificación o un informe operativo.
"""

from dataclasses import dataclass


class DomainValidationError(ValueError):
    """Indica que un dato de dominio no cumple las reglas mínimas."""


@dataclass(frozen=True)
class Incident:
    """Incidencia FRC validada que puede entrar en el clasificador.

    ``frozen=True`` impide cambiar sus campos después de crearla. Así, la misma
    incidencia no puede tener un importe al clasificar y otro al priorizar.
    """

    incident_id: str
    description: str
    amount_eur: float
    urgent: bool

    def __post_init__(self) -> None:
        """Comprueba las reglas que siempre deben cumplir las incidencias."""
         # ``strip`` elimina espacios: un identificador formado solo por espacios
        # también se considera vacío.

        if not self.incident_id.strip():
            raise DomainValidationError("incident_id no puede estar vacío")
        elif len(self.description) < 10:
            raise DomainValidationError("Descripcion tiene que tener al menos 10 caracteres")
        elif self.amount_eur < 0:
            raise DomainValidationError("amount_eur no puede ser negativo")

@dataclass(frozen=True)
class Prediction:
    """Salida explicada que se entrega para revisión humana."""

    incident_id: str
    category: str
    confidence: float
    priority: str
    explanation: str

    def __post_init__(self) -> None:
        
        """Evita probabilidades y prioridades fuera del contrato."""
        if self.confidence < 0 or self.confidence > 1:
            raise DomainValidationError("confidence debe estar entre 0 y 1")
        elif self.priority not in ("LOW","MEDIUM","HIGH"):
            raise DomainValidationError("priority debe ser LOW, MEDIUM o HIGH")
