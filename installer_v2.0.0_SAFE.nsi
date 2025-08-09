; OnliNetwork v2.0.0 - Instalador NSIS SEGURO
; Script corrigido para evitar remoção acidental de arquivos

!define APP_NAME "OnliNetwork"
!define APP_VERSION "2.0.0"
!define APP_PUBLISHER "OnliNetwork Team"
!define APP_URL "https://github.com/seu-usuario/OnliNetwork"
!define APP_DESCRIPTION "Ferramenta Avançada de Análise de Rede"

; Configurações do instalador
Name "${APP_NAME} v${APP_VERSION}"
OutFile "dist\OnliNetwork_v${APP_VERSION}_Installer.exe"
InstallDir "$PROGRAMFILES\${APP_NAME}"
InstallDirRegKey HKLM "Software\${APP_NAME}" "InstallDir"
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
    File /r "build\OnliNetwork_v2.0.0_Portable\*.*"
    
    ; Criar desinstalador
    WriteUninstaller "$INSTDIR\Uninstall.exe"
    
    ; Registrar no sistema
    WriteRegStr HKLM "Software\${APP_NAME}" "InstallDir" "$INSTDIR"
    WriteRegStr HKLM "Software\${APP_NAME}" "Version" "${APP_VERSION}"
    
    ; Adicionar ao "Adicionar/Remover Programas"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayName" "${APP_NAME} v${APP_VERSION}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "UninstallString" "$INSTDIR\Uninstall.exe"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "InstallLocation" "$INSTDIR"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "Publisher" "${APP_PUBLISHER}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "URLInfoAbout" "${APP_URL}"
    WriteRegDWORD HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "NoModify" 1
    WriteRegDWORD HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "NoRepair" 1
    
SectionEnd

; Seção de atalhos
Section "Atalhos" SecShortcuts
    
    ; Atalho no Menu Iniciar
    CreateDirectory "$SMPROGRAMS\${APP_NAME}"
    CreateShortCut "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk" "python" '"$INSTDIR\onlinetwork.py"' "$INSTDIR\icon.ico"
    CreateShortCut "$SMPROGRAMS\${APP_NAME}\Desinstalar.lnk" "$INSTDIR\Uninstall.exe"
    
    ; Atalho na Área de Trabalho
    CreateShortCut "$DESKTOP\${APP_NAME}.lnk" "python" '"$INSTDIR\onlinetwork.py"' "$INSTDIR\icon.ico"
    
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
    ReadRegStr $R0 HKLM "Software\${APP_NAME}" "InstallDir"
    StrCmp $R0 "" done
    
    ; Perguntar se deseja desinstalar versão anterior
    MessageBox MB_YESNO|MB_ICONQUESTION "Uma versão anterior do ${APP_NAME} foi detectada.$\n$\nDeseja desinstalá-la antes de continuar?" IDNO done
    
    ; Executar desinstalador da versão anterior
    ExecWait '"$R0\Uninstall.exe" /S'
    
    done:
    
FunctionEnd

; Função pós-instalação
Function .onInstSuccess
    
    ; Perguntar se deseja executar o aplicativo
    MessageBox MB_YESNO|MB_ICONQUESTION "Instalação concluída com sucesso!$\n$\nDeseja executar o ${APP_NAME} agora?" IDNO end
    
    ; Executar aplicativo
    ExecShell "open" "python" '"$INSTDIR\onlinetwork.py"'
    
    end:
    
FunctionEnd

; SEÇÃO DE DESINSTALAÇÃO SEGURA
Section "Uninstall"
    
    ; IMPORTANTE: Remover apenas arquivos específicos do OnliNetwork
    ; NUNCA usar RMDir /r "$INSTDIR" sem verificações!
    
    ; Remover arquivos específicos do OnliNetwork
    Delete "$INSTDIR\onlinetwork.py"
    Delete "$INSTDIR\requirements.txt"
    Delete "$INSTDIR\README.md"
    Delete "$INSTDIR\LICENSE"
    Delete "$INSTDIR\LEIA-ME.txt"
    Delete "$INSTDIR\icon.ico"
    Delete "$INSTDIR\Uninstall.exe"
    
    ; Remover atalhos
    Delete "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\${APP_NAME}\Desinstalar.lnk"
    RMDir "$SMPROGRAMS\${APP_NAME}"
    Delete "$DESKTOP\${APP_NAME}.lnk"
    
    ; Remover entradas do registro
    DeleteRegKey HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}"
    DeleteRegKey HKLM "Software\${APP_NAME}"
    
    ; SEGURANÇA: Só remover diretório se estiver vazio
    ; Isso evita remoção acidental de outros arquivos
    RMDir "$INSTDIR"
    
SectionEnd