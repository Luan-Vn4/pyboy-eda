from dataclasses import dataclass
from src.events.models.event import Event


@dataclass
class MoneyEventData:
    total_money: int
    earned: int | None
    lost: int | None


class MoneyEvent(Event[MoneyEventData]):
    def __init__(self, total_money: int, earned: int | None, lost: int | None):
        self._total_money = total_money
        self._earned = earned
        self._lost = lost

    @property
    def id(self) -> str:
        return "money"

    @property
    def data(self) -> MoneyEventData:
        return MoneyEventData(
            total_money=self._total_money,
            earned=self._earned,
            lost=self._lost,
        )
