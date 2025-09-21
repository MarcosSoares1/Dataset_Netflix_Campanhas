# Projeto: Pipeline de Tratamento de Dados com Pandas

Este projeto foi desenvolvido com o objetivo de consolidar arquivos Excel de campanhas digitais, aplicar tratamento e rastreabilidade, e gerar um dataset final pronto para análise.

## 🔧 Tecnologias utilizadas
- Python 3.12
- Pandas
- XlsxWriter
- Git + GitHub

## 📂 Estrutura de diretórios

src/
├── main.py
├── data/
│   ├── raw/         # Arquivos originais (.xlsx)
│   ├── ready/       # Arquivo tratado final (curated.xlsx)

## 🚀 Funcionalidades
- Leitura de múltiplos arquivos Excel
- Adição de colunas de rastreabilidade (`Origin`, `Location`, `Campaign`)
- Extração de parâmetros UTM
- Tratamento de exceções
- Exportação para Excel com motor `xlsxwriter`

## 📈 Resultado
O arquivo final `curated.xlsx` contém todos os dados tratados e prontos para análise, com rastreabilidade por origem, país e campanha.

## 🧠 Aprendizados
- Manipulação de dados com Pandas
- Organização de pipelines locais
- Tratamento de erros e validação de estrutura
- Uso de gateway local para ingestão via Microsoft Fabric (em progresso)

## 📌 Observações
Este projeto está em fase de integração com Microsoft Fabric para ingestão automatizada via pipeline. A estrutura foi pensada para ser escalável e replicável em ambientes corporativos.