import os
import gradio as gr
from google import genai

# Configuração do Gemini
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def gerar_proposta(perfil_usuario, descricao_vaga):
    if not perfil_usuario.strip() or not descricao_vaga.strip():
        return "Por favor, preenche ambos os campos."
    
    prompt = f"Atue como especialista em carreira. Perfil: {perfil_usuario}. Vaga: {descricao_vaga}."
    try:
        response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
        return response.text
    except Exception as e:
        return f"Erro: {e}"

# Interface Gráfica
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🚀 Assistente de Carreira Inteligente")
    with gr.Row():
        with gr.Column():
            perfil_input = gr.Textbox(label="O Teu Perfil Profissional", lines=5)
            vaga_input = gr.Textbox(label="Descrição da Vaga", lines=5)
            btn_gerar = gr.Button("✨ Gerar Estratégia", variant="primary")
        with gr.Column():
            output_texto = gr.Markdown(value="Os resultados aparecerão aqui.")

    btn_gerar.click(fn=gerar_proposta, inputs=[perfil_input, vaga_input], outputs=output_texto)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
  
