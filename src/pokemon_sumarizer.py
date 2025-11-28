class PokemonSumarizer:

    def __init__(self) -> None:
        self.steps_count = 0
        self.battles_count = 0
        self.pokemon_caught_count = 0
        self.pokemon_seen_count = 0
        self.total_money = 0
        self.total_earned = 0
        self.total_lost = 0

    def increment_steps_count(self) -> None:
        self.steps_count += 1
        print(f"Passos: {self.steps_count}")

    def increment_battles_count(self) -> None:
        self.battles_count += 1
        print(f"Batalhas: {self.battles_count}")

    def increment_pokemon_caught(self) -> None:
        self.pokemon_caught_count += 1
        print(f"Pokemon capturados: {self.pokemon_caught_count}")

    def increment_pokemon_seen(self) -> None:
        self.pokemon_seen_count += 1
        print(f"Pokemon vistos: {self.pokemon_seen_count}")

    def update_money(
        self, total_money: int, earned: int | None, lost: int | None
    ) -> None:
        if earned is not None:
            self.total_earned += earned
            print(f"Ganhou: {self.total_earned} de dinheiro")
        if lost is not None:
            self.total_lost += lost
            print(f"Gastou: {self.total_lost} de dinheiro")
        self.total_money = total_money
        print(f"Total de dinheiro: {self.total_money}")

    def summarize(self) -> None:
        print(f"Total de passos: {self.steps_count}")
        print(f"Total de batalhas: {self.battles_count}")
        print(f"Total de Pokemon capturados: {self.pokemon_caught_count}")
        print(f"Total de Pokemon vistos: {self.pokemon_seen_count}")
        print(f"Total de dinheiro: {self.total_money}")
        print(f"Total ganho: {self.total_earned}")
        print(f"Total perdido: {self.total_lost}")
