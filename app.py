import streamlit as st
import requests

# Função de validação do CNPJ
def validar_cnpj(cnpj):
    cnpj = ''.join(filter(str.isdigit, cnpj))

    if len(cnpj) != 14 or cnpj == cnpj[0] * 14:
        return False

    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6] + pesos1

    def calcular_digito(cnpj_parcial, pesos):
        soma = sum(int(digito) * peso for digito, peso in zip(cnpj_parcial, pesos))
        resto = soma % 11
        return '0' if resto < 2 else str(11 - resto)

    digito1 = calcular_digito(cnpj[:12], pesos1)
    digito2 = calcular_digito(cnpj[:12] + digito1, pesos2)

    return cnpj[-2:] == digito1 + digito2

# Função que busca dados da empresa via API
def buscar_empresa(cnpj):
    cnpj = ''.join(filter(str.isdigit, cnpj))
    url = f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print("Erro ao consultar API:", e)
    return None

#  Interface com Streamlit
st.set_page_config(page_title="Validador de CNPJ", page_icon="📄", layout="centered")

st.title("Validador de CNPJ")
st.write("Digite um CNPJ válido (com ou sem formatação) e clique no botão abaixo.")

# Campo de entrada do CNPJ
cnpj_input = st.text_input("CNPJ", placeholder="Ex: 12.345.678/0001-95")

# Botão para disparar validação
if st.button("Verificar CNPJ"):
    if not cnpj_input:
        st.warning("Por favor, digite um CNPJ.")
    elif validar_cnpj(cnpj_input):
        st.success("CNPJ válido!")

        # Buscar nome da empresa
        empresa = buscar_empresa(cnpj_input)
        if empresa and "razao_social" in empresa:
            st.selectbox(
                "🔖 Empresa encontrada:",
                options=[empresa["razao_social"]],
                index=0
            )
            st.markdown(f"Cidade: **{empresa.get('municipio', 'N/A')}** | UF: **{empresa.get('uf', 'N/A')}**")
        else:
            st.info("CNPJ válido, mas não encontrei informações da empresa na API.")
    else:
        st.error("CNPJ inválido.")