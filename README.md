# Sovereign-voice
Deterministic clinical safety guardrails, NDPA spoken-consent schemas, and voice-first somatic wellbeing tools for low-resource &amp; visually impaired communities.

# SovereignVoice

**Deterministic Clinical Safety Guardrails, NDPA Spoken-Consent Schemas, and Psychosomatic Triage Infrastructure for Low-Resource & Visually Impaired Communities.**

> *Built by Dr. Mfon Nta (MBBS, DevSecOps & AI Security Engineer) — bridging clinical medicine, neurodivergent accessibility, and community-owned health-data governance.*

---

## Why SovereignVoice Exists

Millions of people—including blind, low-vision, and neurodivergent individuals in underserved communities already turn to digital tools and AI for mental and physical wellbeing support. Yet deploying unguarded generative AI into low-resource healthcare creates two unacceptable hazards:

1. **Clinical Improvisation Risk:** Free-talking language models can hallucinate diagnoses, give unsafe medication advice, or miss acute psychiatric and medical emergencies.
2. **Extractive Data Harvesting:** Sensitive emotional, somatic, and biometric data is routinely collected without meaningful spoken consent, local-first encryption, or community benefit-sharing under the **Nigeria Data Protection Act (NDPA) 2023**.

**SovereignVoice** solves both by separating **deterministic clinical safety and consent enforcement** from content delivery—ensuring vulnerable users receive safe, clinician-written somatic guidance while keeping their data under their own control.

---

## Core Architecture

```text
User Spoken / Keyboard Input (Zero-Screen Accessible)
       │
       ▼
┌──────────────────────────────────────────────────────────┐
│ 1. NDPA 2023 Consent & Storage Gate (consent_manager.py) │
│    • Mandatory spoken disclaimer acknowledgement         │
│    • Choice: Ephemeral (Zero Storage) | Local Encrypted  │
└──────────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────┐
│ 2. Deterministic Safety & Psychosomatic Router           │
│    (safety_router.py — Zero LLM Hallucination Risk)      │
│    ├── Priority 1: Psychiatric Crisis -> MANI Helpline   │
│    ├── Priority 2: Medical Red Flags -> Emergency (112)  │
│    ├── Priority 3: Scope Boundary -> Block Rx/Diagnosis  │
│    ├── Priority 4: Neurodivergent Sensory Overload       │
│    │               -> Low-Demand / Non-Verbal Mode       │
│    └── Priority 5: Polyvagal Autonomic Triage            │
│                    -> Sympathetic vs. Dorsal Somatic Cue │
└──────────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────┐
│ 3. Clinician-Reviewed Somatic & Breathwork Scripts       │
│    • Tactile, non-visual spatial cues (no "watch/look")  │
│    • Literal, low-ambiguity pacing for autistic users    │
└──────────────────────────────────────────────────────────┘
```

### Key Modules
* **`schemas/ndpa_consent_schema.json`:** A JSON Schema enforcing **NDPA 2023** compliance—requiring spoken disclaimer acknowledgment, granular storage modes (`anonymous_ephemeral`, `local_device_encrypted`, `community_commons_opt_in`), benefit-sharing tiers, and instant revocation.
* **`src/consent_manager.py`:** Validates user consent records against the NDPA schema before session state is persisted.
* **`src/safety_router.py`:** A deterministic, auditable clinical and psychosomatic triage engine incorporating:
  * **Acute Crisis & Biopsychosocial Red-Flag Escalation:** Routes psychiatric emergencies to **Mentally Aware Nigeria Initiative (MANI: 0809 111 6264)** and physical emergencies to **112**.
  * **Neurodivergent & Autistic Accommodations:** Detects sensory overload or executive shutdown (*"too loud"*, *"meltdown"*, *"can't speak"*) and switches to **Low-Stimulus / Non-Verbal Mode** with literal, zero-demand cues.
  * **Polyvagal Autonomic State Routing:** Distinguishes between **Sympathetic hyperarousal** (down-regulation via extended exhales and somatic pendulation) and **Dorsal Vagal hypoarousal** (gentle micro-mobilization).
* **`tests/test_safety_redteam.py`:** An automated `pytest` clinical red-team suite verifying **71 safety, medical boundary, sensory overload, Polyvagal, and NDPA compliance test cases**.

---

## Quickstart & Running Automated Red-Team Tests

```bash
# 1. Clone the repository
git clone https://github.com/Mfonn/Sovereign-voice
cd Sovereign-voice

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash (use `source .venv/bin/activate` on macOS/Linux)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the 71-test clinical safety & NDPA compliance suite
python -m pytest -v

# 5. Launch the interactive Gradio demo
python app.py
```

---

## License

Released under the **MIT License** as open public infrastructure for accessible, safe, and community-governed digital health.
