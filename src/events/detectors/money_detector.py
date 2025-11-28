from typing import cast
from pyboy import PyBoyMemoryView  # type: ignore

from src.events.event_bus import EventBus
from src.events.models.money_event import MoneyEvent
from src.typing.numbers import Byte


class MoneyDetector:
    MEM_MONEY_START = 0xD573
    MEM_MONEY_END = 0xD575  # 3 bytes total

    def __init__(self, event_bus: EventBus, memory: PyBoyMemoryView):
        self.prev_money: int = 0
        self.memory = memory
        self.event_bus = event_bus
        # Initialize prev_money on first run
        self.prev_money = -1

    def _decode_money(self) -> int:
        """
        Decode money from 3 bytes stored as binary integer.
        Bytes are stored with most significant byte first (big-endian style).
        Example: For 2700, bytes are 0x00, 0x0A, 0x8C
        """
        byte1 = cast(Byte, self.memory[self.MEM_MONEY_START])
        byte2 = cast(Byte, self.memory[self.MEM_MONEY_START + 1])
        byte3 = cast(Byte, self.memory[self.MEM_MONEY_START + 2])

        # Combine bytes: byte3 is least significant, byte1 is most significant
        # Read as: byte3 | (byte2 << 8) | (byte1 << 16)
        money = byte3 | (byte2 << 8) | (byte1 << 16)

        return money

    def _already_initialized(self) -> bool:
        return self.prev_money != -1

    def detect_money(self) -> bool:
        current_money = self._decode_money()

        if not self._already_initialized():
            self.event_bus.publish(
                MoneyEvent(
                    total_money=current_money,
                    earned=None,
                    lost=None,
                )
            )
            self.prev_money = current_money
            return True
        elif current_money != self.prev_money:
            change_amount = current_money - self.prev_money

            self.event_bus.publish(
                MoneyEvent(
                    total_money=current_money,
                    earned=change_amount if change_amount > 0 else None,
                    lost=abs(change_amount) if change_amount < 0 else None,
                )
            )
            self.prev_money = current_money
            return True
        return False
