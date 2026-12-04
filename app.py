import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

# Carrega a chave do arquivo .env
load_dotenv()

st.set_page_config(page_title="Match IA | Vaga x Currículo", page_icon="🎯", layout="wide")

MODELOS_PRIORIDADE = [
    "gemini-3.8-flash",
    "gemini-2.5-flash",
]


class AnaliseAderencia(BaseModel):
    score_aderencia: int = Field(description="Nota de 0 a 100 de compatibilidade com a vaga")
    resumo_executivo: str = Field(description="Visão direta de 2 linhas sobre o perfil para a vaga")
    pontos_fortes: list[str] = Field(description="Até 4 competências que batem com a vaga")
    lacunas_tecnicas: list[str] = Field(description="Até 4 requisitos da vaga ausentes ou fracos no currículo")
    sugestao_melhoria: str = Field(description="Ação prática para aumentar as chances nessa candidatura")


def analisar_candidatura(curriculo: str, descricao_vaga: str) -> AnaliseAderencia:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Chave GEMINI_API_KEY não encontrada no arquivo .env.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    Você é um Tech Recruiter sênior especialista em triagem técnica.
    Compare o currículo do candidato com a descrição da vaga abaixo de forma criteriosa e realista.

    --- CURRÍCULO ---
    {curriculo}

    --- DESCRIÇÃO DA VAGA ---
    {descricao_vaga}
    """

    ultimo_erro = None

    for modelo in MODELOS_PRIORIDADE:
        for tentativa in range(1, 4):
            try:
                response = client.models.generate_content(
                    model=modelo,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=AnaliseAderencia,
                        temperature=0.2,
                    ),
                )
                return AnaliseAderencia.model_validate_json(response.text)
            except Exception as erro:
                ultimo_erro = erro
                msg = str(erro)
                # Se for indisponibilidade temporária (503) ou limite momentâneo (429), aguarda e tenta de novo
                if "503" in msg or "UNAVAILABLE" in msg or "429" in msg:
                    if tentativa < 3:
                        time.sleep(2 * tentativa)
                    else:
                        break
                else:
                    # Para outros erros (ex.: chave inválida ou modelo inexistente), passa para o próximo modelo
                    break

    raise RuntimeError(
        "Os modelos estão com alta demanda no momento. Aguarde alguns instantes e clique novamente."
    ) from ultimo_erro


# --- INTERFACE VISUAL (STREAMLIT) ---
st.title("🎯 Match IA: Análise de Aderência Vaga vs. Currículo")
st.caption("Projeto em Python + Gemini API com Saída Estruturada (Pydantic)")

col1, col2 = st.columns(2)

with col1:
    curriculo_input = st.text_area(
        "Cole aqui o texto do Currículo:",
        height=260,
        placeholder="Ex: Estudante de Tecnologia, conhecimentos em Python, SQL, Git, APIs REST e IA generativa...",
    )

with col2:
    vaga_input = st.text_area(
        "Cole aqui a Descrição da Vaga:",
        height=260,
        placeholder="Ex: Buscamos estagiário/júnior com lógica de programação, Python, consumo de APIs e GitHub...",
    )

if st.button("Analisar Compatibilidade", type="primary", use_container_width=True):
    if not curriculo_input.strip() or not vaga_input.strip():
        st.warning("Preencha os dois campos antes de analisar.")
    else:
        with st.spinner("Avaliando aderência técnica (com contingência automática)..."):
            try:
                resultado = analisar_candidatura(curriculo_input, vaga_input)

                st.divider()
                st.metric("Score de Aderência", f"{resultado.score_aderencia}%")
                st.info(f"**Resumo:** {resultado.resumo_executivo}")

                c_fortes, c_lacunas = st.columns(2)
                with c_fortes:
                    st.subheader("✅ Pontos Fortes")
                    for item in resultado.pontos_fortes:
                        st.write(f"- {item}")

                with c_lacunas:
                    st.subheader("⚠️ Pontos a Desenvolver")
                    for item in resultado.lacunas_tecnicas:
                        st.write(f"- {item}")

                st.success(f"💡 **Próximo passo recomendado:** {resultado.sugestao_melhoria}")

            except Exception as erro:
                st.warning(str(erro))