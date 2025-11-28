from typing import Any, Type, cast, TypeVar

from src.events.handlers.event_handler import EventHandler
from src.events.models.event import Event


class EventBus:
    def __init__(self):
        self.listeners: dict[Type[Event[Any]], list[EventHandler[Event[Any]]]] = {}

    def subscribe[TEvent: Event[Any]](
        self, event_type: Type[TEvent], listener: EventHandler[TEvent]
    ) -> None:
        if event_type not in self.listeners:
            self.listeners[event_type] = []

        self.listeners[event_type].append(cast(EventHandler[Event[Any]], listener))

    def publish(self, event: Event[Any]) -> None:
        event_type = type(event)

        if event_type not in self.listeners:
            return

        for listener in self.listeners[event_type]:
            listener.handle_event(event)
