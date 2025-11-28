from src.events.models.event import Event


class PokemonCaughtEvent(Event[None]):
    @property
    def id(self) -> str:
        return "pokemon_caught"

    @property
    def data(self) -> None:
        return None

