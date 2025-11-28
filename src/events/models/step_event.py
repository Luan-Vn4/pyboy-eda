from src.events.models.event import Event


class StepEvent(Event[None]):

    @property
    def id(self) -> str:
        return "step"

    @property
    def data(self) -> None:
        return None
