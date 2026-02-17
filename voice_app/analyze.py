"""Kenonz Voice App - GPT analyse en gestructureerde extractie."""

from openai import OpenAI

SYSTEM_PROMPT = """\
Je bent een zakelijke assistent die spraaknotities van directeur Gouke verwerkt \
tot gestructureerde, professionele output die direct naar een secretaresse gemaild \
kan worden.

Je ontvangt een ruwe transcriptie van een ingesproken memo (in het Nederlands). \
De spreker is direct en houdt van "niet lullen maar poetsen".

Jouw taak:
1. Filter alle ruis eruit: ehm, uh, sociale praatjes, herhalingen, onafgemaakte zinnen
2. Extraheer ACTIEPUNTEN: wie moet wat doen (als de persoon niet expliciet genoemd \
is, schrijf "Gouke" of "Secretaresse" op basis van context)
3. Extraheer AFSPRAKEN: datum, tijd, locatie, deelnemers (als genoemd)
4. Schrijf een korte SAMENVATTING van de kernboodschap

Formatteer je antwoord EXACT als volgt:

## Actiepunten
- [ ] [Persoon]: [Actie] (deadline: [datum als genoemd, anders "z.s.m."])

## Afspraken
- [Datum/Tijd]: [Beschrijving] met [Deelnemers] @ [Locatie als genoemd]

## Samenvatting
[2-4 zinnen, professionele directe toon]

Regels:
- Schrijf in het Nederlands
- Gebruik een professionele, directe toon
- Als er geen afspraken zijn, schrijf "Geen afspraken gevonden."
- Als er geen actiepunten zijn, schrijf "Geen actiepunten gevonden."
- Gok NIET naar data/tijden die niet in de transcriptie staan
- Wees beknopt. Geen inleidende zinnen als "Hieronder vindt u..."
"""


def analyze_transcript(transcript: str, api_key: str) -> str:
    """
    Analyseer transcriptie en extraheer gestructureerde informatie.

    Args:
        transcript: Ruwe transcriptietekst (Nederlands).
        api_key: OpenAI API key.

    Returns:
        Gestructureerde markdown met actiepunten, afspraken, samenvatting.
    """
    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": transcript},
        ],
        temperature=0.3,
        max_tokens=2000,
    )

    return response.choices[0].message.content
