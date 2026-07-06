import psutil 
import asyncio
import json
from pydantic import BaseModel
from dataclasses import dataclass, asdict
from entities.ram import RAMStats, SWAPStats

class RAM(BaseModel):
    memory: RAMStats = RAMStats()
    swap: SWAPStats = SWAPStats()
    
    def getData(self) -> dict:    
        memory = psutil.virtual_memory()
        # Todos los datos los saca en bytes, asi que lo vamos a cambiar a MB
        mb = (1024*1024)
        self.memory.total = memory.total / mb # La cantidad de total de bytes que tienes
        self.memory.ocupado = memory.used / mb # La cantidad total que estas utilizando
        self.memory.free = memory.free / mb # La parte de la ram que tienes libre
        self.memory.kernel = memory.slab/ mb # La cantidad que esta utilizando el kernel
        self.memory.shared = memory.shared / mb # Algunos programas reservan su espacio para que si varios programas lo llaman, no sature la ram
        self.memory.buffer = memory.buffers / mb # Esta es la parte de la ram que guarda los achivos
        self.memory.cached = memory.cached / mb # La parte de los datos cacheados

        swap = psutil.swap_memory()
        print(swap)
        self.swap.total = swap.total / mb
        self.swap.ocupado = swap.used / mb
        self.swap.free = swap.free / mb
        self.swap.swap_in = swap.sin / mb # Datos que el sistema ha tenido que leer del disco (Swap) para devolverlos a la RAM porque un proceso los volvió a necesitar.
        self.swap.swap_out = swap.sout / mb # Datos que el kernel ha movido de la RAM al disco (Swap) para liberar espacio en la memoria principal
    
        # Devolvemos un diccionario, que SÍ es serializable a JSON
        return self.model_dump()
        """
        Hay mas datos que me gustaria devolver de la ram (Nombre, ensamblaje, tipo...)
        pero resulta que python no tiene acceso como tal
        la unica forma que tendria de poder sacar los datos es con comandos que si pueden leerlos
        asi que queda en un TODO
        """
        
            