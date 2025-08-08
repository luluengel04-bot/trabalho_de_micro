import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Simulador de Elasticidade", layout="centered")

st.title("📊 Simulador de Elasticidade-Preço da Demanda")
st.write(
    "Este simulador usa **demanda linear** (Q = a - bP). Assim, a **elasticidade** (ε = dQ/dP · P/Q) **varia com o preço**.\n\n"
    "Selecione o perfil, o produto e ajuste os preços para ver quantidade e elasticidade mudarem em tempo real."
)

# -----------------------------
# Parâmetros por perfil/produto (elasticidade alvo no preço de referência)
# -----------------------------
elasticidades_ref = {
    "Estudante": {
        "Ingresso de Cinema": -1.5,
        "Lanche Rápido": -1.2,
        "Plano de Celular": -0.8,
    },
    "Família": {
        "Supermercado": -0.7,
        "Energia Elétrica": -0.3,
        "Transporte Urbano": -0.6,
    },
    "Empresa": {
        "Internet Corporativa": -0.2,
        "Software de Gestão": -0.4,
        "Material de Escritório": -0.9,
    },
}

# -----------------------------
# Entradas do usuário
# -----------------------------
colA, colB = st.columns(2)
with colA:
    perfil = st.selectbox("Perfil do consumidor", list(elasticidades_ref.keys()))
with colB:
    produto = st.selectbox("Produto", list(elasticidades_ref[perfil].keys()))

preco_ref = st.slider("Preço de referência P₀ (R$)", min_value=5.0, max_value=200.0, value=30.0, step=1.0)
qtd_ref = st.slider("Quantidade de referência Q₀ (no preço P₀)", min_value=20, max_value=1000, value=100, step=10)

# Elasticidade alvo no ponto de referência (P0, Q0)
e_ref = elasticidades_ref[perfil][produto]

# -----------------------------
# Construção da demanda linear a partir de (P0, Q0, ε0)
# Para Q = a - bP, temos: ε = (dQ/dP)·(P/Q) = (-b)·(P/Q). No ponto de referência:
# |ε0| = b * (P0 / Q0)  ->  b = |ε0| * Q0 / P0
# a = Q0 + b*P0
# -----------------------------
b = abs(e_ref) * (qtd_ref / preco_ref)
a = qtd_ref + b * preco_ref

# Range de preços e cálculo de quantidades
p_min, p_max = max(0.1, preco_ref * 0.2), preco_ref * 2.0
precos = np.linspace(p_min, p_max, 200)
quantidades = np.maximum(a - b * precos, 0.0001)  # evita divisão por zero

# Preço atual para leitura dinâmica
preco_atual = st.slider("Preço atual P (R$)", min_value=float(p_min), max_value=float(p_max), value=float(preco_ref), step=0.5)
q_atual = max(a - b * preco_atual, 0.0001)
# Elasticidade instantânea (negativa por definição)
elasticidade_atual = -b * (preco_atual / q_atual)

# -----------------------------
# Plot
# -----------------------------
fig, ax = plt.subplots()
ax.plot(precos, quantidades, linewidth=2)
ax.scatter([preco_ref], [qtd_ref], marker='o', label='Ponto de referência (P₀, Q₀)')
ax.scatter([preco_atual], [q_atual], marker='x', s=80, label='Ponto atual (P, Q)')
ax.set_xlabel("Preço (R$)")
ax.set_ylabel("Quantidade Demandada")
ax.set_title(f"Demanda Linear — {produto} / {perfil}")
ax.grid(True)
ax.legend()
st.pyplot(fig)

# -----------------------------
# Leituras e explicações
# -----------------------------
col1, col2, col3 = st.columns(3)
col1.metric("Ponto de referência P₀", f"R$ {preco_ref:.2f}")
col2.metric("Q₀ (no P₀)", f"{qtd_ref:.0f} unid")
col3.metric("ε no P₀ (alvo)", f"{e_ref:.2f}")

st.subheader("📌 Ponto atual")
col4, col5, col6 = st.columns(3)
col4.metric("Preço P", f"R$ {preco_atual:.2f}")
col5.metric("Quantidade Q(P)", f"{q_atual:.0f} unid")
col6.metric("Elasticidade ε(P)", f"{elasticidade_atual:.2f}")

st.markdown(
    "**Observação:** Em demanda **linear**, a elasticidade varia ao longo da curva: em preços mais altos (e quantidades menores), a **elasticidade é mais elástica** em valor absoluto; em preços mais baixos, torna-se **mais inelástica**."
)

st.caption("⚙️ App em Streamlit usando apenas NumPy e Matplotlib (sem Altair).")
