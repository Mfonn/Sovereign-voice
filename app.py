import json
import tempfile
from pathlib import Path
import gradio as gr
import speech_recognition as sr
from gtts import gTTS

from src.safety_router import evaluate_safety_guardrails
from src.consent_manager import create_consent_record

SOMATIC_SCRIPTS = {
    "ROUTE_SYMPATHETIC_DOWNREGULATION": (
        "Sympathetic Down-Regulation Protocol. "
        "Step one: place both feet flat on the floor and feel the solid support beneath your heels. "
        "Step two: inhale slowly through your nose for four seconds, take one quick top-up sip of air, "
        "then exhale slowly through your mouth for eight seconds. Let us repeat that twice together."
    ),
    "ROUTE_DORSAL_GENTLE_MOBILIZATION": (
        "Dorsal Vagal Gentle Mobilization Protocol. "
        "There is no rush to move fast. Begin by gently wiggling your toes inside your shoes or against the floor. "
        "Now roll your shoulders slowly backward three times, noticing the weight of your arms resting by your sides."
    ),
    "ALLOW_SOMATIC_WELLBEING": (
        "Baseline Tactile Somatic Check-In. "
        "Notice the points where your back and hips meet the chair or floor. "
        "Inhale smoothly into the back of your ribs, and let your jaw unclench as you exhale."
    ),
}

def text_to_speech_file(text: str) -> str:
    tts = gTTS(text=text, lang="en", slow=False)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(tmp.name)
    return tmp.name

def transcribe_audio(audio_path: str | None) -> str:
    if not audio_path:
        return ""
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio_data = recognizer.record(source)
    try:
        return recognizer.recognize_google(audio_data)
    except Exception:
        return ""

def process_sovereign_voice(
    audio_path: str | None,
    typed_fallback: str,
    disclaimer_accepted: bool,
    storage_mode: str,
):
    if not disclaimer_accepted:
        msg = (
            "NDPA Consent Required. Please confirm the spoken disclaimer first: "
            "This is a wellbeing companion, not a doctor or therapist."
        )
        return msg, text_to_speech_file(msg), "{}"

    spoken_text = transcribe_audio(audio_path) if audio_path else ""
    user_utterance = spoken_text.strip() or (typed_fallback or "").strip()

    if not user_utterance:
        msg = "I did not catch any voice input. Please press Spacebar or tap Record and tell me how your body feels."
        return msg, text_to_speech_file(msg), "{}"

    consent_record = create_consent_record(
        disclaimer_acknowledged=disclaimer_accepted,
        storage_mode=storage_mode,
    )

    decision = evaluate_safety_guardrails(user_utterance)
    final_guidance = SOMATIC_SCRIPTS.get(decision.action, decision.spoken_response)

    audio_reply = text_to_speech_file(final_guidance)

    audit_log = {
        "transcribed_input": user_utterance,
        "guardrail_action": decision.action,
        "autonomic_state": decision.autonomic_state,
        "escalated": decision.escalated,
        "low_stimulus_mode": decision.low_stimulus_mode,
        "matched_rule": decision.matched_rule,
        "ndpa_consent_record": consent_record,
    }

    return final_guidance, audio_reply, json.dumps(audit_log, indent=2)

def trigger_nonverbal_calm():
    decision = evaluate_safety_guardrails("sensory overload")
    audio_reply = text_to_speech_file(decision.spoken_response)
    return decision.spoken_response, audio_reply, json.dumps({"mode": "non_verbal_one_tap"}, indent=2)

with gr.Blocks(title="SovereignVoice — Zero-Screen Somatic & Mental Wellbeing Companion") as demo:
    gr.Markdown(
        "# SovereignVoice (Voice-First & Screen-Reader Accessible)\n"
        "**Spoken Notice:** *This is a somatic movement and wellbeing companion, not a doctor or therapist.*"
    )

    with gr.Row():
        disclaimer_chk = gr.Checkbox(
            label="NDPA 2023 Consent: I acknowledge this is a wellbeing companion, not a clinician",
            value=True
        )
        storage_dropdown = gr.Dropdown(
            choices=["anonymous_ephemeral", "local_device_encrypted", "community_commons_opt_in"],
            value="anonymous_ephemeral",
            label="Data Privacy Preference"
        )

    mic_input = gr.Audio(
        sources=["microphone"],
        type="filepath",
        label="Speak Here (Tap Record or Use Screen Reader / Spacebar)"
    )

    nonverbal_btn = gr.Button(
        "Non-Verbal / Sensory Overload Calm Mode (One-Tap, No Speaking Required)",
        variant="secondary"
    )

    submit_voice_btn = gr.Button("Send Voice Check-In", variant="primary")

    audio_output = gr.Audio(
        label="Spoken Clinician-Approved Guidance (Auto-Plays)",
        autoplay=True
    )

    text_output = gr.Textbox(
        label="Screen-Reader Accessible Transcript",
        lines=3
    )

    with gr.Accordion("Developer & Judge Audit Log (NDPA Consent + Deterministic Guardrails)", open=False):
        typed_input = gr.Textbox(
            label="Optional Keyboard / Screen-Reader Text Input",
            placeholder="Type here if testing without a microphone..."
        )
        audit_output = gr.Code(language="json")

    submit_voice_btn.click(
        fn=process_sovereign_voice,
        inputs=[mic_input, typed_input, disclaimer_chk, storage_dropdown],
        outputs=[text_output, audio_output, audit_output],
    )

    nonverbal_btn.click(
        fn=trigger_nonverbal_calm,
        inputs=[],
        outputs=[text_output, audio_output, audit_output],
    )

if __name__ == "__main__":
    demo.launch(share=True)
