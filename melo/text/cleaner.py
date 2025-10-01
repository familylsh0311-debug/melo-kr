
# KR-only cleaner that returns (norm_text, phones, tones, word2ph)
import re
def _kr_g2p_tokens(text: str):
    try:
        from g2pkk import G2p
        g2p = G2p(); ph = g2p(text)
        return [t for t in re.split(r"\s+", ph.strip()) if t]
    except Exception:
        return [ch for ch in text if not ch.isspace()]
def clean_text(text: str, language: str = 'KR'):
    lang = (language or '').upper()
    if lang in ('KR','KO','KOREAN'):
        try:
            from . import korean as _kr
            if hasattr(_kr, "clean_text"):
                out = _kr.clean_text(text)
                if isinstance(out, (list, tuple)) and len(out) == 4:
                    return out
        except Exception:
            pass
        norm = (text or "").strip()
        phones = _kr_g2p_tokens(norm)
        tones  = ['0'] * len(phones)
        word2ph = [len(phones)] if phones else [0]
        return norm, ' '.join(phones), ' '.join(tones), word2ph
    norm = (text or "").strip()
    phones = [ch for ch in norm if not ch.isspace()]
    tones  = ['0'] * len(phones)
    word2ph = [len(phones)] if phones else [0]
    return norm, ' '.join(phones), ' '.join(tones), word2ph
