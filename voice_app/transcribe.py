"""Kenonz Voice App - Whisper transcriptie wrapper."""

from openai import OpenAI


def transcribe_audio(audio_data, api_key: str, language: str = "nl") -> str:
    """
    Transcribeer audio via OpenAI Whisper API.

    Args:
        audio_data: File-like object (van st.audio_input of st.file_uploader).
        api_key: OpenAI API key.
        language: ISO taalcode. Default 'nl' voor Nederlands.

    Returns:
        Getranscribeerde tekst.
    """
    client = OpenAI(api_key=api_key)

    if hasattr(audio_data, "read"):
        audio_bytes = audio_data.read()
    else:
        audio_bytes = audio_data

    # Bepaal bestandsnaam op basis van type
    name = getattr(audio_data, "name", "recording.wav")
    if not name:
        name = "recording.wav"

    transcript = client.audio.transcriptions.create(
        model="whisper-1",
        file=(name, audio_bytes),
        language=language,
        response_format="text",
    )

    return transcript
