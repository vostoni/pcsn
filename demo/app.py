import gradio as gr
from pcsn import PCSN, LLMBasedExtractor

agent = PCSN(extractor=LLMBasedExtractor(model="llama3:8b"))

def chat(message, history):
    if message.strip():
        if "?" in message:
            response = agent.query(message)
        else:
            agent.ingest(message)
            response = "✅ Fatto registrato."
    else:
        response = "Scrivi un'affermazione o una domanda."
    return response

with gr.Blocks(title="PCSN Demo") as demo:
    gr.Markdown("## 💭 PCSN: Agente con Memoria Coerente")
    gr.Markdown("Inserisci qualsiasi frase e fai domande. L'agente ricorda e risponde in modo coerente.")
    chatbot = gr.Chatbot(height=400)
    msg = gr.Textbox(label="Messaggio", placeholder="Es. 'Il cielo è blu.'")
    clear = gr.Button("Resetta stato")

    def respond(message, chat_history):
        bot_message = chat(message, chat_history)
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": bot_message})
        return "", chat_history

    def reset():
        agent.state = {}
        return []

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    clear.click(reset, None, chatbot)

if __name__ == "__main__":
    demo.launch()