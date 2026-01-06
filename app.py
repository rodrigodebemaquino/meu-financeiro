import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Financeiro Rodrigo", layout="wide")

# Inicialização do banco de dados na memória (Session State)
if 'data' not in st.session_state:
    st.session_state.saldo_atual = 3000.00
    st.session_state.gastos_debito = []
    st.session_state.contas_pagas = []
    st.session_state.novas_parcelas = []

# Sidebar - Entradas de Dados
st.sidebar.header("⚙️ Painel de Controle")

# 1. Lançar Gasto no Débito
with st.sidebar.expander("💸 Novo Gasto (Débito)"):
    nome_gasto = st.text_input("O que comprou?")
    valor_gasto = st.number_input("Valor (R$)", min_value=0.0, step=10.0)
    if st.button("Confirmar Débito"):
        st.session_state.saldo_atual -= valor_gasto
        st.session_state.gastos_debito.append({"Item": nome_gasto, "Valor": valor_gasto})
        st.success("Debitado!")

# 2. Lançar Nova Parcela (Crédito)
with st.sidebar.expander("💳 Nova Compra Parcelada"):
    item_p = st.text_input("Item do Cartão")
    valor_p = st.number_input("Valor da Parcela", min_value=0.0)
    qtd_p = st.number_input("Quantas vezes?", min_value=1, max_value=24)
    cartao_p = st.selectbox("Qual cartão?", ["C6 Bank", "Nubank"])
    if st.button("Agendar Parcelas"):
        st.session_state.novas_parcelas.append({
            "Item": item_p, "Valor": valor_p, "Restantes": qtd_p, "Cartão": cartao_p
        })
        st.info("Parcelas agendadas para os próximos meses.")

# Dashboard Principal
st.title("📊 Dashboard Financeiro - Janeiro 2026")

col1, col2, col3 = st.columns(3)
col1.metric("Saldo em Carteira", f"R$ {st.session_state.saldo_atual:,.2f}")
col2.metric("Próxima Receita (15/01)", "R$ 2.300,00")
col3.metric("Faturas Totais", "R$ 1.975,39")

st.divider()

# Abas de Gestão
tab1, tab2, tab3 = st.tabs(["📌 Contas Fixas (PIX/Boleto)", "💳 Cartões de Crédito", "📈 Extrato Débito"])

with tab1:
    st.subheader("Contas que saem direto do Saldo")
    fixas = {
        "Aluguel": 1350.00, "Ademicon": 670.00, "Israelita": 550.00, 
        "Psicóloga": 250.00, "Nutrebem": 500.00, "Vivo": 150.00, "MEI": 85.90, "Luz": 130.00
    }
    
    for item, valor in fixas.items():
        col_n, col_v, col_b = st.columns([3, 2, 2])
        col_n.write(item)
        col_v.write(f"R$ {valor:.2f}")
        if item in st.session_state.contas_pagas:
            col_b.write("✅ Pago")
        else:
            if col_b.button(f"Pagar {item}"):
                st.session_state.saldo_atual -= valor
                st.session_state.contas_pagas.append(item)
                st.rerun()

with tab2:
    col_c6, col_nu = st.columns(2)
    with col_c6:
        st.info("🏦 C6 Bank - Venc. 20/01")
        st.write("**Total: R$ 1.567,56**")
        if st.button("Pagar Fatura C6"):
            st.session_state.saldo_atual -= 1567.56
            st.success("Fatura C6 quitada!")
    
    with col_nu:
        st.info("💜 Nubank - Venc. 13/01")
        st.write("**Total: R$ 407,83**")
        if st.button("Pagar Fatura Nubank"):
            st.session_state.saldo_atual -= 407.83
            st.success("Fatura Nubank quitada!")

with tab3:
    if st.session_state.gastos_debito:
        st.table(pd.DataFrame(st.session_state.gastos_debito))
    else:
        st.write("Nenhum gasto extra em débito lançado hoje.")