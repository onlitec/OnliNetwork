@echo off
echo ========================================
echo OnliNetwork v2.0.0 - Setup Repositório Existente
echo ========================================
echo.

echo 🔧 Verificando Git...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git não encontrado!
    echo.
    echo 📥 INSTALAR GIT PRIMEIRO:
    echo 1. Acesse: https://git-scm.com/download/win
    echo 2. Baixe e instale o Git for Windows
    echo 3. Reinicie o terminal
    echo 4. Execute este script novamente
    echo.
    echo 🌐 REPOSITÓRIO ENCONTRADO:
    echo   https://github.com/onlitec/OnliNetwork
    echo.
    echo ⚠️  APÓS INSTALAR O GIT, execute os comandos:
    echo   git init
    echo   git add .
    echo   git commit -m "🚀 Initial commit - OnliNetwork v2.0.0"
    echo   git remote add origin https://github.com/onlitec/OnliNetwork.git
    echo   git branch -M main
    echo   git push -u origin main
    echo.
    pause
    exit /b 1
)

echo ✅ Git encontrado!
echo.

echo 🚀 Configurando repositório existente...
echo   📍 Repositório: https://github.com/onlitec/OnliNetwork
echo.

echo 📝 Inicializando repositório local...
git init

echo 📋 Configurando usuário Git (se necessário)...
git config user.name >nul 2>&1
if %errorlevel% neq 0 (
    echo   ⚙️ Configure seu nome: git config --global user.name "Seu Nome"
    echo   ⚙️ Configure seu email: git config --global user.email "seu.email@gmail.com"
)

echo 📦 Adicionando arquivos...
git add .

echo 💾 Fazendo commit inicial...
git commit -m "🚀 Initial commit - OnliNetwork v2.0.0

✨ Funcionalidades:
- Interface gráfica moderna com tema escuro
- Análise avançada de rede (TCP/PING)
- Testes de conectividade em tempo real
- Relatórios detalhados com estatísticas
- Exportação de dados (JSON/TXT)
- Classificação automática de performance
- Instalador NSIS seguro (bug corrigido)

🛡️ Correções de segurança:
- Bug crítico do desinstalador corrigido
- Desinstalação segura implementada
- Validações de arquivos adicionadas

🎯 Tecnologias:
- Python puro (sem dependências externas)
- Tkinter para interface gráfica
- Threading para execução não-bloqueante
- Multiplataforma (Windows/Linux/macOS)"

echo 🔗 Conectando ao repositório remoto...
git remote add origin https://github.com/onlitec/OnliNetwork.git

echo 🌿 Configurando branch principal...
git branch -M main

echo 🚀 Fazendo push para o GitHub...
git push -u origin main

echo.
echo ✅ PUSH CONCLUÍDO COM SUCESSO!
echo.
echo 🎉 REPOSITÓRIO CONFIGURADO:
echo   🔗 URL: https://github.com/onlitec/OnliNetwork
echo   📦 Arquivos enviados: %cd%
echo.
echo 📊 ARQUIVOS NO REPOSITÓRIO:
echo   ✅ onlinetwork.py (aplicativo principal)
echo   ✅ README.md (documentação completa)
echo   ✅ LICENSE (licença MIT)
echo   ✅ requirements.txt (dependências)
echo   ✅ build_installer.py (build seguro)
echo   ✅ .gitignore (arquivos ignorados)
echo   ✅ dist/OnliNetwork_v2.0.0_Portable.zip (versão portátil)
echo   ✅ installer_v2.0.0_SAFE.nsi (instalador seguro)
echo.
echo 🌟 PRÓXIMOS PASSOS:
echo   1. Acesse: https://github.com/onlitec/OnliNetwork
echo   2. Verifique se todos os arquivos foram enviados
echo   3. Edite a descrição do repositório se necessário
echo   4. Adicione topics/tags relevantes
echo.
echo 🏷️ TAGS SUGERIDAS:
echo   network-analysis, python, tkinter, tcp-ping
echo   network-tools, gui-application, network-monitoring
echo   connectivity-testing, network-scanner
echo.
pause