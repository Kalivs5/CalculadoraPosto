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
