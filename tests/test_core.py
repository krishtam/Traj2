import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from core.rng import WorldRNG
from core.config import WorldConfig
from core.assets import AssetManager
import pygame

def test_core():
    # Pygame needs a display for some image operations, but we can use a dummy video driver
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((1, 1)) # Set a tiny video mode for convert_alpha()

    seed = 42
    rng = WorldRNG(seed)
    val1 = rng.get_int(0, 100)

    rng2 = WorldRNG(seed)
    val2 = rng2.get_int(0, 100)

    assert val1 == val2
    print(f"RNG determinism passed: {val1}")

    config = WorldConfig(seed, "surgeon")
    assert config.career == "surgeon"
    print(f"Config setup passed: {config.economy_state}")

    assets = AssetManager()
    placeholder = assets.get_asset("surgeon", "test_icon")
    assert placeholder is not None
    assert os.path.exists("assets/surgeon/test_icon.png")
    print("Asset manager placeholder generation passed.")

    print("All core tests passed!")

if __name__ == "__main__":
    try:
        test_core()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
