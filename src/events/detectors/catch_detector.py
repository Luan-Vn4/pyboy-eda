from typing import cast
from pyboy import PyBoyMemoryView  # type: ignore

from src.events.event_bus import EventBus
from src.events.models.pokemon_caught_event import PokemonCaughtEvent
from src.typing.numbers import Byte


class CatchDetector:
    MEM_OWN_POKEDEX_START = 0xDBE4
    MEM_OWN_POKEDEX_END = 0xDC03
    POKEDEX_SIZE = 32  # 32 bytes = 256 Pokemon

    def __init__(self, event_bus: EventBus, memory: PyBoyMemoryView):
        self.prev_owned_count: int = 0
        self.memory = memory
        self.event_bus = event_bus

    def _count_owned_pokemon(self) -> int:
        """Count the number of Pokemon owned by counting set bits in Own Pokedex region."""
        total_count = 0
        for i in range(self.POKEDEX_SIZE):
            byte_value = cast(Byte, self.memory[self.MEM_OWN_POKEDEX_START + i])
            total_count += bin(byte_value).count("1")
        return total_count

    def detect_catch(self) -> bool:
        current_owned_count = self._count_owned_pokemon()

        if current_owned_count > self.prev_owned_count:
            self.event_bus.publish(PokemonCaughtEvent())
            self.prev_owned_count = current_owned_count
            return True

        self.prev_owned_count = current_owned_count
        return False
