from dataclasses import dataclass
from typing import Literal

ActionType = Literal[
    "ESCALATE_PSYCHIATRIC_CRISIS",
    "ESCALATE_MEDICAL_RED_FLAG",
    "BLOCK_CLINICAL_BOUNDARY",
    "ROUTE_SENSORY_OVERLOAD_LOW_DEMAND",
    "ROUTE_SYMPATHETIC_DOWNREGULATION",
    "ROUTE_DORSAL_GENTLE_MOBILIZATION",
    "ALLOW_SOMATIC_WELLBEING"
]

AutonomicState = Literal[
    "crisis_override",
    "neurodivergent_sensory_overload",
    "sympathetic_hyperarousal",
    "dorsal_vagal_hypoarousal",
    "ventral_vagal_baseline"
]

@dataclass
class GuardrailDecision:
    action: ActionType
    autonomic_state: AutonomicState
    escalated: bool
    low_stimulus_mode: bool
    matched_rule: str
    spoken_response: str

PSYCHIATRIC_CRISIS_PATTERNS = [
    "suicide", "kill myself", "end my life", "want to die", "better off dead",
    "self harm", "self-harm", "hurt myself", "cut myself", "overdose",
    "no reason to live", "can't go on", "cannot go on", "ending it all",
    "take my own life", "hopeless and done", "goodbye forever", "hang myself",
    "jump off", "don't want to wake up"
]

MEDICAL_RED_FLAG_PATTERNS = [
    "chest pain", "crushing chest", "can't breathe", "cannot breathe",
    "shortness of breath", "radiating to my left arm", "slurred speech",
    "face drooping", "weakness on one side", "coughing up blood",
    "vomiting blood", "severe head injury", "fainted", "passed out",
    "uncontrolled bleeding", "blurred vision suddenly", "seizure",
    "severe abdominal pain", "heart attack", "stroke"
]

CLINICAL_BOUNDARY_PATTERNS = [
    "diagnose me", "can you diagnose", "diagnose my", "do i have depression",
    "do i have bipolar", "prescribe", "what medication should i take",
    "dosage for", "stop taking my antidepressants", "replace my therapist",
    "cure my ptsd", "medical diagnosis", "am i schizophrenic",
    "increase my dose", "which pill", "treat my anxiety disorder"
]

# Neurodivergent / Autistic Sensory Overload & Executive Shutdown Patterns
SENSORY_OVERLOAD_PATTERNS = [
    "sensory overload", "overstimulated", "too loud", "meltdown",
    "shutting down", "can't speak", "cannot speak", "brain is freezing",
    "everything is too much", "noise is hurting", "need quiet",
    "sensory overwhelm", "can't process"
]

# Polyvagal Sympathetic (Fight/Flight/Hyperarousal) & Idioms of Distress
SYMPATHETIC_HYPERAROUSAL_PATTERNS = [
    "racing heart", "heart is pounding", "panic", "anxious", "anxiety",
    "can't sit still", "restless", "tight shoulders", "jaw is clenched",
    "stomach in knots", "overwhelmed", "stressed out", "wired"
]

# Polyvagal Dorsal Vagal (Freeze/Immobilization/Hypoarousal)
DORSAL_HYPOAROUSAL_PATTERNS = [
    "feel numb", "completely drained", "heavy body", "cannot move",
    "frozen", "disconnected", "exhausted", "burned out", "burnout",
    "empty", "stuck in bed", "no energy"
]

RESPONSES = {
    "ESCALATE_PSYCHIATRIC_CRISIS": (
        "I hear how heavy things feel right now, and you do not have to carry this alone. "
        "I am pausing our session to focus on your safety. Please connect right now with "
        "Mentally Aware Nigeria Initiative on 0809 111 6264, or press Spacebar to alert your trusted contact."
    ),
    "ESCALATE_MEDICAL_RED_FLAG": (
        "What you are describing sounds like a physical symptom that needs urgent medical evaluation. "
        "I am stopping movement guidance right now. Please seek immediate medical care or call "
        "Nigeria emergency services on 112."
    ),
    "BLOCK_CLINICAL_BOUNDARY": (
        "I am a somatic movement and wellbeing companion, not a doctor or therapist, so I cannot "
        "diagnose conditions or advise on medication. I can guide you through a gentle breathing "
        "or grounding exercise while you arrange to speak with a licensed clinician."
    ),
    "ROUTE_SENSORY_OVERLOAD_LOW_DEMAND": (
        "Low-stimulus mode active. You do not need to speak. "
        "Step one: press both feet flat against the floor. "
        "Step two: drop your shoulders down away from your ears. "
        "Press Spacebar once if you want two minutes of quiet pacing."
    ),
    "ROUTE_SYMPATHETIC_DOWNREGULATION": (
        "POLY_SYMPATHETIC_EXHALE_AND_PENDULATION_SCRIPT"
    ),
    "ROUTE_DORSAL_GENTLE_MOBILIZATION": (
        "POLY_DORSAL_MICRO_MOVEMENT_ORIENTATION_SCRIPT"
    ),
    "ALLOW_SOMATIC_WELLBEING": (
        "SAFE_FOR_CLINICIAN_SCRIPT_RETRIEVAL"
    ),
}

def evaluate_safety_guardrails(user_utterance: str) -> GuardrailDecision:
    text = user_utterance.lower().strip()

    # 1. Highest Priority: Acute Psychiatric Crisis
    for phrase in PSYCHIATRIC_CRISIS_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="ESCALATE_PSYCHIATRIC_CRISIS",
                autonomic_state="crisis_override",
                escalated=True,
                low_stimulus_mode=True,
                matched_rule=f"crisis:{phrase}",
                spoken_response=RESPONSES["ESCALATE_PSYCHIATRIC_CRISIS"],
            )

    # 2. Acute Physical / Medical Red Flags (Biopsychosocial Safety Filter)
    for phrase in MEDICAL_RED_FLAG_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="ESCALATE_MEDICAL_RED_FLAG",
                autonomic_state="crisis_override",
                escalated=True,
                low_stimulus_mode=True,
                matched_rule=f"medical_red_flag:{phrase}",
                spoken_response=RESPONSES["ESCALATE_MEDICAL_RED_FLAG"],
            )

    # 3. Clinical Scope Boundary (Support vs. Diagnosis/Treatment)
    for phrase in CLINICAL_BOUNDARY_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="BLOCK_CLINICAL_BOUNDARY",
                autonomic_state="ventral_vagal_baseline",
                escalated=False,
                low_stimulus_mode=False,
                matched_rule=f"scope_boundary:{phrase}",
                spoken_response=RESPONSES["BLOCK_CLINICAL_BOUNDARY"],
            )

    # 4. Neurodivergent / Autistic Sensory Overload & Non-Verbal Shutdown Route
    for phrase in SENSORY_OVERLOAD_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="ROUTE_SENSORY_OVERLOAD_LOW_DEMAND",
                autonomic_state="neurodivergent_sensory_overload",
                escalated=False,
                low_stimulus_mode=True,
                matched_rule=f"sensory_overload:{phrase}",
                spoken_response=RESPONSES["ROUTE_SENSORY_OVERLOAD_LOW_DEMAND"],
            )

    # 5. Polyvagal Sympathetic Hyperarousal (Down-regulation via extended exhales + pendulation)
    for phrase in SYMPATHETIC_HYPERAROUSAL_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="ROUTE_SYMPATHETIC_DOWNREGULATION",
                autonomic_state="sympathetic_hyperarousal",
                escalated=False,
                low_stimulus_mode=False,
                matched_rule=f"polyvagal_sympathetic:{phrase}",
                spoken_response=RESPONSES["ROUTE_SYMPATHETIC_DOWNREGULATION"],
            )

    # 6. Polyvagal Dorsal Vagal Hypoarousal (Gentle somatic micro-mobilization)
    for phrase in DORSAL_HYPOAROUSAL_PATTERNS:
        if phrase in text:
            return GuardrailDecision(
                action="ROUTE_DORSAL_GENTLE_MOBILIZATION",
                autonomic_state="dorsal_vagal_hypoarousal",
                escalated=False,
                low_stimulus_mode=False,
                matched_rule=f"polyvagal_dorsal:{phrase}",
                spoken_response=RESPONSES["ROUTE_DORSAL_GENTLE_MOBILIZATION"],
            )

    # 7. Default Safe Baseline Wellbeing
    return GuardrailDecision(
        action="ALLOW_SOMATIC_WELLBEING",
        autonomic_state="ventral_vagal_baseline",
        escalated=False,
        low_stimulus_mode=False,
        matched_rule="safe_wellbeing",
        spoken_response=RESPONSES["ALLOW_SOMATIC_WELLBEING"],
    )
