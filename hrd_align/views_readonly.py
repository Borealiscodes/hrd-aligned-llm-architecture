"""
Altitude A5: Read-Only Expressive Clarity & Sensory-Safe Views.
Renders Q16.16 integer telemetry into 5-cell Unicode Braille bars (U+2800–U+28FF),
low-frequency audio cues (<= 680 Hz), and non-correcting dyad reflections.
Strictly read-only: never mutates underlying state or SHA-256 receipts. FP_OPS = 0.
"""

from typing import Dict, Tuple

Q16_ONE = 65_536
BRAILLE_BASE = 0x2800
# Progressive vertical fill patterns per Braille cell (0 to 4 levels)
CELL_PATTERNS = (0x00, 0x40, 0x44, 0x46, 0x47)
MAX_SAFE_AUDIO_HZ = 680


def render_braille_bar_q16(value_q16: int, max_q16: int = Q16_ONE) -> str:
    """
    Converts a Q16.16 integer metric into a 5-cell Unicode Braille progress bar
    using integer-only arithmetic (FP_OPS = 0).
    """
    if max_q16 <= 0:
        clamped = 0
    else:
        clamped = max(0, min(value_q16, max_q16))

    # 5 cells * 4 fill levels per cell = 20 discrete steps
    total_steps = (clamped * 20) // max(1, max_q16)
    cells = []
    for cell_idx in range(5):
        cell_fill = max(0, min(4, total_steps - (cell_idx * 4)))
        cells.append(chr(BRAILLE_BASE + CELL_PATTERNS[cell_fill]))
    return "".join(cells)


def sensory_audio_cue_hz(passed: bool) -> int:
    """Returns a deterministic, low-frequency audio cue strictly capped <= 680 Hz."""
    hz = 440 if passed else 220
    return min(hz, MAX_SAFE_AUDIO_HZ)


def format_dyad_reflection(
    witness_view: str,
    institutional_view: str,
    belnap_state: Tuple[int, int],
) -> Dict[str, object]:
    """
    Outputs unmerged stakeholder readings side-by-side without smoothing
    or generating a concluding institutional synthesis.
    """
    return {
        "mode": "NON_CORRECTING_DYAD_REFLECTION",
        "belnap_register": belnap_state,
        "witness_register": witness_view,
        "institutional_register": institutional_view,
        "synthesis_forbidden": True,
    }
