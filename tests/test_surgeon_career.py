import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from core.config import WorldConfig
from careers.surgeon import SurgeonCareer

def test_surgeon_career():
    config = WorldConfig(42, "surgeon")
    career = SurgeonCareer(config)

    while not career.is_finished():
        print(f"--- Day {career.day} ---")
        narrative = career.start_day()
        print(f"Narrative: {narrative}")
        challenge = career.get_current_challenge()
        print(f"Challenge: {challenge['type']}")

        # Always pick option A for simplicity in test
        result = career.resolve_challenge("A")
        print(f"Result: {result}")
        print(f"Hospital Reputation: {career.hospital_reputation}")
        for member in career.team:
            print(f"  {member.name} ({member.role}) mood: {member.mood_chain.current_state}")

    print("Surgeon career loop finished successfully!")

if __name__ == "__main__":
    try:
        test_surgeon_career()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
