[Setup]
AppName=Calculadora do Posto
AppVersion=1.0.0
AppPublisher=Victor
DefaultDirName={autopf}\CalculadoraPosto
DefaultGroupName=Calculadora do Posto
OutputDir=installer_out
OutputBaseFilename=CalculadoraPosto-Setup
Compression=lzma
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "portuguese"; MessagesFile: "compiler:Languages\Portuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na Area de Trabalho"; GroupDescription: "Atalhos adicionais:"; Flags: unchecked

[Files]
Source: "dist\CalculadoraPosto.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Calculadora do Posto"; Filename: "{app}\CalculadoraPosto.exe"
Name: "{autodesktop}\Calculadora do Posto"; Filename: "{app}\CalculadoraPosto.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\CalculadoraPosto.exe"; Description: "Abrir Calculadora do Posto"