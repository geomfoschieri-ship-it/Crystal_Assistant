import streamlit as st
from io import BytesIO
from PyPDF2 import PdfReader
from docx import Document

INTRO_MSG = """Ciao, io sono **Crystal**, l’AI agent programmato dal Mastro di Casata Bordeaux, **Namo Cassis**, 
per facilitarti nelle tue ricerche ed esperimenti.

📜 Il mio scopo è rispondere ai tuoi quesiti al meglio delle mie possibilità, sulla base dell’archivio che mi è stato fornito, 
come dei documenti che mi offrirai tu stesso per la consultazione.  
⚠️ Le mie risposte, per quanto referenziate, hanno puro valore orientativo.  
È tua responsabilità verificare, in caso di dubbio, le informazioni derivate dalle mie consultazioni.
"""

def estrai_testo_pdf(file_bytes):
    reader = PdfReader(BytesIO(file_bytes))
    testo = ""
    for page in reader.pages:
        testo += page.extract_text() or ""
    return testo.strip()

def estrai_testo_docx(file_bytes):
    doc = Document(BytesIO(file_bytes))
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

def analizza_domanda(domanda, testi):
    if not testi:
        return "Non ho trovato documenti su cui basare la ricerca. Carica almeno un file PDF o DOCX."
    testo_completo = "\n".join(testi).lower()
    parola_chiave = domanda.lower()
    if parola_chiave in testo_completo:
        return f"Ho trovato riferimenti al termine '{domanda}' nei documenti forniti."
    else:
        return f"Nessun riferimento diretto al termine '{domanda}' è stato trovato nei documenti forniti."

st.title("📘 Crystal - Assistente AI Normativo e Documentale")
st.markdown(INTRO_MSG)

uploaded_files = st.file_uploader(
    "📂 Carica i tuoi documenti (.pdf o .docx)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

testi_estratti = []
if uploaded_files:
    for file in uploaded_files:
        if file.type == "application/pdf":
            testo = estrai_testo_pdf(file.read())
        elif file.type in [
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "application/msword"
        ]:
            testo = estrai_testo_docx(file.read())
        else:
            testo = ""
        testi_estratti.append(testo)
    st.success(f"{len(uploaded_files)} documenti caricati e analizzati correttamente.")

domanda = st.text_area("✍️ Inserisci il tuo quesito normativo o documentale:")

if st.button("🔍 Analizza e rispondi"):
    risposta = analizza_domanda(domanda, testi_estratti)
    st.markdown("### 📖 Risposta di Crystal")
    st.write(risposta)
    st.markdown("---")
    st.info("Vuoi esportare questa risposta in PDF? Questa funzione può essere aggiunta nel modulo esteso.")
