from pydantic import BaseModel
from typing import List




class Observation(BaseModel):
    available_slots: List[ParkingSlot]
    current_location: str
    time: int


class Action(BaseModel):
    chosen_slot: int


class StepResult(BaseModel):
    observation: Observation
    reward: float
    done: bool

class ParkingSlot(BaseModel):
    slot_id: int
    is_occupied: bool
    distance: float
