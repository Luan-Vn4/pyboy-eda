from src.events.models.event import Event


class PokemonSeenEvent(Event[None]):
    @property
    def id(self) -> str:
        return "pokemon_seen"

    @property
    def data(self) -> None:
        return None

