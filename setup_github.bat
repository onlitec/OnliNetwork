@echo off
echo ========================================
echo OnliNetwork v2.0.0 - Setup GitHub
echo ========================================
echo.

echo 🔧 Verificando Git...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git não encontrado!
    echo.
    echo 📥 INSTALAR GIT:
    echo 1. Acesse: https://git-scm.com/download/win
    echo 2. Baixe e instale o Git for Windows
    echo 3. Reinicie o terminal
    echo 4. Execute este script novamente
    echo.
    pause
    exit /b 1
)

echo ✅ Git encontrado!
echo.

echo 🚀 Inicializando repositório...
git init

echo 📝 Configurando Git (se necessário)...
git config --global user.name "OnliNetwork Developer" 2>nul
git config --global user.email "developer@onlinetwork.com" 2>nul

echo 📋 Adicionando arquivos...
git add .

echo 💾 Fazendo commit inicial...
git commit -m "🚀 Initial commit - OnliNetwork v2.0.0

✨ Funcionalidades:
- Interface gráfica moderna
- Análise avançada de rede
- Testes TCP e PING
- Relatórios detalhados
- Exportação de dados
- Instalador NSIS seguro

🛡️ Correções de segurança:
- Bug do desinstalador corrigido
- Desinstalação segura implementada
- Validações de arquivos adicionadas"

echo.
echo ✅ Repositório local criado com sucesso!
echo.
echo 🌐 PRÓXIMOS PASSOS PARA GITHUB:
echo.
echo ⚠️  ATENÇÃO: O nome "OnliNetwork" já existe no GitHub!
echo.
echo 1. Acesse: https://github.com/new
echo 2. Nome sugerido: OnliNetwork-Analyzer (ou escolha outro)
echo 3. Descrição: Ferramenta Avançada de Análise de Rede
echo 4. Marque como Público
echo 5. NÃO adicione README, .gitignore ou LICENSE (já temos)
echo 6. Clique em "Create repository"
echo.
echo 7. Execute os comandos que o GitHub mostrar:
echo    git remote add origin https://github.com/SEU-USUARIO/OnliNetwork-Analyzer.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 📊 ARQUIVOS NO REPOSITÓRIO:
echo   ✅ onlinetwork.py (aplicativo principal)
echo   ✅ README.md (documentação completa)
echo   ✅ LICENSE (licença MIT)
echo   ✅ requirements.txt (dependências)
echo   ✅ build_installer.py (build seguro)
echo   ✅ .gitignore (arquivos ignorados)
echo.
echo 🎯 FUNCIONALIDADES DESTACADAS:
echo   ✅ Interface gráfica moderna
echo   ✅ Análise de rede em tempo real
echo   ✅ Relatórios avançados
echo   ✅ Exportação de dados
echo   ✅ Instalador seguro
echo.
pause