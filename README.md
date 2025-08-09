# OnliNetwork v2.0.0 🚀

**Ferramenta Avançada de Análise de Rede** - Desenvolvida para análise completa de conectividade e performance de rede.

![OnliNetwork](https://img.shields.io/badge/OnliNetwork-v2.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.6+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

## ✨ Funcionalidades

### 🎯 **Análise Avançada de Rede**
- ✅ **Testes de Conectividade TCP** com medição de latência
- ✅ **Testes de PING** integrados
- ✅ **Análise de Performance** automática
- ✅ **Detecção de Perda de Pacotes**
- ✅ **Suporte IPv4/IPv6**

### 🖥️ **Interface Moderna**
- ✅ **Interface Gráfica Intuitiva** com tema escuro
- ✅ **Progresso em Tempo Real** com atualizações a cada 0.5s
- ✅ **Logs Detalhados** com timestamps
- ✅ **Configurações Flexíveis** de teste

### 📊 **Relatórios e Estatísticas**
- ✅ **Relatórios Avançados** com estatísticas completas
- ✅ **Exportação de Dados** (JSON/TXT)
- ✅ **Análise de Tendências** de performance
- ✅ **Recomendações Automáticas** baseadas nos resultados

## 🚀 Instalação e Uso

### **Pré-requisitos**
- Python 3.6 ou superior
- Sistema operacional: Windows, Linux ou macOS

### **Instalação Rápida**
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/OnliNetwork.git
cd OnliNetwork

# Execute o aplicativo
python onlinetwork.py
```

### **Uso Básico**
1. **Configure o teste:**
   - Host/IP de destino (ex: 8.8.8.8)
   - Porta (ex: 53 para DNS)
   - Número de testes
   - Intervalo entre testes

2. **Execute o teste:**
   - Clique em "🚀 Iniciar Teste"
   - Acompanhe o progresso em tempo real
   - Visualize os resultados detalhados

3. **Analise os resultados:**
   - Taxa de sucesso e perda de pacotes
   - Latência média, mínima e máxima
   - Análise automática de performance
   - Recomendações de otimização

4. **Exporte o relatório:**
   - Clique em "📊 Exportar Relatório"
   - Escolha o formato (JSON/TXT)
   - Salve para análise posterior

## 📋 Exemplos de Uso

### **Teste de DNS (Google)**
- Host: `8.8.8.8`
- Porta: `53`
- Testes: `20`
- Intervalo: `1s`

### **Teste de Website**
- Host: `google.com`
- Porta: `80` ou `443`
- Testes: `10`
- Intervalo: `2s`

### **Teste de Servidor Local**
- Host: `192.168.1.1`
- Porta: `22` (SSH)
- Testes: `5`
- Intervalo: `0.5s`

## 🔧 Funcionalidades Técnicas

### **Testes de Conectividade**
- **TCP Socket Connection**: Teste direto de conectividade
- **Ping Integration**: Teste ICMP complementar
- **Timeout Control**: Controle preciso de timeouts
- **Multi-threading**: Execução não-bloqueante

### **Análise de Performance**
- **Latency Measurement**: Medição precisa em milissegundos
- **Packet Loss Detection**: Cálculo de perda de pacotes
- **Success Rate Analysis**: Taxa de sucesso detalhada
- **Performance Classification**: Classificação automática (Excelente/Bom/Regular/Ruim)

### **Relatórios e Logs**
- **Real-time Logging**: Logs em tempo real com timestamps
- **JSON Export**: Exportação estruturada para análise
- **Statistical Summary**: Resumo estatístico completo
- **Historical Data**: Armazenamento de dados históricos

## 🎨 Interface

### **Tema Escuro Moderno**
- Cores: `#2c3e50` (fundo), `#ecf0f1` (texto), `#34495e` (frames)
- Fonte: `Arial` para interface, `Consolas` para logs
- Ícones: Emojis para melhor visualização

### **Componentes Principais**
- **Área de Configuração**: Parâmetros de teste
- **Controles**: Botões de iniciar/parar/exportar
- **Barra de Progresso**: Progresso visual em tempo real
- **Área de Resultados**: Logs detalhados com scroll
- **Status Bar**: Informações de status atual

## 📊 Análise de Resultados

### **Classificação de Performance**
- 🟢 **EXCELENTE** (≥95% sucesso): Conexão muito estável
- 🟡 **BOM** (80-94% sucesso): Conexão estável com pequenas perdas
- 🟠 **REGULAR** (50-79% sucesso): Conexão instável, verificar rede
- 🔴 **RUIM** (<50% sucesso): Conexão muito instável, problemas graves

### **Classificação de Latência**
- 🟢 **EXCELENTE** (<50ms): Latência muito baixa
- 🟡 **BOA** (50-100ms): Latência aceitável
- 🟠 **REGULAR** (100-200ms): Latência moderada
- 🔴 **ALTA** (>200ms): Latência elevada

## 🔒 Segurança

- **Sem Dependências Externas**: Usa apenas bibliotecas padrão do Python
- **Código Aberto**: Totalmente auditável
- **Sem Coleta de Dados**: Nenhum dado é enviado externamente
- **Execução Local**: Todos os testes são executados localmente

## 🐛 Solução de Problemas

### **Erro de Conexão**
- Verifique se o host/IP está correto
- Confirme se a porta está aberta
- Teste com diferentes hosts (ex: 8.8.8.8)

### **Timeout Frequente**
- Aumente o intervalo entre testes
- Verifique a conexão de internet
- Teste com hosts mais próximos

### **Interface Não Carrega**
- Verifique se o Python tem tkinter instalado
- Execute: `python -m tkinter` para testar
- Reinstale o Python se necessário

## 📝 Changelog

### **v2.0.0** (Atual)
- ✅ Interface gráfica completamente redesenhada
- ✅ Sistema de progresso em tempo real
- ✅ Análise automática de performance
- ✅ Exportação de relatórios avançados
- ✅ Suporte a múltiplos formatos de export
- ✅ Logs detalhados com timestamps
- ✅ Classificação automática de resultados

### **v1.x** (Anterior)
- Interface básica de linha de comando
- Testes simples de conectividade
- Relatórios básicos

## 🤝 Contribuição

Contribuições são bem-vindas! Por favor:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**OnliNetwork** - Ferramenta desenvolvida para análise profissional de rede.

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!**