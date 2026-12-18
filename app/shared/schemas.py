from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")  # # T is a placeholder — becomes whatever data you pass in


class APIResponse(BaseModel, Generic[T]):
    status: bool
    message: str
    data: T | None = None
