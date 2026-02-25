import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from ml.narrative import BayesianNetwork, SURGEON_EVENT_NETWORK
from ml.agents import TeamMember
from core.rng import WorldRNG

def test_ml_logic():
    rng = WorldRNG(42)

    # Test Bayesian Network
    bn = BayesianNetwork(SURGEON_EVENT_NETWORK)
    has_complication = True
    admin_pressure = bn.evaluate("admin_pressure", [has_complication], rng)
    print(f"Admin pressure given complication: {admin_pressure}")

    # Test Markov Chain
    member = TeamMember("Sarah Kim", "Anesthesiologist", "authority")
    print(f"Initial mood: {member.mood_chain.current_state}")
    for i in range(5):
        mood = member.update_mood(rng, event_impact=-1.0)
        print(f"Transition {i+1} mood after negative event: {mood}")

    print("ML logic tests passed!")

if __name__ == "__main__":
    try:
        test_ml_logic()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
