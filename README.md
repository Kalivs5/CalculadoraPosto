# Calculadora do Posto

Aplicação desktop em Python (`tkinter`) para cálculos rápidos no posto de combustível, com compilação para executável standalone (`CalculadoraPosto.exe`) via PyInstaller e instalador Windows (`CalculadoraPosto-Setup.exe`) via Inno Setup.

## Estrutura do Projeto

- `calculadora.py` — Lógica de cálculo e interface gráfica (`tkinter`).
- `build.bat` — Script de automação de build.
- `instalador.iss` — Script de empacotamento do instalador Windows (Inno Setup).
- `docs/` — Documentação técnica de arquitetura, build e publicação no GitHub.

## Documentação

- [Arquitetura e Persistência](docs/arquitetura.md)
- [Build, Instalador e Release no GitHub](docs/build-e-github.md)

## Licença e Uso Comercial

Este projeto utiliza uma licença **Source-Available** (código público para consulta):

- **Permitido gratuitamente:** visualizar, ler, estudar e executar sem modificações para uso pessoal ou educacional não comercial, mantendo os créditos ao autor.
- **Exige licença paga / autorização prévia:** alterar para redistribuir, replicar como produto/serviço próprio ou usar comercialmente.

Para adquirir uma licença comercial ou solicitar autorização, entre em contato: **Victor Sales** (`victor.g.sales99@gmail.com`). Veja os termos completos no arquivo [LICENSE](LICENSE).
