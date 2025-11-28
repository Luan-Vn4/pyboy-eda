from src.events.event_bus import EventBus
from src.events.handlers.event_handler import EventHandler
from src.events.models.pokemon_seen_event import PokemonSeenEvent
from src.pokemon_sumarizer import PokemonSumarizer


class PokemonSeenEventHandler(EventHandler[PokemonSeenEvent]):

    def __init__(
        self, event_bus: EventBus, pokemon_sumarizer: PokemonSumarizer
    ) -> None:
        super().__init__(event_bus, PokemonSeenEvent)
        self.pokemon_sumarizer = pokemon_sumarizer
        self.event_bus.subscribe(PokemonSeenEvent, self)

    def handle_event(self, event: PokemonSeenEvent) -> None:
        self.pokemon_sumarizer.increment_pokemon_seen()

