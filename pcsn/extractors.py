import requests
import json
import re

class LLMBasedExtractor:
    def __init__(self, model="llama3:8b"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"
    
    def extract(self, text: str):
        # Opzionale: correzioni note (scommenta se necessario)
        # text = text.replace("quadagna", "guadagna")
        
        prompt = f"""
Estrai da questa frase UNA tripla (soggetto, attributo, valore) in JSON.
Ignora errori di battitura, punteggiatura o forme non standard.
- Soggetto: nome dell'entità (es. "giovanni", "cielo", "marco").
- Attributo: 
    - usa "reddito" per guadagni,
    - "colore" per colori,
    - "età" per anni,
    - "stato" per aggettivi, qualità o condizioni (es. "bravo", "pirla", "felice").
- Valore: solo il valore, senza unità.

Esempi:
- "giovanni è bravo" → {{"s": "giovanni", "a": "stato", "v": "bravo"}}
- "il cielo è verde" → {{"s": "cielo", "a": "colore", "v": "verde"}}
- "anna ha 30 anni" → {{"s": "anna", "a": "età", "v": "30"}}
- "marco guadagna 2000 euro" → {{"s": "marco", "a": "reddito", "v": "2000"}}

Frase: "{text}"
Risposta (solo JSON, nient'altro):
"""
        try:
            response = requests.post(self.url, json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,  # Aumentato per gestire meglio aggettivi
                    "num_predict": 80,
                    "stop": ["\n\n", "Frase:", "Esempi:", "→"]
                }
            }, timeout=12)
            
            if response.status_code != 200:
                return []
            
            output = response.json().get("response", "").strip()
            
            # Estrai il primo JSON valido
            match = re.search(r'\{[^}]*\}', output)
            if not match:
                return []
            
            try:
                data = json.loads(match.group())
                s = (data.get("s") or data.get("subject") or data.get("soggetto") or "").strip()
                a = (data.get("a") or data.get("attribute") or data.get("attributo") or "").strip()
                v = (data.get("v") or data.get("value") or data.get("valore") or "").strip()
                
                if s and a and v:
                    return [{"subject": s, "attr": a, "value": str(v)}]
            except json.JSONDecodeError:
                pass
        except Exception:
            pass
        return []