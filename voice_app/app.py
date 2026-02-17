"""Kenonz Spraaknotitie App - Hoofd applicatie."""

import streamlit as st
from config import CUSTOM_CSS, get_openai_api_key
from transcribe import transcribe_audio
from analyze import analyze_transcript


def main():
    st.set_page_config(
        page_title="Kenonz - Spraaknotitie",
        page_icon="\U0001f399\ufe0f",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    # Custom CSS
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # Header
    st.markdown(
        """
        <div class="kenonz-header">
            <h1>\U0001f399\ufe0f Kenonz Spraaknotitie</h1>
            <p>Niet lullen, maar poetsen.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # API key (stopt de app als deze ontbreekt)
    api_key = get_openai_api_key()

    # Audio input sectie
    st.markdown(
        '<div class="record-section">'
        "<h3>Spreek je memo in of upload een audiobestand</h3>"
        "</div>",
        unsafe_allow_html=True,
    )

    tab_record, tab_upload = st.tabs(["\U0001f3a4 Opnemen", "\U0001f4c1 Uploaden"])

    audio_data = None

    with tab_record:
        audio_rec = st.audio_input(
            "Druk op de microfoon om op te nemen",
            key="mic_input",
        )
        if audio_rec:
            audio_data = audio_rec

    with tab_upload:
        audio_upl = st.file_uploader(
            "Upload een audiobestand",
            type=["wav", "mp3", "m4a", "ogg", "webm", "mp4", "flac"],
            key="file_input",
        )
        if audio_upl:
            audio_data = audio_upl

    # Verwerking
    if audio_data is not None:
        st.audio(audio_data)

        if st.button(
            "\u2728 Verwerk memo", type="primary", use_container_width=True
        ):
            with st.status("Bezig met verwerken...", expanded=True) as status:
                st.write("\U0001f50a Stap 1/2: Audio transcriberen...")
                transcript = transcribe_audio(audio_data, api_key)

                st.write("\U0001f9e0 Stap 2/2: Tekst analyseren en structureren...")
                result = analyze_transcript(transcript, api_key)

                status.update(
                    label="\u2705 Verwerking compleet!",
                    state="complete",
                    expanded=False,
                )

            st.session_state["transcript"] = transcript
            st.session_state["result"] = result

    # Resultaten tonen
    if "result" in st.session_state:
        st.divider()

        st.markdown('<div class="output-card">', unsafe_allow_html=True)
        st.markdown(st.session_state["result"])
        st.markdown("</div>", unsafe_allow_html=True)

        with st.expander("\U0001f4dd Ruwe transcriptie bekijken"):
            st.text(st.session_state["transcript"])

        st.divider()
        st.subheader("\U0001f4e7 Klaar om te mailen")
        email_text = _format_for_email(st.session_state["result"])
        st.code(email_text, language=None)
        st.caption("Kopieer bovenstaande tekst en plak in je e-mail.")

        if st.button("\U0001f504 Nieuwe opname", use_container_width=True):
            for key in ["transcript", "result"]:
                st.session_state.pop(key, None)
            st.rerun()


def _format_for_email(markdown_result: str) -> str:
    """Converteer markdown output naar platte tekst voor e-mail."""
    lines = markdown_result.split("\n")
    email_lines = []
    for line in lines:
        if line.startswith("## "):
            header = line[3:]
            email_lines.append("")
            email_lines.append(header.upper())
            email_lines.append("-" * len(header))
        else:
            email_lines.append(line)
    return "\n".join(email_lines).strip()


if __name__ == "__main__":
    main()
