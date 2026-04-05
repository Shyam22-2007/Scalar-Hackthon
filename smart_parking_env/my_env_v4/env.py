import random
from .models import Observation, Action, StepResult, ParkingSlot

class MyEnvV4Env:
    def __init__(self):
        self.step_count = 0
        self.max_steps = 5
        self.slots = []

    async def reset(self):
        self.step_count = 0
        self.slots = [
            ParkingSlot(
                slot_id=i,
                is_occupied=random.choice([True, False]),
                distance=round(random.uniform(1, 10), 2)
            )
            for i in range(5)
        ]
        return StepResult(
            observation=self._get_observation(),
            reward=0.0,
            done=False
        )

    async def step(self, action: Action):
        self.step_count += 1

        chosen = self.slots[action.chosen_slot]

        if chosen.is_occupied:
            reward = -1.0
        else:
            reward = round(1 / chosen.distance, 2)

        done = self.step_count >= self.max_steps

        self._update_slots()

        return StepResult(
            observation=self._get_observation(),
            reward=reward,
            done=done
        )

    def _update_slots(self):
        for slot in self.slots:
            if random.random() < 0.3:
                slot.is_occupied = not slot.is_occupied

    def _get_observation(self):
        return Observation(
            available_slots=self.slots,
            current_location="Gate A",
            time=self.step_count
        )

    async def close(self):
        pass