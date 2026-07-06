from pydantic import BaseModel

class RAMStats(BaseModel):
    total: float = 0.0
    ocupado: float = 0.0
    free: float = 0.0
    kernel: float = 0.0
    shared: float = 0.0
    buffer: float = 0.0
    cached: float = 0.0

class SWAPStats(BaseModel):
    total: float = 0.0
    ocupado: float = 0.0
    free: float = 0.0
    swap_in: float = 0.0
    swap_out: float = 0.0