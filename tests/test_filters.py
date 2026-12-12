"""F14: AI-written text pasted into a prompt must not enter the voice corpus."""
import pytest

from callus.build_corpus import filter_reason, is_pasted_ai_markup

PASTED = [
    "Summary\n\nRevisé y dejé por escrito una segunda opinión sobre tus 3 preguntas.",
    "**Resumen ejecutivo**\n\nEl diseño es razonable y la implementación base está limpia.",
    "# Proyecto — Sesión continuada\n\n## Antes de tocar nada\n\n1. Leer en este orden.",
    "## Estado del módulo\n\nEl módulo quedó desplegado y las pruebas pasan en local.",
    "Ver la cita F:docs/brief.md para el detalle del cambio propuesto en la API.",
    "Mi propuesta es esta:\n```\nPOST /v1/publish\n```\ny después vemos.",
    "Confirmo **single chunk** por ahora y **schema** como mapping, no lista plana.",
    "| Decisión | Confirmación |\n|---|---|\n| UI-10 | binding |",
    "Lo que dejo abierto — y es decisión tuya — es el índice de la memoria.",
    "resumen hay que cambiar, dice esto ahora:\n\t•\tRelevamientos con drones\n\t•\tModelado digital",
    "Idea → correcta. Alcance → acotado. Riesgo bajo en general para el cambio.",
]

HUMAN = [
    "Eh, mirá, el plazo de la oferta no puede ser de 120 días. O sea, ponele 15 días "
    "como mucho. Y lo otro, sacale nomás la nota del final, porque no suma nada y "
    "confunde al que la lee.",
    "Te cuento lo que me acuerdo de la reunión de hoy. Recién salgo. Están muy "
    "interesados, vieron la plataforma y justo compraron otra parecida, pero es más "
    "bien un programa cerrado que no se conecta con nada.",
    "1. en objetivos figura uno solo pero en realidad son dos: medir el módulo de la "
    "subrasante y sacar el número estructural 2. fijate cómo llama el manual al "
    "parámetro, y si hace falta lo cambiamos en la tabla",
    "Sí, justamente el cliente me pide corregir la sección seis, igual que pide los "
    "términos de referencia. Podés hacer la verificación antes de tocar nada si te parece, pero revisalo.",
    "Handoff para la revisión de mañana. lo que hice fue armar un archivo nuevo para que "
    "veas cómo quedaron los perfiles. fijate si el resultado todavía funciona y decime.",
    "El tramo va de la ciudad → al puerto y lo **urgente** es la topografía, porque "
    "sin eso no podemos cerrar el cómputo ni mandar la propuesta antes del viernes.",
]


@pytest.mark.parametrize("text", PASTED)
def test_pasted_ai_text_is_rejected(text):
    assert is_pasted_ai_markup(text)


@pytest.mark.parametrize("text", HUMAN)
def test_typed_or_dictated_text_passes(text):
    assert not is_pasted_ai_markup(text)
    assert filter_reason(text) is None


def test_filter_reason_names_f14():
    assert filter_reason(PASTED[0]) == "F14_pasted_ai_markup"
