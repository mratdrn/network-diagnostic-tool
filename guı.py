import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import socket_modules

# =====================================================================
# In accordance with Article 7 of the project guidelines, the interface
# design, tab structure, and button bindings were created with AI assistance.

# The network logic (socket_modules) has been kept completely separate.
# =====================================================================

global_settings = {'timeout': 5.0, 'send_buf': 4096, 'recv_buf': 2048}


class NetworkDiagnosticApp(tk.Tk):
    """Network tools collected in a clean, presentation-friendly interface."""

    NAVY, BLUE, TEAL = "#0B3D68", "#1E88E5", "#16A085"
    BG, TEXT, MUTED = "#EEF6FC", "#1F3A52", "#52738E"

    def __init__(self):
        super().__init__()
        self.title("Network Diagnostic and Tool Package")
        self.geometry("900x700")
        self.minsize(760, 600)
        self.configure(bg=self.BG)
        self.setup_styles()
        self.create_header()
        self.create_notebook()
        self.create_footer()
        self.create_module_a()
        self.create_module_b()
        self.create_module_c()
        self.create_module_d()
        self.create_module_e()
        self.create_module_f()

    def setup_styles(self):
        style = ttk.Style(self)
        style.theme_use('clam')
        style.configure('TNotebook', background=self.BG, borderwidth=0)
        style.configure('TNotebook.Tab', background="#CFE6F7", foreground=self.TEXT,
                        bordercolor="#E1B12C", lightcolor="#E1B12C", darkcolor="#E1B12C",
                        padding=(13, 8), font=('Segoe UI', 9, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', 'white')], foreground=[('selected', self.BLUE)])
        style.configure('Page.TFrame', background='white')
        style.configure('Card.TFrame', background='white')
        style.configure('TLabel', background='white', foreground=self.TEXT, font=('Segoe UI', 10, 'bold'))
        style.configure('Title.TLabel', background='white', foreground=self.NAVY, font=('Segoe UI', 17, 'bold'))
        style.configure('Subtitle.TLabel', background='white', foreground=self.MUTED, font=('Segoe UI', 9, 'bold'))
        style.configure('Section.TLabel', background='white', foreground=self.NAVY, font=('Segoe UI', 10, 'bold'))
        style.configure('Accent.TButton', background=self.BLUE, foreground='white', borderwidth=0,
                        padding=(13, 7), font=('Segoe UI', 9, 'bold'))
        style.map('Accent.TButton', background=[('active', '#156DB8')])
        style.configure('Success.TButton', background=self.TEAL, foreground='white', borderwidth=0,
                        padding=(13, 7), font=('Segoe UI', 9, 'bold'))
        style.map('Success.TButton', background=[('active', '#118672')])
        style.configure('Clear.TButton', background='#DCECF8', foreground=self.TEXT, borderwidth=0,
                        padding=(9, 4), font=('Segoe UI', 8))
        style.map('Clear.TButton', background=[('active', '#C4DDF0')])
        style.configure('TLabelframe', background='white', bordercolor='#C5DCEA', relief='solid')
        style.configure('TLabelframe.Label', background='white', foreground=self.NAVY, font=('Segoe UI', 9, 'bold'))

    def create_header(self):
        header = tk.Frame(self, bg=self.NAVY, height=78)
        header.pack(fill='x')
        header.pack_propagate(False)
        tk.Label(header, text="NETWORK TOOLKIT", bg=self.NAVY, fg="white", font=('Segoe UI', 18, 'bold')).pack(anchor='w', padx=24, pady=(13, 0))
        tk.Label(header, text="Socket diagnostics • Echo testing • Time synchronization • Local chat", bg=self.NAVY,
                 fg="#C4E3FA", font=('Segoe UI', 9, 'bold')).pack(anchor='w', padx=25, pady=(2, 0))

    def create_notebook(self):
        container = tk.Frame(self, bg=self.BG)
        container.pack(expand=True, fill='both', padx=16, pady=(14, 8))
        self.notebook = ttk.Notebook(container)
        self.notebook.pack(expand=True, fill='both')

    def create_footer(self):
        footer = tk.Frame(self, bg=self.NAVY, height=28)
        footer.pack(fill='x', side='bottom')
        footer.pack_propagate(False)
        self.status_var = tk.StringVar(value="Ready — select a module to begin")
        tk.Label(footer, textvariable=self.status_var, bg=self.NAVY, fg="#E0F0FC", font=('Segoe UI', 8, 'bold')).pack(side='left', padx=16)
        tk.Label(footer, text="Local socket tools", bg=self.NAVY, fg="#9DC8E8", font=('Segoe UI', 8, 'bold')).pack(side='right', padx=16)

    def add_page(self, tab_name, title, subtitle):
        page = ttk.Frame(self.notebook, style='Page.TFrame', padding=20)
        self.notebook.add(page, text=tab_name)
        ttk.Label(page, text=title, style='Title.TLabel').pack(anchor='w')
        ttk.Label(page, text=subtitle, style='Subtitle.TLabel').pack(anchor='w', pady=(2, 16))
        return page

    def create_log_panel(self, parent, height=16):
        panel = ttk.Frame(parent, style='Card.TFrame')
        panel.pack(fill='both', expand=True, pady=(12, 0))
        toolbar = ttk.Frame(panel, style='Card.TFrame')
        toolbar.pack(fill='x', pady=(0, 5))
        ttk.Label(toolbar, text="ACTIVITY LOG", style='Section.TLabel').pack(side='left')
        text_widget = scrolledtext.ScrolledText(panel, height=height, wrap='word', relief='flat', borderwidth=1,
                                                 font=('Consolas', 10, 'bold'), bg='#F7FBFE', fg=self.TEXT,
                                                 insertbackground=self.TEXT, padx=10, pady=8)
        ttk.Button(toolbar, text="Clear log", style='Clear.TButton', command=lambda: self.clear_log(text_widget)).pack(side='right')
        text_widget.pack(fill='both', expand=True)
        return text_widget

    def clear_log(self, text_widget):
        text_widget.delete('1.0', tk.END)
        self.set_status("Activity log cleared")

    def set_status(self, message):
        self.status_var.set(message)

    def gui_logger(self, text_widget, message):
        """Çekirdek ağ dosyasından gelen mesajları arayüze yazdırır."""
        text_widget.insert(tk.END, message + "\n")
        text_widget.see(tk.END)

    def create_module_a(self):
        frame = self.add_page('Machine Information', 'Machine Information', 'Retrieve host and local network interface information.')
        ttk.Button(frame, text="Get Information", style='Accent.TButton', command=self.run_module_a).pack(anchor='w')
        self.txt_a = self.create_log_panel(frame, 19)

    def run_module_a(self):
        self.set_status("Retrieving machine information...")
        self.gui_logger(self.txt_a, "-" * 50)
        socket_modules.get_machine_info(lambda msg: self.gui_logger(self.txt_a, msg))
        self.gui_logger(self.txt_a, "")
        self.set_status("Machine information retrieved")

    def create_module_b(self):
        frame = self.add_page('Echo Test', 'Echo Connection Test', 'Send a message to the local echo server and verify its response.')
        controls = ttk.LabelFrame(frame, text=' Test message ', padding=12)
        controls.pack(fill='x')
        ttk.Label(controls, text="Message:").grid(row=0, column=0, padx=(0, 8))
        self.echo_entry = ttk.Entry(controls, width=42)
        self.echo_entry.insert(0, "Hello Echo!")
        self.echo_entry.grid(row=0, column=1, sticky='ew', padx=(0, 10))
        ttk.Button(controls, text="Run Test", style='Accent.TButton', command=self.run_echo).grid(row=0, column=2)
        controls.columnconfigure(1, weight=1)
        self.txt_b = self.create_log_panel(frame, 17)

    def run_echo(self):
        self.set_status("Echo test started...")
        self.gui_logger(self.txt_b, "-" * 50)
        socket_modules.start_echo_test(self.echo_entry.get(), global_settings, lambda msg: self.gui_logger(self.txt_b, msg))
        self.gui_logger(self.txt_b, "")
        self.set_status("Echo test is running")

    def create_module_c(self):
        frame = self.add_page('SNTP Time Check', 'SNTP Time Check', 'Compare your local clock with the public pool.ntp.org service.')
        ttk.Button(frame, text="Get Time from pool.ntp.org", style='Accent.TButton', command=self.run_module_c).pack(anchor='w')
        self.txt_c = self.create_log_panel(frame, 19)

    def run_module_c(self):
        self.set_status("Requesting time from pool.ntp.org...")
        self.gui_logger(self.txt_c, "-" * 50)
        socket_modules.get_sntp_time(global_settings, lambda msg: self.gui_logger(self.txt_c, msg))
        self.gui_logger(self.txt_c, "")
        self.set_status("SNTP time request completed")

    def create_module_d(self):
        frame = self.add_page('Chat', 'Local Chat', 'Start a local server or connect as a client, then exchange messages.')
        controls = ttk.LabelFrame(frame, text=' Connection ', padding=10)
        controls.pack(fill='x')
        self.chat_conn = None

        def set_conn(conn):
            self.chat_conn = conn
            self.set_status("Chat connection established")

        ttk.Button(controls, text="Start as Server", style='Success.TButton', command=lambda: socket_modules.start_chat_server(global_settings, lambda msg: self.gui_logger(self.txt_d, msg), set_conn)).pack(side='left', padx=(0, 8))
        ttk.Button(controls, text="Connect as Client", style='Accent.TButton', command=lambda: socket_modules.start_chat_client(global_settings, lambda msg: self.gui_logger(self.txt_d, msg), set_conn)).pack(side='left')
        self.txt_d = self.create_log_panel(frame, 10)
        message_box = ttk.LabelFrame(frame, text=' New message ', padding=8)
        message_box.pack(fill='x', pady=(10, 0))
        self.chat_entry = ttk.Entry(message_box)
        self.chat_entry.pack(side='left', fill='x', expand=True, padx=(0, 8))
        self.chat_entry.bind('<Return>', lambda event: self.send_chat())
        ttk.Button(message_box, text="Send", style='Accent.TButton', command=self.send_chat).pack(side='right')

    def send_chat(self):
        msg = self.chat_entry.get().strip()
        if self.chat_conn and msg:
            try:
                self.chat_conn.sendall(msg.encode('utf-8'))
                display_msg = f"You: {msg}"
                self.gui_logger(self.txt_d, display_msg)
                socket_modules.save_chat_to_file(display_msg)
                self.chat_entry.delete(0, tk.END)
                self.set_status("Message sent")
            except Exception as e:
                self.gui_logger(self.txt_d, f"Send Error: {e}")
                self.set_status("Message could not be sent")
        elif msg:
            self.gui_logger(self.txt_d, "[System] Connect to a server before sending a message.")
            self.set_status("No active chat connection")

    def create_module_e(self):
        frame = self.add_page('Socket Settings', 'Socket Settings', 'Configure timeout and buffer sizes used by the network tools.')
        settings_card = ttk.LabelFrame(frame, text=' Active settings ', padding=16)
        settings_card.pack(fill='x')
        settings_card.columnconfigure(1, weight=1)
        fields = [('Timeout (seconds):', 'timeout_entry', str(global_settings['timeout'])),
                  ('Send buffer size (bytes):', 'send_entry', str(global_settings['send_buf'])),
                  ('Receive buffer size (bytes):', 'recv_entry', str(global_settings['recv_buf']))]
        for row, (label, attribute, value) in enumerate(fields):
            ttk.Label(settings_card, text=label).grid(row=row, column=0, sticky='w', padx=(0, 12), pady=5)
            entry = ttk.Entry(settings_card, width=25)
            entry.insert(0, value)
            entry.grid(row=row, column=1, sticky='ew', pady=5)
            setattr(self, attribute, entry)
        ttk.Button(settings_card, text="Apply & Save Settings", style='Success.TButton', command=self.apply_settings).grid(row=3, column=0, columnspan=2, sticky='w', pady=(12, 0))
        self.txt_e = self.create_log_panel(frame, 10)

    def apply_settings(self):
        try:
            global_settings['timeout'] = float(self.timeout_entry.get())
            global_settings['send_buf'] = int(self.send_entry.get())
            global_settings['recv_buf'] = int(self.recv_entry.get())
            self.gui_logger(self.txt_e, "-" * 50)
            success = socket_modules.test_socket_settings(global_settings, lambda msg: self.gui_logger(self.txt_e, msg))
            self.gui_logger(self.txt_e, "")
            if success:
                self.set_status("Socket settings updated successfully")
                messagebox.showinfo("Success", "Socket settings updated successfully!")
        except Exception as e:
            self.gui_logger(self.txt_e, f"[Critical Error] Invalid settings: {e}")
            self.set_status("Invalid socket settings")

    def create_module_f(self):
        frame = self.add_page('Error Management', 'Error Management', 'Safely demonstrate how invalid socket settings are handled.')
        notice = tk.Label(frame, text="This test intentionally uses invalid values. The application should remain stable.", bg="#E6F4FD", fg=self.TEXT, anchor='w', padx=12, pady=10, font=('Segoe UI', 9))
        notice.pack(fill='x')
        ttk.Button(frame, text="Trigger Setting Error", style='Accent.TButton', command=self.trigger_error_test).pack(anchor='w', pady=(12, 0))
        self.txt_f = self.create_log_panel(frame, 17)

    def trigger_error_test(self):
        self.set_status("Running error handling demonstration...")
        self.gui_logger(self.txt_f, "-" * 50)
        self.gui_logger(self.txt_f, "Testing Error Catching Mechanism...")
        deliberate_bad_settings = {'timeout': -1, 'send_buf': -4096, 'recv_buf': -2048}
        socket_modules.test_socket_settings(deliberate_bad_settings, lambda msg: self.gui_logger(self.txt_f, msg))
        self.gui_logger(self.txt_f, "")
        self.set_status("Error handling demonstration completed")


if __name__ == "__main__":
    app = NetworkDiagnosticApp()
    app.mainloop()
