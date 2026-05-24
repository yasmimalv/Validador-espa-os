import streamlit as st

# 1. Configuração da Página (Design Minimalista)
st.set_page_config(page_title="Validador de Espaços 3D", page_icon="📐", layout="centered")

# 2. Cabeçalho do Site
st.title("Validador de Viabilidade Clean 📐")
st.markdown("---")
st.write("Insira as medidas da sua planta e dos móveis desejados para receber o laudo instantâneo de circulação e viabilidade.")

# 3. Interface de Entrada de Dados (Colunas para organizar visualmente)
col1, col2 = st.columns(2)

with col1:
    st.subheader("Medidas do Ambiente")
    nome_ambiente = st.text_input("Nome do Ambiente", placeholder="Ex: Sala de Estar")
    largura_ambiente = st.number_input("Largura disponível (cm)", min_value=50, value=286, step=1)

with col2:
    st.subheader("Medidas dos Móveis")
    profundidade_movel1 = st.number_input("Profundidade do Móvel Principal (cm)", min_value=0, value=90, help="Ex: Sofá ou Cama")
    profundidade_movel2 = st.number_input("Profundidade do Móvel Secundário (cm)", min_value=0, value=40, help="Ex: Rack ou Roupeiro")

st.markdown("---")

# 4. O Botão de Ação e a Inteligência (Back-end)
if st.button("Gerar Laudo de Viabilidade", type="primary", use_container_width=True):
    
    # O cálculo matemático
    espaco_ocupado = profundidade_movel1 + profundidade_movel2
    espaco_livre = largura_ambiente - espaco_ocupado
    
    # 5. Exibição dos Resultados (Feedback Visual)
    st.subheader(f"Laudo Técnico: {nome_ambiente}")
    st.write(f"**Espaço total ocupado:** {espaco_ocupado} cm")
    st.write(f"**Circulação livre restante:** {espaco_livre} cm")
    
    if espaco_livre >= 80:
        st.success("✅ STATUS: VIÁVEL (VERDE) - Circulação excelente e fluida. A estética clean e minimalista será mantida com perfeição.")
    elif espaco_livre >= 60:
        st.warning("⚠️ STATUS: ATENÇÃO (AMARELO) - Viável, mas no limite da circulação. Recomenda-se o uso de portas de correr ou marcenaria mais fina.")
    else:
        st.error("❌ STATUS: CRÍTICO (VERMELHO) - Colisão detectada ou fluxo bloqueado. Os móveis são desproporcionais para a largura do ambiente.")
