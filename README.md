# 📄 Validador de CNPJ

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-latest-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Aplicação web que valida CNPJs e consulta informações de empresas através de APIs públicas. Desenvolvida com Streamlit para uma interface intuitiva e responsiva.

## ✨ Funcionalidades

- ✅ **Validação de CNPJ**: Algoritmo de validação com verificação de dígitos verificadores
- 📍 **Consulta de Dados**: Busca informações da empresa (razão social, cidade, UF)
- 🎯 **Interface Amigável**: Web app interativo com Streamlit
- 🔧 **Aceita Múltiplos Formatos**: Valida CNPJs com ou sem formatação
- ⚡ **Resposta Rápida**: Timeout de 10 segundos nas requisições da API

## 🚀 Quick Start

### Pré-requisitos

- Python 3.8 ou superior
- pip ou conda

### Instalação

1. **Clone ou baixe o repositório**
```bash
cd ValidadorCNPJ
```

2. **Crie um ambiente virtual** (recomendado)
```bash
python -m venv .venv
```

3. **Ative o ambiente virtual**

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

### Executar a Aplicação

```bash
streamlit run app.py
```

A aplicação abrirá automaticamente em `http://localhost:8501`

## 📖 Como Usar

1. **Digite o CNPJ**: Insira um CNPJ válido no campo de entrada
   - Formato aceito: `12.345.678/0001-95` ou `12345678000195`

2. **Clique em "Verificar CNPJ"**: O sistema validará o CNPJ

3. **Visualize os Resultados**:
   - ✅ CNPJ válido: Exibe a razão social, cidade e UF da empresa
   - ❌ CNPJ inválido: Mensagem de erro
   - ⚠️ CNPJ válido mas não encontrado: Mensagem informativa

## 📋 Estrutura do Projeto

```
ValidadorCNPJ/
├── app.py                 # Aplicação principal
├── requirements.txt       # Dependências do projeto
├── .gitignore            # Arquivos ignorados pelo Git
└── README.md             # Este arquivo
```

## 🔌 Dependências

- **streamlit**: Framework web interativo
- **requests**: Biblioteca HTTP para requisições

Ver todas as dependências em [requirements.txt](requirements.txt)

## 🌐 APIs Utilizadas

### BrasilAPI
- **Endpoint**: `https://brasilapi.com.br/api/cnpj/v1/{cnpj}`
- **Descrição**: Consulta dados públicos de empresas registradas na Receita Federal
- **Documentação**: [BrasilAPI Docs](https://brasilapi.com.br/)

## 🧮 Algoritmo de Validação

O CNPJ é validado através de:

1. Verificação de tamanho (deve conter 14 dígitos)
2. Rejeição de sequências repetidas (ex: 11111111111111)
3. Cálculo do primeiro dígito verificador (pesos: 5,4,3,2,9,8,7,6,5,4,3,2)
4. Cálculo do segundo dígito verificador (pesos: 6,5,4,3,2,9,8,7,6,5,4,3,2)

## 🐛 Tratamento de Erros

- **CNPJ vazio**: Mensagem de alerta pedindo para digitar um CNPJ
- **CNPJ inválido**: Mensagem de erro clara
- **Falha na API**: Mensagem informativa sem interrupção da aplicação
- **Timeout**: Requisição interrompida após 10 segundos

## 📝 Exemplo de Uso

```python
from app import validar_cnpj, buscar_empresa

# Validar CNPJ
cnpj_valido = validar_cnpj("11.222.333/0001-81")
print(cnpj_valido)  # True

# Buscar dados da empresa
dados = buscar_empresa("11.222.333/0001-81")
if dados:
    print(f"Empresa: {dados['razao_social']}")
    print(f"Cidade: {dados['municipio']}")
```

## 🔒 Considerações de Segurança

- A aplicação utiliza APIs públicas sem credenciais sensíveis
- Dados consultados são informações públicas do registro de empresas
- Implementado timeout nas requisições para evitar travamentos
- Validação local dos CNPJs antes de consultar APIs

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📚 Possíveis Melhorias

- [ ] Cache de resultados com expiração
- [ ] Histórico de consultas
- [ ] Export de dados em CSV/PDF
- [ ] Validação em lote
- [ ] Temas personalizáveis
- [ ] Testes unitários
- [ ] CI/CD com GitHub Actions

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

Desenvolvido como solução para validação e consulta de CNPJs brasileiros.

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique se as dependências estão instaladas corretamente
2. Certifique-se de estar usando Python 3.8+
3. Verifique sua conexão com a internet (necessária para consultar a API)
4. Consulte a documentação do Streamlit: https://docs.streamlit.io/

## 🔗 Links Úteis

- [Documentação Streamlit](https://docs.streamlit.io/)
- [BrasilAPI](https://brasilapi.com.br/)
- [Sobre CNPJ - Receita Federal](https://www.gov.br/receitafederal/pt-br)
- [Python Documentation](https://docs.python.org/3/)

---

**Última atualização**: Maio de 2026
