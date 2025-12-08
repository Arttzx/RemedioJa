import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import time
import threading
import winsound
import serial

class LoginScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Login - RemedioJa")
        self.root.geometry("500x800")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        # Empresas disponíveis
        self.empresas = ["Empresa Teste", "Lar do Vô Albano"]
        
        # Credenciais
        self.credenciais_validas = {
            "Admin": "123"
        }
        
        self.criar_tela_login()
    
    def criar_tela_login(self):
        """Cria interface de login"""
        # Frame principal centralizado
        main_frame = tk.Frame(self.root, bg='#2c3e50', padx=50, pady=50)
        main_frame.pack(expand=True)
        
        # Logo/Título
        title_label = tk.Label(main_frame, text="💊 REMEDIOJA", 
                              font=('Arial', 28, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(pady=20)
        
        # Subtítulo
        subtitle_label = tk.Label(main_frame, text="Sistema de Controle de Medicamentos", 
                                 font=('Arial', 12), fg='#bdc3c7', bg='#2c3e50')
        subtitle_label.pack(pady=5)
        
        # Frame de formulário
        form_frame = tk.LabelFrame(main_frame, text="Acesso ao Sistema", 
                                  font=('Arial', 12, 'bold'), fg='white', bg='#2c3e50',
                                  bd=2, relief=tk.RIDGE)
        form_frame.pack(fill=tk.X, pady=20)
        form_frame.configure(bg='#34495e')
        
        # Empresa
        tk.Label(form_frame, text="🏢 Empresa:", font=('Arial', 10), 
                fg='white', bg='#34495e').pack(pady=15, anchor='w', padx=20)
        self.empresa_combo = ttk.Combobox(form_frame, values=self.empresas, 
                                        state="readonly", width=25, font=('Arial', 10))
        self.empresa_combo.pack(pady=5, padx=20)
        self.empresa_combo.set(self.empresas[0])  # Empresa padrão
        
        # Usuário
        tk.Label(form_frame, text="👤 Usuário:", font=('Arial', 10), 
                fg='white', bg='#34495e').pack(pady=10, anchor='w', padx=20)
        self.usuario_entry = tk.Entry(form_frame, font=('Arial', 10), width=27)
        self.usuario_entry.pack(pady=5, padx=20)
        self.usuario_entry.insert(0, "Admin")  # Valor padrão
        self.usuario_entry.focus_set()
        
        # Senha
        tk.Label(form_frame, text="🔐 Senha:", font=('Arial', 10), 
                fg='white', bg='#34495e').pack(pady=10, anchor='w', padx=20)
        self.senha_entry = tk.Entry(form_frame, font=('Arial', 10), width=27, show="*")
        self.senha_entry.pack(pady=5, padx=20)
        self.senha_entry.insert(0, "123")  # Valor padrão
        
        # Botão login
        login_btn = tk.Button(main_frame, text="🚀 ENTRAR NO SISTEMA", 
                             command=self.verificar_login,
                             bg='#27ae60', fg='white', font=('Arial', 12, 'bold'),
                             padx=30, pady=10, cursor='hand2',
                             relief=tk.RAISED, bd=3)
        login_btn.pack(pady=20)
        
        # Efeitos hover
        def on_enter(e):
            login_btn.config(bg='#229954')
        def on_leave(e):
            login_btn.config(bg='#27ae60')
        
        login_btn.bind("<Enter>", on_enter)
        login_btn.bind("<Leave>", on_leave)
        login_btn.bind("<Return>", lambda e: self.verificar_login())
        
        # Observação de credenciais (PROTÓTIPO)
        obs_frame = tk.Frame(main_frame, bg='#e74c3c', relief=tk.RAISED, bd=2)
        obs_frame.pack(fill=tk.X, pady=10)
        
        obs_label = tk.Label(obs_frame, 
                           text="📝 PROTÓTIPO - Credenciais:\n👤 Usuário: Admin\n🔐 Senha: 123", 
                           font=('Arial', 9), fg='white', bg='#e74c3c', 
                           justify=tk.LEFT)
        obs_label.pack(pady=8, padx=10)
    
    def verificar_login(self):
        """Verifica credenciais e abre sistema principal"""
        empresa = self.empresa_combo.get()
        usuario = self.usuario_entry.get().strip()
        senha = self.senha_entry.get().strip()
        
        if not empresa or not usuario or not senha:
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return
        
        # Verificar credenciais
        if usuario in self.credenciais_validas and self.credenciais_validas[usuario] == senha:
            messagebox.showinfo("Sucesso", f"✅ Bem-vindo(a), {empresa}!\nUsuário: {usuario}")
            
            # Destruir tela de login
            self.root.destroy()
            
            # Abrir sistema principal
            self.abrir_sistema_principal(empresa, usuario)
        else:
            messagebox.showerror("Erro", "❌ Credenciais inválidas!")
            self.senha_entry.delete(0, tk.END)
            self.senha_entry.focus_set()
    
    def abrir_sistema_principal(self, empresa, usuario):
        """Abre a janela principal do sistema"""
        root_principal = tk.Tk()
        root_principal.withdraw()  # Esconde inicialmente
        
        # Criar instância do sistema principal
        app = RemedioJaApp(root_principal, empresa, usuario)
        
        # Configurar título com empresa
        root_principal.title(f"💊 RemedioJa - {empresa}")
        root_principal.deiconify()  # Mostra a janela
        
        # Centralizar janela principal
        root_principal.update_idletasks()
        width = root_principal.winfo_width()
        height = root_principal.winfo_height()
        x = (root_principal.winfo_screenwidth() // 2) - (width // 2)
        y = (root_principal.winfo_screenheight() // 2) - (height // 2)
        root_principal.geometry(f"{width}x{height}+{x}+{y}")
        
        root_principal.protocol("WM_DELETE_WINDOW", lambda: (app.__del__(), root_principal.destroy()))
        root_principal.mainloop()

class RemedioJaApp:
    def __init__(self, root, empresa, usuario):
        self.root = root
        self.empresa = empresa
        self.usuario = usuario
        self.root.title(f"💊 RemedioJa - {empresa}")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 700)
        self.root.configure(bg='#f8f9fa')
        
        self.pacientes = []
        self.alarme_ativo = False
        self.paciente_alarme = None
        self.alarme_window = None
        self.item_ids = {}
        
        # Mapeamento de medicamentos para pinos LED específicos
        self.mapeamento_medicamentos = {
            "Amoxicilina": {"pino": 2, "cor": "#0d8d42"},
            "Dipirona": {"pino": 3, "cor": "#ffc107"}, 
            "Losartana": {"pino": 4, "cor": "#dc3545"}
        }
        
        # Pinos do alarme geral
        self.led_alarme1 = 5
        self.led_alarme2 = 6
        self.buzzer_pin = 7
        
        # Opções de medicamentos disponíveis
        self.medicamentos_disponiveis = ["Amoxicilina", "Dipirona", "Losartana"]
        
        # Configuração serial Arduino
        self.serial_port = None
        self.conectar_arduino()
        
        self.setup_ui_moderno()
        self.iniciar_verificador_horarios()
        self.iniciar_verificador_cores()
    
    def conectar_arduino(self):
        """Conecta ao Arduino na porta COM5"""
        try:
            self.serial_port = serial.Serial('COM5', 9600, timeout=1)
            time.sleep(2)
            self.enviar_configuracao_inicial()
            print("✅ Arduino conectado na COM5")
            return True
        except Exception as e:
            print(f"❌ Falha na conexão Arduino: {str(e)}")
            self.serial_port = None
            return False
    
    def enviar_configuracao_inicial(self):
        """Envia comandos iniciais para Arduino"""
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(b'CONFIG_PINOS\n')
                time.sleep(0.1)
                print("📡 Configuração inicial enviada")
            except Exception as e:
                print(f"Erro configuração: {str(e)}")
    
    def setup_ui_moderno(self):
        """Configura interface moderna com tabs"""
        # Header moderno
        self.header_frame = tk.Frame(self.root, bg='#2c3e50', height=70)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)
        
        # Título principal
        title_label = tk.Label(self.header_frame, text="💊 REMEDIOJA", 
                              font=('Arial', 24, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Usuário e empresa no header
        user_label = tk.Label(self.header_frame, text=f"{self.usuario}@{self.empresa}", 
                             font=('Arial', 10), fg='#bdc3c7', bg='#2c3e50')
        user_label.pack(side=tk.LEFT, padx=10, pady=20)
        
        # Status conexão
        self.status_conn = tk.Label(self.header_frame, text="🔴 Desconectado", 
                                   font=('Arial', 10), fg='#e74c3c', bg='#2c3e50')
        self.status_conn.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Notebook principal
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab Dashboard
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_frame, text="📊 Dashboard")
        self.doses_labels = {}
        self.criar_dashboard()
        
        # Tab Pacientes
        self.pacientes_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.pacientes_frame, text="👥 Pacientes")
        self.setup_pacientes_tab()
        
        # Tab Configurações
        self.config_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.config_frame, text="⚙️ Configurações")
        self.setup_config_tab()
        
        # Barra de status
        self.status_bar = tk.Frame(self.root, bg='#34495e', height=35)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_bar.pack_propagate(False)
        
        self.status_label = tk.Label(self.status_bar, text="", fg='white', bg='#34495e', 
                                   font=('Arial', 10))
        self.status_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        # Frame de alarme global
        self.alarme_global_frame = tk.Frame(self.root, bg='#e74c3c', height=60)
        self.alarme_global_frame.pack(fill=tk.X, pady=(0, 10))
        self.alarme_global_frame.pack_propagate(False)
        self.alarme_global_frame.pack_forget()
        
        self.alarme_label = tk.Label(self.alarme_global_frame, text="", 
                                   font=('Arial', 14, 'bold'), fg='white', bg='#e74c3c')
        self.alarme_label.pack(side=tk.LEFT, expand=True, padx=20, pady=15)
        
        self.stop_alarme_btn = tk.Button(self.alarme_global_frame, text="⏹️ PARAR ALARME", 
                                       command=self.parar_alarme, bg='#27ae60', fg='white',
                                       font=('Arial', 10, 'bold'), padx=20)
        self.stop_alarme_btn.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Atualizar status
        self.atualizar_status()
    
    def atualizar_status(self):
        """Atualiza status da conexão"""
        if self.serial_port and self.serial_port.is_open:
            self.status_conn.config(text="🟢 Arduino Conectado", fg='#27ae60')
            status_text = f"🟢 Arduino OK | {self.empresa} | Pacientes: {len(self.pacientes)} | {datetime.now().strftime('%H:%M:%S')}"
        else:
            self.status_conn.config(text="🔴 Arduino Desconectado", fg='#e74c3c')
            status_text = f"🔴 Sem Arduino | {self.empresa} | Pacientes: {len(self.pacientes)} | {datetime.now().strftime('%H:%M:%S')}"
        
        alarme_status = "🚨 ALARME ATIVO" if self.alarme_ativo else ""
        self.status_label.config(text=f"{status_text} | {alarme_status}")
        self.root.after(1000, self.atualizar_status)
    
    def criar_dashboard(self):
        """Cria dashboard com cards e estatísticas"""
        main_container = tk.Frame(self.dashboard_frame, bg='#f8f9fa')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título dashboard
        title_dash = tk.Label(main_container, text="📊 ESTATÍSTICAS GERAIS", 
                             font=('Arial', 18, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_dash.pack(pady=10)
        
        # Cards de medicamentos
        cards_frame = tk.Frame(main_container, bg='#f8f9fa')
        cards_frame.pack(fill=tk.X, pady=20)
        
        for i, med in enumerate(self.medicamentos_disponiveis):
            info = self.mapeamento_medicamentos[med]
            
            card = tk.LabelFrame(cards_frame, text=med, bg=info['cor'], fg='white', 
                               font=('Arial', 12, 'bold'), padx=15, pady=10)
            card.pack(side=tk.LEFT, padx=15, fill=tk.BOTH, expand=True)
            
            stats_frame = tk.Frame(card, bg=info['cor'])
            stats_frame.pack(fill=tk.BOTH, expand=True)
            
            self.doses_labels[med] = tk.Label(stats_frame, text=f"💊 Doses: {self.contar_doses(med)}", 
                    fg='white', font=('Arial', 11), bg=info['cor'])
            self.doses_labels[med].pack(pady=5)
            tk.Label(stats_frame, text=f"🔌 Pino: {info['pino']}", 
                    fg='white', font=('Arial', 10), bg=info['cor']).pack(pady=5)
            
            tk.Button(stats_frame, text="🧪 Testar", 
                     command=lambda m=med: self.teste_led_medicamento(m),
                     bg='white', fg=info['cor'], font=('Arial', 9)).pack(pady=10)
        
        # Estatísticas gerais
        stats_geral_frame = tk.LabelFrame(main_container, text="📈 RESUMO", 
                                         font=('Arial', 12, 'bold'), padx=15, pady=15)
        stats_geral_frame.pack(fill=tk.X, pady=20)
        
        total = len(self.pacientes)
        tk.Label(stats_geral_frame, text=f"👥 Total: {total}", 
                font=('Arial', 11), bg='#f8f9fa').pack(anchor='w')
    
    def update_dashboard(self):
        """Atualiza dashboard"""
        for med in self.medicamentos_disponiveis:
            if med in self.doses_labels:
                self.doses_labels[med].config(text=f"💊 Doses: {self.contar_doses(med)}")
    
    def contar_doses(self, medicamento):
        return len([p for p in self.pacientes if p['medicamento'] == medicamento])
    
    def teste_led_medicamento(self, medicamento):
        if self.serial_port and self.serial_port.is_open:
            try:
                pino = self.mapeamento_medicamentos[medicamento]['pino']
                self.serial_port.write(f"LED_MED_{pino}\n".encode())
                time.sleep(2)
                self.serial_port.write(b'TUDO_OFF\n')
                messagebox.showinfo("Teste", f"✅ LED {medicamento} testado!")
            except Exception as e:
                messagebox.showerror("Erro", f"Falha: {str(e)}")
        else:
            messagebox.showwarning("Aviso", "Arduino não conectado!")
    
    def setup_pacientes_tab(self):
        """Configura tab de pacientes"""
        container = tk.Frame(self.pacientes_frame, bg='#f8f9fa')
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Formulário de adição
        form_frame = tk.LabelFrame(container, text="➕ Adicionar", 
                                  font=('Arial', 12, 'bold'), padx=15, pady=15)
        form_frame.pack(fill=tk.X, pady=(0, 20))
        form_frame.grid_columnconfigure(1, weight=1)
        
        tk.Label(form_frame, text="👤 Nome:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.nome_entry = tk.Entry(form_frame, font=('Arial', 10), width=20)
        self.nome_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 5))
        
        tk.Label(form_frame, text="🏠 Quarto:", font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 0))
        self.quarto_entry = tk.Entry(form_frame, font=('Arial', 10), width=8)
        self.quarto_entry.grid(row=0, column=3, pady=5)
        
        tk.Label(form_frame, text="💊 Medicamento:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.medicamento_combo = ttk.Combobox(form_frame, values=self.medicamentos_disponiveis, 
                                            state="readonly", width=17)
        self.medicamento_combo.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 5))
        
        tk.Label(form_frame, text="⏰ Horário (HH:MM):", font=('Arial', 10)).grid(row=1, column=2, sticky='w', pady=5, padx=(20, 0))
        self.horario_entry = tk.Entry(form_frame, font=('Arial', 10), width=8)
        self.horario_entry.grid(row=1, column=3, pady=5)
        
        # Botões intervalos
        intervalos_label = tk.Label(form_frame, text="Intervalos:", font=('Arial', 10))
        intervalos_label.grid(row=2, column=0, sticky='w', pady=10)
        
        intervalos_frame = tk.Frame(form_frame)
        intervalos_frame.grid(row=2, column=1, sticky='w', pady=10)
        
        intervalos = [("6/6h", 6), ("8/8h", 8), ("12/12h", 12), ("24h", 24)]
        for text, h in intervalos:
            btn = tk.Button(intervalos_frame, text=text, command=lambda h=h: self.gerar_intervalos_automaticos(h),
                           bg='#3498db', fg='white', font=('Arial', 8))
            btn.pack(side=tk.LEFT, padx=5)
        
        # Botão adicionar
        adicionar_btn = tk.Button(form_frame, text="➕ Adicionar", command=self.adicionar_paciente, 
                                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'))
        adicionar_btn.grid(row=3, column=0, columnspan=4, pady=15, sticky='ew')
        
        # Treeview
        tree_container = tk.Frame(container)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ('nome', 'quarto', 'medicamento', 'horario', 'status')
        self.tree = ttk.Treeview(tree_container, columns=columns, show='headings', height=15)
        
        self.tree.heading('nome', text='Paciente')
        self.tree.heading('quarto', text='Quarto')
        self.tree.heading('medicamento', text='Medicamento')
        self.tree.heading('horario', text='Horário')
        self.tree.heading('status', text='Status')
        
        self.tree.column('nome', width=200)
        self.tree.column('quarto', width=80)
        self.tree.column('medicamento', width=120)
        self.tree.column('horario', width=80)
        self.tree.column('status', width=120)
        
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Tags de cores
        self.tree.tag_configure('normal', background='white')
        self.tree.tag_configure('1hora', background='#fff3cd')
        self.tree.tag_configure('30min', background='#ffeaa7')
        self.tree.tag_configure('10min', background='#fdcb6e')
        self.tree.tag_configure('1min', background='#e17055')
        self.tree.tag_configure('alarme', background='#d63031', foreground='white')
        self.tree.tag_configure('medicado', background='#00b894')
        
        # Menu contexto
        self.menu_contexto = tk.Menu(self.root, tearoff=0)
        self.menu_contexto.add_command(label="✅ Marcar Medicado", command=self.marcar_medicado)
        self.menu_contexto.add_command(label="✏️ Editar", command=self.editar_paciente)
        self.menu_contexto.add_command(label="🗑️ Remover", command=self.remover_paciente_selecionado)
        self.tree.bind("<Button-3>", self.mostrar_menu_contexto)
    
    def editar_paciente(self):
        """Edita paciente selecionado"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um paciente!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        nome, quarto, med, horario = values[0], values[1], values[2], values[3]
        
        # Janela de edição
        edit_window = tk.Toplevel(self.root)
        edit_window.title("✏️ Editar Paciente")
        edit_window.geometry("500x400")
        
        tk.Label(edit_window, text="Nome:").pack(pady=5)
        nome_entry = tk.Entry(edit_window)
        nome_entry.insert(0, nome)
        nome_entry.pack(pady=5)
        
        tk.Label(edit_window, text="Quarto:").pack(pady=5)
        quarto_entry = tk.Entry(edit_window)
        quarto_entry.insert(0, quarto)
        quarto_entry.pack(pady=5)
        
        tk.Label(edit_window, text="Medicamento:").pack(pady=5)
        med_combo = ttk.Combobox(edit_window, values=self.medicamentos_disponiveis, state="readonly")
        med_combo.set(med)
        med_combo.pack(pady=5)
        
        tk.Label(edit_window, text="Horário (HH:MM):").pack(pady=5)
        horario_entry = tk.Entry(edit_window)
        horario_entry.insert(0, horario)
        horario_entry.pack(pady=5)
        
        def salvar_edicao():
            new_nome = nome_entry.get().strip()
            new_quarto = quarto_entry.get().strip()
            new_med = med_combo.get().strip()
            new_horario = horario_entry.get().strip()
            
            if not all([new_nome, new_quarto, new_med, new_horario]):
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return
            
            try:
                datetime.strptime(new_horario, '%H:%M')
            except ValueError:
                messagebox.showerror("Erro", "Horário deve ser HH:MM!")
                return
            
            # Atualizar self.pacientes
            for p in self.pacientes:
                if p['nome'] == nome and p['medicamento'] == med and p['horario'] == horario:
                    p['nome'] = new_nome
                    p['quarto'] = new_quarto
                    p['medicamento'] = new_med
                    p['horario'] = new_horario
                    break
            
            # Atualizar treeview
            self.tree.set(item, 'nome', new_nome)
            self.tree.set(item, 'quarto', new_quarto)
            self.tree.set(item, 'medicamento', new_med)
            self.tree.set(item, 'horario', new_horario)
            
            edit_window.destroy()
            self.update_dashboard()
            messagebox.showinfo("Sucesso", "Paciente atualizado!")
        
        tk.Button(edit_window, text="Salvar Alterações", command=salvar_edicao, bg='#3498db', fg='white').pack(pady=20)
    
    def setup_config_tab(self):
        config_container = tk.Frame(self.config_frame, bg='#f8f9fa')
        config_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        arduino_frame = tk.LabelFrame(config_container, text="🔌 Arduino", 
                                     font=('Arial', 12, 'bold'), padx=15, pady=15)
        arduino_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(arduino_frame, text="Porta Serial:").grid(row=0, column=0, sticky='w')
        self.porta_var = tk.StringVar(value="COM5")
        tk.Entry(arduino_frame, textvariable=self.porta_var, width=10).grid(row=0, column=1, padx=10)
        
        tk.Button(arduino_frame, text="🔄 Reconectar", command=self.reconectar_arduino,
                 bg='#3498db', fg='white').grid(row=0, column=2, padx=10)
        
        # Mapeamento pinos
        pino_frame = tk.Frame(arduino_frame)
        pino_frame.grid(row=1, column=0, columnspan=3, pady=10)
        
        for med, info in self.mapeamento_medicamentos.items():
            tk.Label(pino_frame, text=f"{med}: Pino {info['pino']}", 
                    bg=info['cor'], fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=10)
        
        tk.Label(pino_frame, text="Alarmes: LEDs 5,6 | Buzzer 7", 
                bg='#95a5a6', fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=10)
        
        tk.Button(arduino_frame, text="🧪 Teste Completo", 
                 command=self.teste_arduino_completo, bg='#e67e22', fg='white',
                 font=('Arial', 10, 'bold')).grid(row=2, column=0, columnspan=3, pady=15)
    
    def reconectar_arduino(self):
        porta = self.porta_var.get()
        try:
            if self.serial_port and self.serial_port.is_open:
                self.serial_port.close()
            self.serial_port = serial.Serial(porta, 9600, timeout=1)
            time.sleep(2)
            self.enviar_configuracao_inicial()
            messagebox.showinfo("Sucesso", f"✅ Reconectado na {porta}!")
        except Exception as e:
            messagebox.showerror("Erro", f"❌ Falha: {str(e)}")
    
    def teste_arduino_completo(self):
        if not self.serial_port or not self.serial_port.is_open:
            messagebox.showwarning("Aviso", "Arduino não conectado!")
            return
        
        try:
            for med in self.medicamentos_disponiveis:
                pino = self.mapeamento_medicamentos[med]['pino']
                self.serial_port.write(f"LED_MED_{pino}\n".encode())
                time.sleep(1)
            self.serial_port.write(b'ALARMES_ON\n')
            time.sleep(2)
            self.serial_port.write(b'TUDO_OFF\n')
            messagebox.showinfo("✅ Teste", "Teste completo executado!")
        except Exception as e:
            messagebox.showerror("Erro", f"❌ Falha: {str(e)}")
    
    def calcular_tempo_restante(self, horario_str):
        agora = datetime.now()
        try:
            horario = datetime.strptime(horario_str, '%H:%M')
            horario_medic = agora.replace(hour=horario.hour, minute=horario.minute, 
                                        second=0, microsecond=0)
            if horario_medic < agora:
                horario_medic += timedelta(days=1)
            return horario_medic - agora
        except:
            return None
    
    def obter_tag_cor(self, tempo_restante):
        if tempo_restante is None:
            return 'normal'
        minutos = tempo_restante.total_seconds() / 60
        if minutos <= 1: return '1min'
        elif minutos <= 10: return '10min'
        elif minutos <= 30: return '30min'
        elif minutos <= 60: return '1hora'
        return 'normal'
    
    def atualizar_cores_treeview(self):
        for item in self.tree.get_children():
            values = self.tree.item(item, 'values')
            if len(values) >= 5:
                horario, status = values[3], values[4]
                if 'ALARM' in status:
                    self.tree.item(item, tags=('alarme',))
                elif 'Medicado' in status:
                    self.tree.item(item, tags=('medicado',))
                else:
                    tempo = self.calcular_tempo_restante(horario)
                    tag = self.obter_tag_cor(tempo)
                    self.tree.item(item, tags=(tag,))
        self.root.after(10000, self.atualizar_cores_treeview)
    
    def adicionar_paciente(self):
        nome, quarto, med, horario = (self.nome_entry.get().strip(),
                                    self.quarto_entry.get().strip(),
                                    self.medicamento_combo.get().strip(),
                                    self.horario_entry.get().strip())
        
        if not all([nome, quarto, med, horario]):
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return
        
        try:
            datetime.strptime(horario, '%H:%M')
        except ValueError:
            messagebox.showerror("Erro", "Horário deve ser HH:MM!")
            return
        
        paciente = {'nome': nome, 'quarto': quarto, 'medicamento': med, 
                   'horario': horario, 'id': len(self.pacientes) + 1, 'status': 'Aguardando'}
        self.pacientes.append(paciente)
        
        item_id = self.tree.insert('', 'end', values=(nome, quarto, med, horario, '⏰ Aguardando'))
        self.item_ids[paciente['id']] = item_id
        
        tempo = self.calcular_tempo_restante(horario)
        tag = self.obter_tag_cor(tempo)
        self.tree.item(item_id, tags=(tag,))
        
        self.nome_entry.delete(0, tk.END)
        self.quarto_entry.delete(0, tk.END)
        self.horario_entry.delete(0, tk.END)
        
        self.update_dashboard()
        messagebox.showinfo("Sucesso", f"{med} adicionado!")
    
    def gerar_intervalos_automaticos(self, horas):
        nome, quarto, med = (self.nome_entry.get().strip(),
                           self.quarto_entry.get().strip(),
                           self.medicamento_combo.get().strip())
        
        if not all([nome, quarto, med]):
            messagebox.showerror("Erro", "Preencha nome, quarto e medicamento!")
            return
        
        agora = datetime.now()
        quantidade = 24 // horas
        horarios = []
        
        for i in range(quantidade):
            horario = (agora + timedelta(hours=i * horas)).strftime('%H:%M')
            horarios.append(horario)
            
            paciente = {'nome': nome, 'quarto': quarto, 'medicamento': med, 
                       'horario': horario, 'id': len(self.pacientes) + 1, 'status': 'Aguardando'}
            self.pacientes.append(paciente)
            
            item_id = self.tree.insert('', 'end', values=(nome, quarto, med, horario, '⏰ Aguardando'))
            self.item_ids[paciente['id']] = item_id
            
            tempo = self.calcular_tempo_restante(horario)
            tag = self.obter_tag_cor(tempo)
            self.tree.item(item_id, tags=(tag,))
        
        self.update_dashboard()
        messagebox.showinfo("Sucesso", f"{quantidade} horários gerados:\n" + "\n".join(horarios))
        self.horario_entry.delete(0, tk.END)
    
    def marcar_medicado(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um paciente!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        nome, med, horario = values[0], values[2], values[3]
        
        # Atualizar treeview
        self.tree.set(item, 'status', '✅ Medicado')
        self.tree.item(item, tags=('medicado',))
        
        # Atualizar self.pacientes
        for p in self.pacientes:
            if p['nome'] == nome and p['medicamento'] == med and p['horario'] == horario:
                p['status'] = 'Medicado'
                break
        
        self.update_dashboard()
        messagebox.showinfo("Sucesso", f"Marcado como medicado!")
    
    def remover_paciente_selecionado(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um paciente!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        nome, med, horario = values[0], values[2], values[3]
        
        if messagebox.askyesno("Confirmar", f"Remover {med} de {nome} às {horario}?"):
            self.tree.delete(item)
            self.pacientes = [p for p in self.pacientes 
                            if not (p['nome'] == nome and p['medicamento'] == med and p['horario'] == horario)]
            self.update_dashboard()
            messagebox.showinfo("Sucesso", "Removido!")
    
    def mostrar_menu_contexto(self, event):
        item = self.tree.identify_row(event.y)
        if item:
            self.tree.selection_set(item)
            self.menu_contexto.post(event.x_root, event.y_root)
    
    def iniciar_verificador_horarios(self):
        def verificar():
            while True:
                agora = datetime.now().strftime('%H:%M')
                for paciente in self.pacientes:
                    if paciente['horario'] == agora and not self.alarme_ativo and paciente.get('status', 'Aguardando') != 'Medicado':
                        self.disparar_alarme(paciente)
                        break
                time.sleep(30)
        thread = threading.Thread(target=verificar, daemon=True)
        thread.start()
    
    def iniciar_verificador_cores(self):
        self.atualizar_cores_treeview()
    
    def disparar_alarme(self, paciente):
        self.alarme_ativo = True
        self.paciente_alarme = paciente
        med = paciente['medicamento']
        
        # Mostrar alarme global
        self.alarme_label.config(text=f"🚨 {med} - {paciente['nome']} - Quarto {paciente['quarto']} 🚨")
        self.alarme_global_frame.pack(fill=tk.X)
        
        # Atualizar treeview
        for item in self.tree.get_children():
            values = self.tree.item(item, 'values')
            if (values[0] == paciente['nome'] and values[2] == med and 
                values[3] == paciente['horario']):
                self.tree.set(item, 'status', '🚨 ALARME!')
                self.tree.item(item, tags=('alarme',))
        
        # Popup alarme
        self.criar_popup_alarme()
        
        # Som PC
        self.tocar_alarme_pc()
        
        # Arduino
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(b'ALARMES_ON\n')
                time.sleep(0.1)
                pino = self.mapeamento_medicamentos[med]['pino']
                self.serial_port.write(f"LED_MED_{pino}\n".encode())
                print(f"🚨 Alarme {med} (pino {pino}) ativado")
            except Exception as e:
                print(f"Erro Arduino alarme: {str(e)}")
        
        # Foco na janela
        self.root.lift()
        self.root.focus_force()
    
    def criar_popup_alarme(self):
        """Cria popup de alarme MAIOR e mais visível"""
        if self.alarme_window and self.alarme_window.winfo_exists():
            return
        
        self.alarme_window = tk.Toplevel(self.root)
        self.alarme_window.title("🚨🚨 ALARME URGENTE - REMEDIOJA 🚨🚨")
        self.alarme_window.geometry("900x800")  # AUMENTADO
        self.alarme_window.configure(bg='#e74c3c')
        self.alarme_window.attributes('-topmost', True)
        self.alarme_window.resizable(False, False)
        self.alarme_window.transient(self.root)
        self.alarme_window.grab_set()
        self.alarme_window.focus_set()
        
        # Frame principal com padding maior
        popup_frame = tk.Frame(self.alarme_window, bg='#e74c3c', padx=60, pady=60)
        popup_frame.pack(fill=tk.BOTH, expand=True)
        
        # ÍCONE ENORME
        icon_label = tk.Label(popup_frame, text="🚨🚨🚨", font=('Arial', 18, 'bold'),
                             bg='#e74c3c', fg='white')
        icon_label.pack(pady=20)
        
        # TÍTULO MAIÚSCULO
        title_label = tk.Label(popup_frame, text="MEDICAMENTO URGENTE!", 
                              font=('Arial', 14, 'bold'),
                              bg='#e74c3c', fg='white')
        title_label.pack(pady=10)
        
        # FRAME DE INFORMAÇÕES COM BACKGROUND
        info_frame = tk.Frame(popup_frame, bg='#c0392b', relief=tk.RAISED, bd=3, padx=20, pady=20)
        info_frame.pack(pady=20, fill=tk.X)
        
        paciente = self.paciente_alarme
        
        # INFORMAÇÕES EM LINHAS SEPARADAS
        info_items = [
            (f"👤 PACIENTE: {paciente['nome']}", ('Arial', 12, 'bold'), 'yellow'),
            (f"🏠 QUARTO: {paciente['quarto']}", ('Arial', 10), 'white'),
            (f"💊 MEDICAMENTO: {paciente['medicamento']}", ('Arial', 12, 'bold'), 'white'),
            (f"⏰ HORÁRIO: {paciente['horario']}", ('Arial', 12), 'white')
        ]
        
        for texto, font, cor in info_items:
            tk.Label(info_frame, text=texto, font=font, bg='#c0392b', fg=cor).pack(pady=8)
        
        # AVISO EM AMARELO BRILHANTE
        aviso_label = tk.Label(popup_frame, text="⚠️ ADMINISTRE O MEDICAMENTO IMEDIATAMENTE! ⚠️", 
                              font=('Arial', 12, 'bold'), bg='#e74c3c', fg='#f1c40f')
        aviso_label.pack(pady=25)
        
        # SEPARADOR
        separator = tk.Frame(popup_frame, height=3, bg='white')
        separator.pack(fill=tk.X, pady=20)
        
        # BOTÃO GIGANTE E DESTACADO
        button_frame = tk.Frame(popup_frame, bg='#e74c3c')
        button_frame.pack(pady=30)
        
        self.confirm_btn = tk.Button(button_frame, 
                                    text="✅ MEDICAMENTO\nADMINISTRADO ✅", 
                                    command=self.parar_alarme,
                                    bg='#27ae60', fg='white',
                                    font=('Arial', 18, 'bold'),
                                    padx=50, pady=25,
                                    relief=tk.RAISED, bd=4,
                                    cursor='hand2',
                                    activebackground='#229954',
                                    activeforeground='white',
                                    width=25,
                                    height=3)
        
        self.confirm_btn.pack()
        
        # EFEITOS VISUAIS NO BOTÃO
        def on_enter(e):
            self.confirm_btn.config(bg='#229954', relief=tk.SUNKEN)
        def on_leave(e):
            self.confirm_btn.config(bg='#27ae60', relief=tk.RAISED)
        
        self.confirm_btn.bind("<Enter>", on_enter)
        self.confirm_btn.bind("<Leave>", on_leave)
        self.confirm_btn.bind("<Return>", lambda e: self.parar_alarme())
        self.confirm_btn.focus_set()
        
        # MENSAGEM FINAL
        final_msg = tk.Label(popup_frame, text="Clique no botão verde ou pressione ENTER", 
                            font=('Arial', 12), bg='#e74c3c', fg='white')
        final_msg.pack(pady=10)
        
        # EFEITO PISCAR MAIS SUAVE
        def piscar():
            if self.alarme_ativo:
                cor = popup_frame.cget('bg')
                nova_cor = '#c0392b' if cor == '#e74c3c' else '#e74c3c'
                popup_frame.config(bg=nova_cor)
                self.alarme_window.after(800, piscar)
        
        piscar()
        
        # SOM INICIAL
        try:
            winsound.Beep(1200, 500)
        except:
            pass
    
    def tocar_alarme_pc(self):
        """Toca alarme no PC"""
        def loop():
            while self.alarme_ativo:
                try:
                    winsound.Beep(800, 300)
                    winsound.Beep(1000, 200)
                except:
                    pass
                time.sleep(1)
        thread = threading.Thread(target=loop, daemon=True)
        thread.start()
    
    def parar_alarme(self):
        """Para alarme atual"""
        self.alarme_ativo = False
        
        if self.alarme_window and self.alarme_window.winfo_exists():
            self.alarme_window.destroy()
            self.alarme_window = None
        
        self.alarme_global_frame.pack_forget()
        
        # Marcar como medicado na treeview e no self.pacientes
        paciente = self.paciente_alarme
        if paciente:
            for item in self.tree.get_children():
                values = self.tree.item(item, 'values')
                if (values[0] == paciente['nome'] and values[2] == paciente['medicamento'] and 
                    values[3] == paciente['horario']):
                    self.tree.set(item, 'status', '✅ Medicado')
                    self.tree.item(item, tags=('medicado',))
                    break
            
            # Atualizar self.pacientes
            for p in self.pacientes:
                if p['nome'] == paciente['nome'] and p['medicamento'] == paciente['medicamento'] and p['horario'] == paciente['horario']:
                    p['status'] = 'Medicado'
                    break
        
        # Atualizar dashboard
        self.update_dashboard()
        
        # Desligar Arduino
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(b'TUDO_OFF\n')
                print("📡 Alarmes desativados no Arduino")
            except:
                pass
        
        self.paciente_alarme = None
    
    def __del__(self):
        """Cleanup ao fechar"""
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(b'TUDO_OFF\n')
                time.sleep(0.1)
                self.serial_port.close()
                print("🔌 Porta serial fechada")
            except:
                pass

def main():
    root = tk.Tk()
    login = LoginScreen(root)
    root.mainloop()

if __name__ == "__main__":
    main()