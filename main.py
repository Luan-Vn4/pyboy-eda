from pathlib import Path
import sys
from pyboy import PyBoy  # type: ignore

from src.events.detectors.battle_detector import BattleDetector
from src.events.detectors.step_detector import StepDetector
from src.events.detectors.catch_detector import CatchDetector
from src.events.detectors.discovery_detector import DiscoveryDetector
from src.events.detectors.money_detector import MoneyDetector
from src.events.event_bus import EventBus
from src.events.handlers.step_event_handler import StepEventHandler
from src.events.handlers.battle_event_handler import BattleEventHandler
from src.events.handlers.pokemon_caught_event_handler import PokemonCaughtEventHandler
from src.events.handlers.pokemon_seen_event_handler import PokemonSeenEventHandler
from src.events.handlers.money_event_handler import MoneyEventHandler
from src.pokemon_sumarizer import PokemonSumarizer


ROM_PATH = "./roms/pokemon-gold.gbc"
SAVE_STATE_PATH = "./roms/pokemon-gold.gbc.state"


def main():
    try:
        pyboy = PyBoy(
            ROM_PATH,
            window="SDL2",
            scale=3,
            sound_emulated=True,
            sound_volume=100,
        )

        save_state_file = Path(SAVE_STATE_PATH)
        if save_state_file.exists():
            print(f"Loading save state from {SAVE_STATE_PATH}")
            with open(save_state_file, "rb") as f:
                pyboy.load_state(f)
            print("Save state loaded successfully!")
        else:
            print(f"No save state found at {SAVE_STATE_PATH}, starting fresh")

        event_bus = EventBus()
        pokemon_sumarizer = PokemonSumarizer()
        step_event_handler = StepEventHandler(event_bus, pokemon_sumarizer)
        battle_event_handler = BattleEventHandler(event_bus, pokemon_sumarizer)
        pokemon_caught_event_handler = PokemonCaughtEventHandler(
            event_bus, pokemon_sumarizer
        )
        pokemon_seen_event_handler = PokemonSeenEventHandler(
            event_bus, pokemon_sumarizer
        )
        money_event_handler = MoneyEventHandler(event_bus, pokemon_sumarizer)
        step_detector = StepDetector(event_bus, pyboy.memory)
        battle_detector = BattleDetector(event_bus, pyboy.memory)
        catch_detector = CatchDetector(event_bus, pyboy.memory)
        discovery_detector = DiscoveryDetector(event_bus, pyboy.memory)
        money_detector = MoneyDetector(event_bus, pyboy.memory)

        while pyboy.tick():
            step_detector.detect_step()
            battle_detector.detect_battle()
            catch_detector.detect_catch()
            discovery_detector.detect_discovery()
            money_detector.detect_money()

        pyboy.stop()

        print(f"Total de passos: {pokemon_sumarizer.steps_count}")
        print(f"Total de batalhas: {pokemon_sumarizer.battles_count}")
        print(f"Total de Pokemon capturados: {pokemon_sumarizer.pokemon_caught_count}")
        print(f"Total de Pokemon vistos: {pokemon_sumarizer.pokemon_seen_count}")
        print(f"Total de dinheiro: {pokemon_sumarizer.total_money}")
        print(f"Total ganho: {pokemon_sumarizer.total_earned}")
        print(f"Total perdido: {pokemon_sumarizer.total_lost}")
    except FileNotFoundError:
        print(f"ERRO: Arquivo ROM não encontrado no caminho especificado: {ROM_PATH}")
        sys.exit(1)


if __name__ == "__main__":
    main()
