# Build, Instalador e Publicação no GitHub

## 1. Gerar o Executável (`PyInstaller`)
Gera `dist\CalculadoraPosto.exe` a partir de `calculadora.py`.

## 2. Gerar o Instalador (`Inno Setup`)
Compila `instalador.iss` com `ISCC.exe` para produzir `installer_out\CalculadoraPosto-Setup.exe`.

## 3. Versionamento e GitHub Release
- Mantenha `build/`, `dist/`, `installer_out/` e `precos_posto.json` fora do Git via `.gitignore`.
- Envie o código-fonte e a documentação para a branch `main`.
- Na aba **Releases** do GitHub, crie uma tag (ex.: `v1.0.0`) e anexe manualmente `dist\CalculadoraPosto.exe` e `installer_out\CalculadoraPosto-Setup.exe`.
