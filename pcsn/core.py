class PCSN:
    def __init__(self, extractor=None):
        from .extractors import LLMBasedExtractor
        self.state = {}
        self.extractor = extractor or LLMBasedExtractor()

    def ingest(self, text: str):
        """Ingestisce un testo e aggiorna lo stato con fatti estratti da un LLM."""
        facts = self.extractor.extract(text)
        for fact in facts:
            subject = fact.get("subject", "unknown")
            attr = fact.get("attr", "unknown")
            value = fact.get("value", "")
            if subject not in self.state:
                self.state[subject] = {}
            self.state[subject][attr] = value

    def query(self, question: str) -> str:
        """Risponde a una domanda basandosi sullo stato attuale."""
        q = question.lower().strip()
        
        # Trova il soggetto (qualsiasi entità nello stato presente nella domanda)
        subject = None
        for s in self.state:
            if s.lower() in q:
                subject = s
                break
        if not subject or subject not in self.state:
            return "non so"
        
        state = self.state[subject]
        
        # --- Regole per attributi specifici ---
        if "colore" in q:
            return state.get("colore", "non so")
        if "età" in q or "anni" in q:
            return state.get("età", "non so")
        if "reddito" in q or "guadagna" in q:
            return state.get("reddito", "non so")
        if "lavoro" in q or "contratto" in q:
            return state.get("lavoro", "non so")
        if "rate" in q:
            return state.get("rate_saltate", "non so")
        if "prestito" in q or "quanto" in q:
            return state.get("prestito_attuale", state.get("prestito_iniziale", "non so"))
        if "affidabile" in q:
            return state.get("affidabile", "non so")
        
        # --- Regole per domande generiche ---
        if any(expr in q for expr in [
            "com'è", "come è", "che tipo", "com'è fatto", 
            "com'è messo", "com'è adesso", "come sta"
        ]):
            if state:
                return list(state.values())[-1]
        
        # --- Fallback: restituisci l'ultimo valore nello stato ---
        if state:
            return list(state.values())[-1]
        
        return "non so"

    def get_state(self):
        """Restituisce lo stato attuale (utile per debug)."""
        return self.state