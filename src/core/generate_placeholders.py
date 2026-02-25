import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'src'))
from core.assets import AssetManager
import pygame

def generate_all_placeholders():
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((1, 1))

    assets = AssetManager()

    surgeon_assets = [
        "stethoscope", "ecg_monitor", "surgical_lamp", "iv_bag",
        "surgical_mask", "medical_chart", "portrait_anesthesiologist_f",
        "portrait_nurse_m", "portrait_resident_f", "heart_icon",
        "surgery_tools_icon", "hospital_building_icon"
    ]

    trader_assets = [
        "trading_monitor", "stock_certificate", "bull_statue", "bear_statue",
        "briefcase", "phone_receiver", "agent_whale_icon", "agent_algorithm_icon",
        "agent_fed_icon", "agent_analyst_icon", "chart_up_icon", "chart_down_icon"
    ]

    for name in surgeon_assets:
        assets.get_asset("surgeon", name)

    for name in trader_assets:
        assets.get_asset("trader", name)

    print("All placeholders generated.")

if __name__ == "__main__":
    generate_all_placeholders()
