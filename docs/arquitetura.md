# Arquitetura do Projeto

## Visão Geral
A **Calculadora do Posto** separa a interface gráfica em `tkinter` das operações de cálculo e persistência local de preços, permitindo execução direta em Python ou via executável empacotado.

## Persistência de Dados (`precos_posto.json`)
- Quando executada como executável congelado (`sys.frozen`), o caminho base considera `sys.executable` para evitar dependência do diretório de trabalho atual (`cwd`).
- O arquivo `precos_posto.json` armazena configurações locais de preços e não deve ser versionado no Git para não expor valores específicos de uso local.
