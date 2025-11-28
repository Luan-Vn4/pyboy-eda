from src.events.models.event import Event


class BattleEvent(Event[None]):
    @property
    def id(self) -> str:
        return "battle"

    @property
    def data(self) -> None:
        return None
