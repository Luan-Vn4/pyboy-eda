from src.events.event_bus import EventBus
from src.events.handlers.event_handler import EventHandler
from src.events.models.battle_event import BattleEvent
from src.pokemon_sumarizer import PokemonSumarizer


class BattleEventHandler(EventHandler[BattleEvent]):

    def __init__(
        self, event_bus: EventBus, pokemon_sumarizer: PokemonSumarizer
    ) -> None:
        super().__init__(event_bus, BattleEvent)
        self.pokemon_sumarizer = pokemon_sumarizer
        self.event_bus.subscribe(BattleEvent, self)

    def handle_event(self, event: BattleEvent) -> None:
        self.pokemon_sumarizer.increment_battles_count()
