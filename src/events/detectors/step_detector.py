from typing import cast
from pyboy import PyBoyMemoryView  # type: ignore

from src.events.event_bus import EventBus
from src.events.models.step_event import StepEvent
from src.typing.numbers import Byte, Word


class StepDetector:
    MEM_MAP_BANK = 0xDA00
    MEM_MAP_NUM = 0xDA01
    MEM_X_GRID = 0xDA02
    MEM_Y_GRID = 0xDA03

    def __init__(self, event_bus: EventBus, memory: PyBoyMemoryView):
        self.prev_x_grid: Byte = Byte(-1)
        self.prev_y_grid: Byte = Byte(-1)
        self.prev_map_id: Word = Word(-1)
        self.memory = memory
        self.event_bus = event_bus

    def detect_step(self) -> bool:
        map_bank = cast(Byte, self.memory[self.MEM_MAP_BANK])
        map_number = cast(Byte, self.memory[self.MEM_MAP_NUM])
        x_grid = cast(Byte, self.memory[self.MEM_X_GRID])
        y_grid = cast(Byte, self.memory[self.MEM_Y_GRID])
        map_id = Word((map_bank << 8) | map_number)

        if (
            x_grid != self.prev_x_grid
            or y_grid != self.prev_y_grid
            or map_id != self.prev_map_id
        ):
            self.event_bus.publish(StepEvent())
            self.prev_x_grid = x_grid
            self.prev_y_grid = y_grid
            self.prev_map_id = map_id
            return True
        return False
