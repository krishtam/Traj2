import pickle
import numpy as np
import sys
import os

# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from ml.narrative import BayesianNetwork, SURGEON_EVENT_NETWORK
from ml.agents import TeamMember

class SurgeonCareer:
    def __init__(self, config):
        self.config = config
        self.rng = config.rng
        self.day = 1
        self.hospital_reputation = config.hospital_reputation
        self.team = [
            TeamMember("Dr. Sarah Kim", "Anesthesiologist", "authority"),
            TeamMember("Dr. Alex Patel", "Resident", "dependency"),
            TeamMember("Nurse James", "Nurse", "gatekeeper")
        ]

        model_path = "ml/models/patient_risk.pkl"
        if os.path.exists(model_path):
            with open(model_path, "rb") as f:
                self.patient_model = pickle.load(f)
        else:
            self.patient_model = None

        self.bn = BayesianNetwork(SURGEON_EVENT_NETWORK)
        self.history = []
        self.current_patient = None
        self.vitals = {"HR": 70, "BP_sys": 120, "BP_dia": 80, "O2": 98}
        self.admin_pressure = False
        self.total_days = 5

    def start_day(self):
        self.current_patient = self.get_patient_case()
        self.vitals = {
            "HR": 70 + self.rng.get_int(-5, 5),
            "BP_sys": self.current_patient["baseline_bp_sys"],
            "BP_dia": self.current_patient["baseline_bp_sys"] - 40,
            "O2": 98
        }

        had_complication = any(h.get("complication", False) for h in self.history if h.get("day") == self.day - 1)
        self.admin_pressure = self.bn.evaluate("admin_pressure", [had_complication], self.rng)

        return self.get_narrative()

    def get_patient_case(self):
        if self.patient_model:
            features = np.array([[
                0.8 if self.config.economy_state == "expansion" else (0.5 if self.config.economy_state == "stable" else 0.2),
                self.config.volatility,
                0.5,
                self.day / 5.0,
                self.config.signal_noise_level
            ]])
            preds = self.patient_model.predict(features)[0]
            patient = {
                "age": int(preds[0] * 60 + 30),
                "comorbidities": int(preds[1] * 3),
                "baseline_bp_sys": int(preds[2] * 40 + 100),
                "risk": preds[3],
                "expected_duration": int(preds[4] * 60 + 30)
            }
        else:
            patient = {
                "age": 50, "comorbidities": 1, "baseline_bp_sys": 120, "risk": 0.2, "expected_duration": 45
            }
        return patient

    def get_narrative(self):
        narratives = {
            1: "Day 1: Routine Cases. Stable bypass surgery. Focus on Signal Reading.",
            2: "Day 2: Unexpected valve issue discovered mid-surgery. Pressure Response required.",
            3: "Day 3: High-risk case. Elderly patient. Resource Allocation challenge.",
            4: "Day 4: Critical trauma emergency. Sequence Judgment required.",
            5: "Day 5: Final high-stakes surgery. Cumulative reputation determines complexity."
        }
        text = narratives.get(self.day, "Another day at the hospital.")
        if self.admin_pressure:
            text += " Admin is watching closely due to previous complications."
        return text

    def get_current_challenge(self):
        challenges = {
            1: {
                "type": "Signal Reading",
                "text": "The ECG shows a slight irregularity. How do you interpret it?",
                "options": {
                    "A": "It's just signal noise. Continue as planned. (Safe)",
                    "B": "It looks like a minor arrhythmia. Administer lidocaine. (Moderate)",
                    "C": "Early sign of heart block. Prepare for pacing. (Thorough)"
                }
            },
            2: {
                "type": "Pressure Response",
                "text": "The aortic valve is more damaged than expected. Options?",
                "options": {
                    "A": "Attempt a repair. (Moderate Risk, preserves native tissue)",
                    "B": "Full replacement with mechanical valve. (Standard)",
                    "C": "Abort and stabilize for later. (Safe but reputation hit)"
                }
            },
            3: {
                "type": "Resource Allocation",
                "text": "Surgical time is running low, but you found a minor leak.",
                "options": {
                    "A": "Push through and fix the leak. (Uses extra time)",
                    "B": "Ignore the minor leak to finish on time. (Risky outcome)",
                    "C": "Ask the resident to handle it while you close. (Team Trust test)"
                }
            },
            4: {
                "type": "Sequence Judgment",
                "text": "Multiple bleeders found. Which one do you address first?",
                "options": {
                    "A": "Control the aortic root first. (Standard procedure)",
                    "B": "Address the distal vessels. (Alternative)",
                    "C": "Immediate massive transfusion while exploring. (Emergency protocol)"
                }
            },
            5: {
                "type": "Final Decision",
                "text": "Final complication arises. Stay calm.",
                "options": {
                    "A": "Standard protocol. (Safe)",
                    "B": "Innovative technique. (High Reward)",
                    "C": "Consult the full team. (Highest trust required)"
                }
            }
        }
        return challenges.get(self.day)

    def resolve_challenge(self, choice):
        challenge = self.get_current_challenge()
        # Simplified resolution logic
        success = True
        complication = False
        impact = 0

        if choice == "A":
            success = self.rng.get_float() > 0.1
            complication = self.rng.get_float() < 0.1
            impact = 5
        elif choice == "B":
            success = self.rng.get_float() > 0.2
            complication = self.rng.get_float() < 0.2
            impact = 10
        elif choice == "C":
            success = self.rng.get_float() > 0.3
            complication = self.rng.get_float() < 0.3
            impact = 15

        if not success:
            self.hospital_reputation -= 15
            event_impact = -1.0
        else:
            self.hospital_reputation += impact
            event_impact = 1.0

        for member in self.team:
            member.update_mood(self.rng, event_impact)

        self.history.append({
            "day": self.day,
            "type": challenge["type"],
            "choice": choice,
            "success": success,
            "complication": complication
        })

        self.day += 1
        return {"success": success, "complication": complication, "reputation_change": impact if success else -15}

    def is_finished(self):
        return self.day > self.total_days
