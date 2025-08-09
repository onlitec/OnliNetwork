#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OnliNetwork v2.0.0 - Script de Build do Instalador
Script seguro para criar instalador NSIS sem bugs de desinstalação
"""

import os
import sys
import shutil
import zipfile
import datetime

def create_directories():
    """Cria diretórios necessários"""
    dirs = ['build', 'dist', 'build/OnliNetwork_v2.0.0_Portable']
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
        print(f"✅ Diretório criado: {dir_name}")

def create_portable_version():
    """Cria versão portable"""
    try:
        print("\n📦 Criando versão portable...")
        
        # Diretório de destino
        portable_dir = "build/OnliNetwork_v2.0.0_Portable"
        
        # Copiar arquivos principais
        files_to_copy = [
            ("onlinetwork.py", "onlinetwork.py"),
            ("requirements.txt", "requirements.txt"),
            ("README.md", "README.md"),
            ("LICENSE", "LICENSE")
        ]
        
        for src, dst in files_to_copy:
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(portable_dir, dst))
                print(f"  ✅ Copiado: {src}")
            else:
                print(f"  ⚠️ Arquivo não encontrado: {src}")
        
        # Criar arquivo LEIA-ME.txt
        readme_content = """# OnliNetwork v2.0.0 - Versão Portable

## 🚀 Como Usar

### Pré-requisitos:
- Python 3.6 ou superior instalado

### Execução:
1. Abra o terminal/prompt nesta pasta
2. Execute: python onlinetwork.py
3. A interface gráfica será aberta

### Funcionalidades:
✅ Análise avançada de rede
✅ Testes de conectividade TCP
✅ Testes de PING integrados
✅ Interface gráfica moderna
✅ Relatórios detalhados
✅ Exportação de dados

### Suporte:
- Windows, Linux, macOS
- Apenas bibliotecas padrão do Python
- Sem dependências externas

### Versão: 2.0.0
### Data: """ + datetime.datetime.now().strftime("%d/%m/%Y") + """

Desenvolvido para análise profissional de rede.
"""
        
        with open(os.path.join(portable_dir, "LEIA-ME.txt"), 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        # Criar arquivo ZIP
        zip_path = "dist/OnliNetwork_v2.0.0_Portable.zip"
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(portable_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arc_path = os.path.relpath(file_path, "build")
                    zipf.write(file_path, arc_path)
        
        print(f"✅ Versão portable criada: {zip_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar versão portable: {e}")
        return False

def create_safe_installer_script():
    """Cria script NSIS seguro (SEM bug de desinstalação)"""
    
    nsis_content = """; OnliNetwork v2.0.0 - Instalador NSIS SEGURO
; Script corrigido para evitar remoção acidental de arquivos

!define APP_NAME "OnliNetwork"
!define APP_VERSION "2.0.0"
!define APP_PUBLISHER "OnliNetwork Team"
!define APP_URL "https://github.com/seu-usuario/OnliNetwork"
!define APP_DESCRIPTION "Ferramenta Avançada de Análise de Rede"

; Configurações do instalador
Name "${APP_NAME} v${APP_VERSION}"
OutFile "dist\\OnliNetwork_v${APP_VERSION}_Installer.exe"
InstallDir "$PROGRAMFILES\\${APP_NAME}"
InstallDirRegKey HKLM "Software\\${APP_NAME}" "InstallDir"
RequestExecutionLevel admin

; Interface
!include "MUI2.nsh"
!define MUI_ABORTWARNING
!define MUI_ICON "icon.ico"
!define MUI_UNICON "icon.ico"

; Páginas do instalador
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "LICENSE"
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

; Páginas do desinstalador
!insertmacro MUI_UNPAGE_WELCOME
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_UNPAGE_FINISH

; Idiomas
!insertmacro MUI_LANGUAGE "PortugueseBR"

; Informações da versão
VIProductVersion "2.0.0.0"
VIAddVersionKey "ProductName" "${APP_NAME}"
VIAddVersionKey "ProductVersion" "${APP_VERSION}"
VIAddVersionKey "CompanyName" "${APP_PUBLISHER}"
VIAddVersionKey "FileDescription" "${APP_DESCRIPTION}"
VIAddVersionKey "FileVersion" "${APP_VERSION}"
VIAddVersionKey "LegalCopyright" "© 2025 ${APP_PUBLISHER}"

; Seção principal de instalação
Section "OnliNetwork" SecMain
    SectionIn RO
    
    ; Definir diretório de saída
    SetOutPath "$INSTDIR"
    
    ; SEGURANÇA: Extrair apenas da versão portable
    ; Isso evita conflitos e garante instalação limpa
    File /r "build\\OnliNetwork_v2.0.0_Portable\\*.*"
    
    ; Criar desinstalador
    WriteUninstaller "$INSTDIR\\Uninstall.exe"
    
    ; Registrar no sistema
    WriteRegStr HKLM "Software\\${APP_NAME}" "InstallDir" "$INSTDIR"
    WriteRegStr HKLM "Software\\${APP_NAME}" "Version" "${APP_VERSION}"
    
    ; Adicionar ao "Adicionar/Remover Programas"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayName" "${APP_NAME} v${APP_VERSION}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "UninstallString" "$INSTDIR\\Uninstall.exe"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "InstallLocation" "$INSTDIR"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "Publisher" "${APP_PUBLISHER}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "URLInfoAbout" "${APP_URL}"
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "NoModify" 1
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "NoRepair" 1
    
SectionEnd

; Seção de atalhos
Section "Atalhos" SecShortcuts
    
    ; Atalho no Menu Iniciar
    CreateDirectory "$SMPROGRAMS\\${APP_NAME}"
    CreateShortCut "$SMPROGRAMS\\${APP_NAME}\\${APP_NAME}.lnk" "python" '"$INSTDIR\\onlinetwork.py"' "$INSTDIR\\icon.ico"
    CreateShortCut "$SMPROGRAMS\\${APP_NAME}\\Desinstalar.lnk" "$INSTDIR\\Uninstall.exe"
    
    ; Atalho na Área de Trabalho
    CreateShortCut "$DESKTOP\\${APP_NAME}.lnk" "python" '"$INSTDIR\\onlinetwork.py"' "$INSTDIR\\icon.ico"
    
SectionEnd

; Descrições das seções
LangString DESC_SecMain ${LANG_PORTUGUESEBR} "Arquivos principais do ${APP_NAME}"
LangString DESC_SecShortcuts ${LANG_PORTUGUESEBR} "Atalhos no Menu Iniciar e Área de Trabalho"

!insertmacro MUI_FUNCTION_DESCRIPTION_BEGIN
    !insertmacro MUI_DESCRIPTION_TEXT ${SecMain} $(DESC_SecMain)
    !insertmacro MUI_DESCRIPTION_TEXT ${SecShortcuts} $(DESC_SecShortcuts)
!insertmacro MUI_FUNCTION_DESCRIPTION_END

; Função de pré-instalação
Function .onInit
    
    ; Verificar se já está instalado
    ReadRegStr $R0 HKLM "Software\\${APP_NAME}" "InstallDir"
    StrCmp $R0 "" done
    
    ; Perguntar se deseja desinstalar versão anterior
    MessageBox MB_YESNO|MB_ICONQUESTION "Uma versão anterior do ${APP_NAME} foi detectada.$\\n$\\nDeseja desinstalá-la antes de continuar?" IDNO done
    
    ; Executar desinstalador da versão anterior
    ExecWait '"$R0\\Uninstall.exe" /S'
    
    done:
    
FunctionEnd

; Função pós-instalação
Function .onInstSuccess
    
    ; Perguntar se deseja executar o aplicativo
    MessageBox MB_YESNO|MB_ICONQUESTION "Instalação concluída com sucesso!$\\n$\\nDeseja executar o ${APP_NAME} agora?" IDNO end
    
    ; Executar aplicativo
    ExecShell "open" "python" '"$INSTDIR\\onlinetwork.py"'
    
    end:
    
FunctionEnd

; SEÇÃO DE DESINSTALAÇÃO SEGURA
Section "Uninstall"
    
    ; IMPORTANTE: Remover apenas arquivos específicos do OnliNetwork
    ; NUNCA usar RMDir /r "$INSTDIR" sem verificações!
    
    ; Remover arquivos específicos do OnliNetwork
    Delete "$INSTDIR\\onlinetwork.py"
    Delete "$INSTDIR\\requirements.txt"
    Delete "$INSTDIR\\README.md"
    Delete "$INSTDIR\\LICENSE"
    Delete "$INSTDIR\\LEIA-ME.txt"
    Delete "$INSTDIR\\icon.ico"
    Delete "$INSTDIR\\Uninstall.exe"
    
    ; Remover atalhos
    Delete "$SMPROGRAMS\\${APP_NAME}\\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\\${APP_NAME}\\Desinstalar.lnk"
    RMDir "$SMPROGRAMS\\${APP_NAME}"
    Delete "$DESKTOP\\${APP_NAME}.lnk"
    
    ; Remover entradas do registro
    DeleteRegKey HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}"
    DeleteRegKey HKLM "Software\\${APP_NAME}"
    
    ; SEGURANÇA: Só remover diretório se estiver vazio
    ; Isso evita remoção acidental de outros arquivos
    RMDir "$INSTDIR"
    
SectionEnd"""

    try:
        with open("installer_v2.0.0_SAFE.nsi", 'w', encoding='utf-8') as f:
            f.write(nsis_content)
        print("✅ Script NSIS SEGURO criado: installer_v2.0.0_SAFE.nsi")
        return True
    except Exception as e:
        print(f"❌ Erro ao criar script NSIS: {e}")
        return False

def create_icon():
    """Cria ícone SVG simples"""
    icon_svg = """<?xml version="1.0" encoding="UTF-8"?>
<svg width="64" height="64" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#3498db;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#2980b9;stop-opacity:1" />
    </linearGradient>
  </defs>
  
  <!-- Fundo circular -->
  <circle cx="32" cy="32" r="30" fill="url(#grad1)" stroke="#2c3e50" stroke-width="2"/>
  
  <!-- Ícone de rede -->
  <g fill="#ecf0f1" stroke="#ecf0f1" stroke-width="2">
    <!-- Nó central -->
    <circle cx="32" cy="32" r="4"/>
    
    <!-- Nós externos -->
    <circle cx="16" cy="16" r="3"/>
    <circle cx="48" cy="16" r="3"/>
    <circle cx="16" cy="48" r="3"/>
    <circle cx="48" cy="48" r="3"/>
    
    <!-- Conexões -->
    <line x1="32" y1="32" x2="16" y2="16"/>
    <line x1="32" y1="32" x2="48" y2="16"/>
    <line x1="32" y1="32" x2="16" y2="48"/>
    <line x1="32" y1="32" x2="48" y2="48"/>
    
    <!-- Sinal de rede -->
    <path d="M 20 25 Q 32 15 44 25" fill="none" stroke="#ecf0f1" stroke-width="1.5"/>
    <path d="M 22 28 Q 32 20 42 28" fill="none" stroke="#ecf0f1" stroke-width="1.5"/>
  </g>
  
  <!-- Texto -->
  <text x="32" y="55" text-anchor="middle" font-family="Arial" font-size="8" fill="#2c3e50" font-weight="bold">NET</text>
</svg>"""
    
    try:
        with open("icon.svg", 'w', encoding='utf-8') as f:
            f.write(icon_svg)
        print("✅ Ícone SVG criado: icon.svg")
        return True
    except Exception as e:
        print(f"❌ Erro ao criar ícone: {e}")
        return False

def main():
    """Função principal do build"""
    print("🚀 OnliNetwork v2.0.0 - Build Seguro do Instalador")
    print("=" * 60)
    
    # Criar diretórios
    create_directories()
    
    # Criar ícone
    create_icon()
    
    # Criar versão portable
    if not create_portable_version():
        print("❌ Falha ao criar versão portable!")
        return False
    
    # Criar script NSIS seguro
    if not create_safe_installer_script():
        print("❌ Falha ao criar script NSIS!")
        return False
    
    print("\n" + "=" * 60)
    print("✅ BUILD CONCLUÍDO COM SUCESSO!")
    print("=" * 60)
    print("\n📦 ARQUIVOS CRIADOS:")
    print("  ✅ dist/OnliNetwork_v2.0.0_Portable.zip")
    print("  ✅ installer_v2.0.0_SAFE.nsi")
    print("  ✅ icon.svg")
    
    print("\n🔧 PRÓXIMOS PASSOS:")
    print("  1. Instalar NSIS: https://nsis.sourceforge.io/Download")
    print("  2. Compilar: makensis installer_v2.0.0_SAFE.nsi")
    print("  3. Resultado: dist/OnliNetwork_v2.0.0_Installer.exe")
    
    print("\n🛡️ SEGURANÇA:")
    print("  ✅ Script NSIS corrigido")
    print("  ✅ Desinstalação segura")
    print("  ✅ Sem remoção acidental de arquivos")
    
    print("\n🎯 FUNCIONALIDADES v2.0.0:")
    print("  ✅ Interface gráfica moderna")
    print("  ✅ Análise de rede avançada")
    print("  ✅ Relatórios detalhados")
    print("  ✅ Exportação de dados")
    print("  ✅ Suporte multiplataforma")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        if success:
            print("\n🎉 Build finalizado com sucesso!")
        else:
            print("\n❌ Build falhou!")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n⏹️ Build interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Erro inesperado: {e}")
        sys.exit(1)