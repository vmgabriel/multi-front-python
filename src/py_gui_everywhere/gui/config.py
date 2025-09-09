from typing import Dict, Any, Optional
import pydantic


class GUIConfig(pydantic.BaseModel):
    title: str = "py-gui-everywhere"
    width: int = 800
    height: int = 600
    x: Optional[int] = None
    y: Optional[int] = None
    host: str = "127.0.0.1"
    port: int = 8000
    extra: Dict[str, Any] = {}

    @pydantic.field_validator("port")
    @classmethod
    def validate_port(cls, v: int) -> int:
        if not 1 <= v <= 65535:
            raise ValueError("El puerto debe estar entre 1 y 65535")
        return v

    @pydantic.field_validator("width", "height")
    @classmethod
    def validate_size(cls, v: int) -> int:
        if v < 100:
            raise ValueError("El tamaño mínimo es 100")
        return v

    @pydantic.model_validator(mode="after")
    def validate_position(self):
        if (self.x is not None and self.y is None) or (self.x is None and self.y is not None):
            raise ValueError("x e y deben definirse juntos")
        return self