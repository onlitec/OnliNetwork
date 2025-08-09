#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OnliNetwork v2.0.0 - Ferramenta Avançada de Análise de Rede
Desenvolvido para análise completa de conectividade e performance de rede
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
import socket
import subprocess
import platform
import json
import datetime
import os
import sys

class OnliNetwork:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("OnliNetwork v2.0.0 - Análise Avançada de Rede")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        # Variáveis de controle
        self.is_running = False
        self.results = []
        self.start_time = None
        
        # Configurar ícone (se existir)
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass
            
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface gráfica moderna"""
        
        # Estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        title_label = tk.Label(main_frame, text="OnliNetwork v2.0.0", 
                              font=('Arial', 24, 'bold'), 
                              fg='#ecf0f1', bg='#2c3e50')
        title_label.pack(pady=(0, 20))
        
        subtitle_label = tk.Label(main_frame, text="Ferramenta Avançada de Análise de Rede", 
                                 font=('Arial', 12), 
                                 fg='#bdc3c7', bg='#2c3e50')
        subtitle_label.pack(pady=(0, 30))
        
        # Frame de configurações
        config_frame = tk.LabelFrame(main_frame, text="Configurações de Teste", 
                                   font=('Arial', 12, 'bold'),
                                   fg='#ecf0f1', bg='#34495e')
        config_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Host/IP
        host_frame = tk.Frame(config_frame, bg='#34495e')
        host_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(host_frame, text="Host/IP:", font=('Arial', 10, 'bold'),
                fg='#ecf0f1', bg='#34495e').pack(side=tk.LEFT)
        
        self.host_var = tk.StringVar(value="8.8.8.8")
        self.host_entry = tk.Entry(host_frame, textvariable=self.host_var, 
                                  font=('Arial', 10), width=20)
        self.host_entry.pack(side=tk.LEFT, padx=(10, 0))
        
        # Porta
        tk.Label(host_frame, text="Porta:", font=('Arial', 10, 'bold'),
                fg='#ecf0f1', bg='#34495e').pack(side=tk.LEFT, padx=(20, 0))
        
        self.port_var = tk.StringVar(value="53")
        self.port_entry = tk.Entry(host_frame, textvariable=self.port_var, 
                                  font=('Arial', 10), width=10)
        self.port_entry.pack(side=tk.LEFT, padx=(10, 0))
        
        # Número de testes
        tests_frame = tk.Frame(config_frame, bg='#34495e')
        tests_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(tests_frame, text="Número de Testes:", font=('Arial', 10, 'bold'),
                fg='#ecf0f1', bg='#34495e').pack(side=tk.LEFT)
        
        self.tests_var = tk.StringVar(value="10")
        self.tests_entry = tk.Entry(tests_frame, textvariable=self.tests_var, 
                                   font=('Arial', 10), width=10)
        self.tests_entry.pack(side=tk.LEFT, padx=(10, 0))
        
        # Intervalo
        tk.Label(tests_frame, text="Intervalo (s):", font=('Arial', 10, 'bold'),
                fg='#ecf0f1', bg='#34495e').pack(side=tk.LEFT, padx=(20, 0))
        
        self.interval_var = tk.StringVar(value="1")
        self.interval_entry = tk.Entry(tests_frame, textvariable=self.interval_var, 
                                      font=('Arial', 10), width=10)
        self.interval_entry.pack(side=tk.LEFT, padx=(10, 0))
        
        # Botões de controle
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.start_btn = tk.Button(control_frame, text="🚀 Iniciar Teste", 
                                  command=self.start_test,
                                  font=('Arial', 12, 'bold'),
                                  bg='#27ae60', fg='white',
                                  relief=tk.FLAT, padx=20, pady=10)
        self.start_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = tk.Button(control_frame, text="⏹️ Parar", 
                                 command=self.stop_test,
                                 font=('Arial', 12, 'bold'),
                                 bg='#e74c3c', fg='white',
                                 relief=tk.FLAT, padx=20, pady=10,
                                 state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.export_btn = tk.Button(control_frame, text="📊 Exportar Relatório", 
                                   command=self.export_report,
                                   font=('Arial', 12, 'bold'),
                                   bg='#3498db', fg='white',
                                   relief=tk.FLAT, padx=20, pady=10)
        self.export_btn.pack(side=tk.LEFT)
        
        # Barra de progresso
        progress_frame = tk.Frame(main_frame, bg='#2c3e50')
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(progress_frame, text="Progresso:", font=('Arial', 10, 'bold'),
                fg='#ecf0f1', bg='#2c3e50').pack(side=tk.LEFT)
        
        self.progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        
        self.progress_label = tk.Label(progress_frame, text="0%", 
                                      font=('Arial', 10),
                                      fg='#ecf0f1', bg='#2c3e50')
        self.progress_label.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Área de resultados
        results_frame = tk.LabelFrame(main_frame, text="Resultados em Tempo Real", 
                                     font=('Arial', 12, 'bold'),
                                     fg='#ecf0f1', bg='#34495e')
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, 
                                                     font=('Consolas', 10),
                                                     bg='#2c3e50', fg='#ecf0f1',
                                                     insertbackground='#ecf0f1')
        self.results_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Status bar
        self.status_var = tk.StringVar(value="Pronto para iniciar teste")
        status_bar = tk.Label(main_frame, textvariable=self.status_var,
                             font=('Arial', 9), 
                             fg='#bdc3c7', bg='#2c3e50',
                             anchor=tk.W)
        status_bar.pack(fill=tk.X, pady=(10, 0))
        
    def log_message(self, message, color="#ecf0f1"):
        """Adiciona mensagem ao log com timestamp"""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        formatted_message = f"[{timestamp}] {message}\n"
        
        self.results_text.insert(tk.END, formatted_message)
        self.results_text.see(tk.END)
        self.root.update_idletasks()
        
    def test_connection(self, host, port, timeout=5):
        """Testa conexão TCP com um host"""
        try:
            start_time = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            end_time = time.time()
            sock.close()
            
            latency = (end_time - start_time) * 1000  # em ms
            
            if result == 0:
                return True, latency
            else:
                return False, latency
                
        except Exception as e:
            return False, 0
            
    def ping_host(self, host):
        """Executa ping para o host"""
        try:
            if platform.system().lower() == "windows":
                cmd = ["ping", "-n", "1", host]
            else:
                cmd = ["ping", "-c", "1", host]
                
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            return result.returncode == 0
            
        except Exception:
            return False
            
    def run_test(self):
        """Executa o teste de rede"""
        try:
            host = self.host_var.get().strip()
            port = int(self.port_var.get())
            num_tests = int(self.tests_var.get())
            interval = float(self.interval_var.get())
            
            if not host:
                messagebox.showerror("Erro", "Por favor, insira um host válido!")
                return
                
            self.results = []
            self.start_time = time.time()
            
            self.log_message("=" * 60)
            self.log_message(f"🚀 INICIANDO TESTE DE REDE - OnliNetwork v2.0.0")
            self.log_message(f"📡 Host: {host}:{port}")
            self.log_message(f"🔢 Testes: {num_tests} (intervalo: {interval}s)")
            self.log_message("=" * 60)
            
            successful_connections = 0
            failed_connections = 0
            total_latency = 0
            min_latency = float('inf')
            max_latency = 0
            
            for i in range(num_tests):
                if not self.is_running:
                    break
                    
                # Atualizar progresso
                progress = ((i + 1) / num_tests) * 100
                self.progress['value'] = progress
                self.progress_label.config(text=f"{progress:.1f}%")
                
                # Teste de conexão TCP
                success, latency = self.test_connection(host, port)
                
                # Teste de ping
                ping_success = self.ping_host(host)
                
                if success:
                    successful_connections += 1
                    total_latency += latency
                    min_latency = min(min_latency, latency)
                    max_latency = max(max_latency, latency)
                    
                    status = "✅ SUCESSO"
                    self.log_message(f"Teste {i+1:2d}: {status} | TCP: {latency:.2f}ms | PING: {'✅' if ping_success else '❌'}")
                else:
                    failed_connections += 1
                    status = "❌ FALHA"
                    self.log_message(f"Teste {i+1:2d}: {status} | TCP: TIMEOUT | PING: {'✅' if ping_success else '❌'}")
                
                # Armazenar resultado
                self.results.append({
                    'test': i + 1,
                    'success': success,
                    'latency': latency if success else 0,
                    'ping_success': ping_success,
                    'timestamp': datetime.datetime.now().isoformat()
                })
                
                # Atualizar status
                self.status_var.set(f"Executando teste {i+1}/{num_tests}...")
                
                if i < num_tests - 1:  # Não esperar após o último teste
                    time.sleep(interval)
            
            # Calcular estatísticas finais
            if successful_connections > 0:
                avg_latency = total_latency / successful_connections
                success_rate = (successful_connections / num_tests) * 100
                packet_loss = (failed_connections / num_tests) * 100
            else:
                avg_latency = 0
                success_rate = 0
                packet_loss = 100
                min_latency = 0
            
            # Exibir relatório final
            self.log_message("=" * 60)
            self.log_message("📊 RELATÓRIO FINAL")
            self.log_message("=" * 60)
            self.log_message(f"🎯 Taxa de Sucesso: {success_rate:.1f}% ({successful_connections}/{num_tests})")
            self.log_message(f"📉 Perda de Pacotes: {packet_loss:.1f}% ({failed_connections}/{num_tests})")
            
            if successful_connections > 0:
                self.log_message(f"⚡ Latência Média: {avg_latency:.2f}ms")
                self.log_message(f"🚀 Latência Mínima: {min_latency:.2f}ms")
                self.log_message(f"🐌 Latência Máxima: {max_latency:.2f}ms")
            
            total_time = time.time() - self.start_time
            self.log_message(f"⏱️ Tempo Total: {total_time:.2f}s")
            
            # Análise de performance
            self.log_message("=" * 60)
            self.log_message("🔍 ANÁLISE DE PERFORMANCE")
            self.log_message("=" * 60)
            
            if success_rate >= 95:
                self.log_message("🟢 EXCELENTE: Conexão muito estável")
            elif success_rate >= 80:
                self.log_message("🟡 BOM: Conexão estável com pequenas perdas")
            elif success_rate >= 50:
                self.log_message("🟠 REGULAR: Conexão instável, verificar rede")
            else:
                self.log_message("🔴 RUIM: Conexão muito instável, problemas graves")
            
            if successful_connections > 0:
                if avg_latency < 50:
                    self.log_message("🟢 LATÊNCIA: Excelente (< 50ms)")
                elif avg_latency < 100:
                    self.log_message("🟡 LATÊNCIA: Boa (50-100ms)")
                elif avg_latency < 200:
                    self.log_message("🟠 LATÊNCIA: Regular (100-200ms)")
                else:
                    self.log_message("🔴 LATÊNCIA: Alta (> 200ms)")
            
            self.log_message("=" * 60)
            
        except ValueError as e:
            messagebox.showerror("Erro", "Por favor, verifique os valores inseridos!")
        except Exception as e:
            self.log_message(f"❌ ERRO: {str(e)}")
        finally:
            self.is_running = False
            self.start_btn.config(state=tk.NORMAL)
            self.stop_btn.config(state=tk.DISABLED)
            self.progress['value'] = 100
            self.progress_label.config(text="100%")
            self.status_var.set("Teste concluído")
            
    def start_test(self):
        """Inicia o teste em uma thread separada"""
        if not self.is_running:
            self.is_running = True
            self.start_btn.config(state=tk.DISABLED)
            self.stop_btn.config(state=tk.NORMAL)
            self.progress['value'] = 0
            self.progress_label.config(text="0%")
            self.results_text.delete(1.0, tk.END)
            
            # Executar teste em thread separada
            test_thread = threading.Thread(target=self.run_test, daemon=True)
            test_thread.start()
            
    def stop_test(self):
        """Para o teste"""
        self.is_running = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_var.set("Teste interrompido pelo usuário")
        self.log_message("⏹️ Teste interrompido pelo usuário")
        
    def export_report(self):
        """Exporta o relatório para arquivo"""
        if not self.results:
            messagebox.showwarning("Aviso", "Nenhum resultado para exportar!")
            return
            
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")],
                title="Salvar Relatório"
            )
            
            if filename:
                report_data = {
                    'onlinetwork_version': '2.0.0',
                    'test_info': {
                        'host': self.host_var.get(),
                        'port': int(self.port_var.get()),
                        'total_tests': len(self.results),
                        'start_time': self.start_time,
                        'export_time': time.time()
                    },
                    'results': self.results,
                    'summary': self.calculate_summary()
                }
                
                if filename.endswith('.json'):
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(report_data, f, indent=2, ensure_ascii=False)
                else:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(self.results_text.get(1.0, tk.END))
                
                messagebox.showinfo("Sucesso", f"Relatório exportado para:\n{filename}")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar relatório:\n{str(e)}")
            
    def calculate_summary(self):
        """Calcula resumo estatístico dos resultados"""
        if not self.results:
            return {}
            
        successful = [r for r in self.results if r['success']]
        total_tests = len(self.results)
        successful_count = len(successful)
        
        summary = {
            'total_tests': total_tests,
            'successful_tests': successful_count,
            'failed_tests': total_tests - successful_count,
            'success_rate': (successful_count / total_tests) * 100 if total_tests > 0 else 0,
            'packet_loss': ((total_tests - successful_count) / total_tests) * 100 if total_tests > 0 else 0
        }
        
        if successful:
            latencies = [r['latency'] for r in successful]
            summary.update({
                'avg_latency': sum(latencies) / len(latencies),
                'min_latency': min(latencies),
                'max_latency': max(latencies)
            })
        
        return summary
        
    def run(self):
        """Executa a aplicação"""
        self.root.mainloop()

def main():
    """Função principal"""
    try:
        app = OnliNetwork()
        app.run()
    except Exception as e:
        print(f"Erro ao iniciar OnliNetwork: {e}")
        input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()