from typing import cast
from pyboy import PyBoyMemoryView  # type: ignore

from src.events.event_bus import EventBus
from src.events.models.pokemon_seen_event import PokemonSeenEvent
from src.typing.numbers import Byte


class DiscoveryDetector:
    MEM_SEEN_POKEDEX_START = 0xDC04
    MEM_SEEN_POKEDEX_END = 0xDC23
    POKEDEX_SIZE = 32  # 32 bytes = 256 Pokemon

    def __init__(self, event_bus: EventBus, memory: PyBoyMemoryView):
        self.prev_seen_count: int = 0
        self.memory = memory
        self.event_bus = event_bus

    def _count_seen_pokemon(self) -> int:
        """Count the number of Pokemon seen by counting set bits in Seen Pokedex region."""
        total_count = 0
        for i in range(self.POKEDEX_SIZE):
            byte_value = cast(Byte, self.memory[self.MEM_SEEN_POKEDEX_START + i])
            total_count += bin(byte_value).count("1")
        return total_count

    def detect_discovery(self) -> bool:
        current_seen_count = self._count_seen_pokemon()

        if current_seen_count > self.prev_seen_count:
            self.event_bus.publish(PokemonSeenEvent())
            self.prev_seen_count = current_seen_count
            return True

        self.prev_seen_count = current_seen_count
        return False

