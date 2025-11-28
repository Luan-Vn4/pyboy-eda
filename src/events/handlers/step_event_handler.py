from src.events.event_bus import EventBus
from src.events.handlers.event_handler import EventHandler
from src.events.models.step_event import StepEvent
from src.pokemon_sumarizer import PokemonSumarizer


class StepEventHandler(EventHandler[StepEvent]):

    def __init__(
        self, event_bus: EventBus, pokemon_sumarizer: PokemonSumarizer
    ) -> None:
        super().__init__(event_bus, StepEvent)
        self.pokemon_sumarizer = pokemon_sumarizer
        self.event_bus.subscribe(StepEvent, self)

    def handle_event(self, event: StepEvent) -> None:
        self.pokemon_sumarizer.increment_steps_count()
