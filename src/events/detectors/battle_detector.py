from typing import cast
from pyboy import PyBoyMemoryView  # type: ignore

from src.events.event_bus import EventBus
from src.events.models.battle_event import BattleEvent
from src.typing.numbers import Byte


class BattleDetector:
    # Type of Battle (Wild/Gym/etc).
    MEM_BATTLE_TYPE = 0xD116
    # Type of Battle (Wild/Gym/etc)
    NO_BATTLE_VALUE = 0x00

    def __init__(self, event_bus: EventBus, memory: PyBoyMemoryView):
        self.memory = memory
        self.event_bus = event_bus
        self.prev_battle_type: Byte = cast(Byte, self.memory[self.MEM_BATTLE_TYPE])

    def detect_battle(self) -> bool:
        battle_type = cast(Byte, self.memory[self.MEM_BATTLE_TYPE])

        if (
            battle_type != self.NO_BATTLE_VALUE
            and self.prev_battle_type == self.NO_BATTLE_VALUE
        ):
            self.event_bus.publish(BattleEvent())
            self.prev_battle_type = battle_type
            return True

        self.prev_battle_type = battle_type
        return False
