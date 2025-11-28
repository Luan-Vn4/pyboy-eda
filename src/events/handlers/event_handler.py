from abc import ABC
from typing import Any, Type, TYPE_CHECKING
from src.events.models.event import Event

if TYPE_CHECKING:
    from src.events.event_bus import EventBus


class EventHandler[TEvent: Event[Any]](ABC):

    def __init__(self, event_bus: "EventBus", event_type: Type[TEvent]) -> None:
        self.event_bus = event_bus
        self.event_type = event_type

    def handle_event(self, event: TEvent) -> None:
        """
        Handle the event. Should be implemented by the subclass.
        """
        ...
