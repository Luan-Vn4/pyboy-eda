from src.events.event_bus import EventBus
from src.events.handlers.event_handler import EventHandler
from src.events.models.money_event import MoneyEvent
from src.pokemon_sumarizer import PokemonSumarizer


class MoneyEventHandler(EventHandler[MoneyEvent]):

    def __init__(
        self, event_bus: EventBus, pokemon_sumarizer: PokemonSumarizer
    ) -> None:
        super().__init__(event_bus, MoneyEvent)
        self.pokemon_sumarizer = pokemon_sumarizer
        self.event_bus.subscribe(MoneyEvent, self)

    def handle_event(self, event: MoneyEvent) -> None:
        data = event.data
        self.pokemon_sumarizer.update_money(
            total_money=data.total_money,
            earned=data.earned,
            lost=data.lost,
        )
