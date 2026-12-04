# 🎯 Match IA: Analisador de Aderência Vaga vs. Currículo

Aplicação web desenvolvida em **Python** com **Streamlit** e **Google Gemini API** que compara o texto de um currículo com a descrição de uma vaga e retorna uma análise estruturada com score de aderência, pontos fortes, lacunas técnicas e próximos passos.

## ✨ Funcionalidades

- **Score de Aderência (%):** estimativa de compatibilidade entre o perfil avaliado e os requisitos da vaga.
- **Resumo Executivo:** síntese direta sobre o encaixe do candidato para a oportunidade.
- **Pontos Fortes:** competências e experiências alinhadas à vaga.
- **Pontos a Desenvolver:** lacunas técnicas em relação ao que a vaga exige.
- **Sugestão de Melhoria:** recomendação prática para fortalecer a candidatura.
- **Resiliência na Chamada da API:** tentativas automáticas com espera e fallback de modelos para lidar com indisponibilidades temporárias.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Streamlit** (interface web)
- **Google GenAI SDK (`google-genai`)** com fallback entre `gemini-3.8-flash` e `gemini-2.5-flash`
- **Pydantic** (validação e saída estruturada via *Structured Outputs*)
- **python-dotenv** (carregamento seguro de variáveis de ambiente)

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/SEU-USUARIO/analisador-vagas-ia.git](https://github.com/SEU-USUARIO/analisador-vagas-ia.git)
   cd analisador-vagas-ia