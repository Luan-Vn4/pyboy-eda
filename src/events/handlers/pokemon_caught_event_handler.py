from src.events.event_bus import EventBus
from src.events.handlers.event_handler import EventHandler
from src.events.models.pokemon_caught_event import PokemonCaughtEvent
from src.pokemon_sumarizer import PokemonSumarizer


class PokemonCaughtEventHandler(EventHandler[PokemonCaughtEvent]):

    def __init__(
        self, event_bus: EventBus, pokemon_sumarizer: PokemonSumarizer
    ) -> None:
        super().__init__(event_bus, PokemonCaughtEvent)
        self.pokemon_sumarizer = pokemon_sumarizer
        self.event_bus.subscribe(PokemonCaughtEvent, self)

    def handle_event(self, event: PokemonCaughtEvent) -> None:
        self.pokemon_sumarizer.increment_pokemon_caught()

