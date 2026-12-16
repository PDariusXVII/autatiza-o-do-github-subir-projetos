#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Subir no GitHub  -  envie qualquer pasta para o GitHub com alguns cliques.

Uso:
    subir-github-gui              # abre usando a pasta atual do terminal
    subir-github-gui /caminho     # abre já apontando para uma pasta

Feito para quem nunca usou Git: o programa cuida de login, repositório,
commit e envio, e explica os erros em português simples.
"""
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox, scrolledtext, ttk

APP_NOME = "Subir no GitHub"
VERSAO = "1.0.0"

# ------------------------------------------------------------------ cores ---
COR = {
    "bg": "#0b1020",
    "card": "#151b2e",
    "card2": "#1d2540",
    "borda": "#2b3558",
    "texto": "#e8ecff",
    "suave": "#98a2c8",
    "roxo": "#8b5cf6",
    "azul": "#38bdf8",
    "verde": "#22c55e",
    "amarelo": "#fbbf24",
    "vermelho": "#f87171",
    "rosa": "#f472b6",
    "laranja": "#fb923c",
}
FONTE = "Sans"

IGNORAR_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv",
    ".idea", ".vscode", ".cache", ".gradle", "build", "dist",
}

GITIGNORE_PADRAO = """# Criado automaticamente por "Subir no GitHub"
node_modules/
__pycache__/
*.pyc
.venv/
venv/
.env
.idea/
.vscode/
.gradle/
build/
dist/
*.log
.DS_Store
"""

CATEGORIAS = {
    "codigo": ("Código", "azul",
               {".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".css", ".java", ".kt",
                ".dart", ".sh", ".c", ".cpp", ".h", ".go", ".rs", ".php", ".rb", ".sql"}),
    "imagem": ("Imagem", "rosa",
               {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".bmp"}),
    "doc": ("Documento", "verde", {".md", ".txt", ".pdf", ".doc", ".docx", ".odt"}),
    "dados": ("Dados", "amarelo", {".json", ".yml", ".yaml", ".xml", ".csv", ".toml", ".ini"}),
    "pacote": ("Pacote", "laranja", {".zip", ".deb", ".tar", ".gz", ".apk", ".7z", ".rar"}),
}

NOMES_PASSOS = ["Identidade", "Login GitHub", "Pasta", "Repositório", "Arquivos", "Commit", "Envio"]
LIMITE_GITHUB = 100 * 1024 * 1024  # 100 MB


# ---------------------------------------------------------------- helpers ---
def mistura(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def formatar_tamanho(n):
    if n >= 1024 ** 2:
        return f"{n / 1024 ** 2:.1f} MB"
    if n >= 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n} B"


def normalizar_repo(texto):
    r = texto.strip()
    r = re.sub(r"^(https?://)?(www\.)?github\.com/", "", r)
    r = re.sub(r"^git@github\.com:", "", r)
    if r.endswith(".git"):
        r = r[:-4]
    return r.strip("/")


def categoria_do_arquivo(nome):
    ext = os.path.splitext(nome)[1].lower()
    for chave, (rotulo, cor, exts) in CATEGORIAS.items():
        if ext in exts:
            return chave, rotulo
    return "outro", "Arquivo"


def explicar_erro(saida):
    """Traduz erros comuns do git/gh para português simples."""
    t = saida.lower()
    if "gh001" in t or "larger than 100" in t or "exceeds github's file size" in t:
        return ("Existe um arquivo maior que 100 MB na pasta e o GitHub não aceita. "
                "Tire esse arquivo da pasta (ou use o Git LFS) e tente de novo.")
    if "name already exists" in t:
        return "Já existe um repositório com esse nome na sua conta. Use outro nome."
    if "repository not found" in t or "could not resolve to a repository" in t:
        return ("Repositório não encontrado. Confira o nome (usuario/repositorio) "
                "ou marque 'Criar o repositório automaticamente'.")
    if "non-fast-forward" in t or "fetch first" in t or "[rejected]" in t or "failed to push some refs" in t:
        return ("O GitHub já tem arquivos diferentes dos seus. Se quiser SUBSTITUIR o que está lá "
                "pelo conteúdo da sua pasta, marque 'Forçar envio' e tente de novo.")
    if ("authentication failed" in t or "could not read username" in t
            or "permission denied" in t or "403" in t or "invalid username or password" in t):
        return ("Problema de login ou permissão. Confirme que a conta autorizada no navegador é a "
                "DONA do repositório e tente novamente.")
    if "could not resolve host" in t or "unable to access" in t or "network is unreachable" in t:
        return "Sem conexão com a internet (ou o GitHub está fora do ar). Verifique sua rede."
    return ""


class Falha(Exception):
    """Erro 'esperado' do fluxo, com mensagem amigável."""


# ----------------------------------------------------------------- widgets ---
class Botao(tk.Label):
    """Botão plano e colorido (Label com hover)."""

    def __init__(self, master, texto, comando, cor, fg="#ffffff", pad=(18, 9), tamanho=10):
        super().__init__(master, text=texto, bg=cor, fg=fg, cursor="hand2",
                         padx=pad[0], pady=pad[1], font=(FONTE, tamanho, "bold"))
        self.cor = cor
        self.fg_normal = fg
        self.hover = mistura(cor, "#ffffff", 0.18)
        self.comando = comando
        self.ativo = True
        self.bind("<Enter>", lambda e: self.ativo and self.configure(bg=self.hover))
        self.bind("<Leave>", lambda e: self.configure(bg=self.cor if self.ativo else COR["borda"]))
        self.bind("<Button-1>", self._clique)

    def _clique(self, _evento):
        if self.ativo and self.comando:
            self.comando()

    def definir_ativo(self, ativo, texto=None):
        self.ativo = ativo
        self.configure(bg=self.cor if ativo else COR["borda"],
                       fg=self.fg_normal if ativo else COR["suave"],
                       cursor="hand2" if ativo else "arrow")
        if texto:
            self.configure(text=texto)


def criar_card(master, titulo, cor_titulo):
    externo = tk.Frame(master, bg=COR["card"], highlightbackground=COR["borda"], highlightthickness=1)
    cab = tk.Frame(externo, bg=COR["card"])
    cab.pack(fill="x", padx=12, pady=(9, 3))
    tk.Frame(cab, bg=cor_titulo, width=4, height=15).pack(side="left", padx=(0, 8))
    tk.Label(cab, text=titulo, bg=COR["card"], fg=cor_titulo,
             font=(FONTE, 10, "bold")).pack(side="left")
    corpo = tk.Frame(externo, bg=COR["card"])
    corpo.pack(fill="both", expand=True, padx=12, pady=(2, 10))
    return externo, corpo


def criar_campo(master, valor=""):
    e = tk.Entry(master, bg=COR["card2"], fg=COR["texto"], insertbackground=COR["texto"],
                 relief="flat", font=(FONTE, 10), highlightthickness=1,
                 highlightbackground=COR["borda"], highlightcolor=COR["roxo"])
    e.insert(0, valor)
    return e


def criar_check(master, texto, variavel, cor=None):
    return tk.Checkbutton(master, text=texto, variable=variavel, bg=COR["card"],
                          fg=cor or COR["texto"], selectcolor=COR["card2"],
                          activebackground=COR["card"], activeforeground=cor or COR["texto"],
                          highlightthickness=0, bd=0, font=(FONTE, 9), cursor="hand2")


# --------------------------------------------------------------------- app ---
class App:
    def __init__(self, root, pasta):
        self.root = root
        self.pasta = pasta
        self.q = queue.Queue()
        self.ocupado = False
        self.passos_ok = 0
        self.chips = []

        root.title(f"{APP_NOME} — enviar pasta para o GitHub")
        altura = min(860, root.winfo_screenheight() - 90)
        root.geometry(f"900x{altura}")
        root.minsize(840, 700)
        root.configure(bg=COR["bg"])

        self._estilo()
        self._cabecalho()

        corpo = tk.Frame(root, bg=COR["bg"])
        corpo.pack(fill="both", expand=True, padx=16, pady=(10, 14))
        self.corpo = corpo

        # partes de baixo primeiro (garantem espaço), depois as de cima
        self._bloco_log(corpo)
        self._bloco_botao(corpo)
        self._bloco_passos(corpo)
        self._bloco_pasta(corpo)
        self._bloco_form(corpo)
        self._bloco_arquivos(corpo)

        self.atualizar_pasta(self.pasta, inicial=True)
        self.root.after(80, self._processar_fila)

    # ---------------------------------------------------------- estilo ---
    def _estilo(self):
        s = ttk.Style()
        s.theme_use("clam")
        s.configure("Treeview", background=COR["card2"], fieldbackground=COR["card2"],
                    foreground=COR["texto"], rowheight=24, borderwidth=0, font=(FONTE, 9),
                    bordercolor=COR["card2"], lightcolor=COR["card2"], darkcolor=COR["card2"])
        s.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        s.map("Treeview", background=[("selected", COR["roxo"])],
              foreground=[("selected", "#ffffff")])
        s.configure("Treeview.Heading", background=COR["borda"], foreground=COR["texto"],
                    relief="flat", font=(FONTE, 9, "bold"), borderwidth=0)
        s.map("Treeview.Heading", background=[("active", COR["roxo"])])
        s.configure("Vertical.TScrollbar", background=COR["borda"], troughcolor=COR["card2"],
                    bordercolor=COR["card2"], arrowcolor=COR["texto"], relief="flat",
                    lightcolor=COR["borda"], darkcolor=COR["borda"], gripcount=0)
        s.map("Vertical.TScrollbar", background=[("active", COR["roxo"])])
        s.configure("Horizontal.TProgressbar", troughcolor=COR["card2"], background=COR["verde"],
                    bordercolor=COR["card2"], lightcolor=COR["verde"], darkcolor=COR["verde"],
                    thickness=10)

    # ------------------------------------------------------- cabeçalho ---
    def _cabecalho(self):
        self.cab = tk.Canvas(self.root, height=92, highlightthickness=0, bg=COR["bg"])
        self.cab.pack(fill="x")
        self.cab.bind("<Configure>", self._desenhar_cabecalho)

    def _desenhar_cabecalho(self, _evento=None):
        c = self.cab
        c.delete("all")
        w = max(c.winfo_width(), 10)
        h = 92
        for x in range(0, w, 3):
            t = x / w
            cor = mistura(COR["roxo"], COR["azul"], t) if t < 0.65 else mistura(COR["azul"], COR["verde"], (t - 0.65) / 0.35)
            c.create_rectangle(x, 0, x + 3, h, outline="", fill=mistura(cor, COR["bg"], 0.25))
        c.create_text(28, 34, anchor="w", text=APP_NOME, fill="#ffffff", font=(FONTE, 22, "bold"))
        c.create_text(30, 66, anchor="w",
                      text="Envie qualquer pasta para o GitHub sem digitar comandos",
                      fill="#eaf0ff", font=(FONTE, 10))
        c.create_text(w - 24, 70, anchor="e", text=f"v{VERSAO}", fill="#dbe4ff", font=(FONTE, 9))

    # ----------------------------------------------------------- pasta ---
    def _bloco_pasta(self, pai):
        card, corpo = criar_card(pai, "1 · PASTA DO PROJETO", COR["azul"])
        card.pack(fill="x", pady=(0, 8))
        linha = tk.Frame(corpo, bg=COR["card"])
        linha.pack(fill="x")
        self.lbl_pasta = tk.Label(linha, text="", bg=COR["card"], fg=COR["azul"],
                                  font=(FONTE, 10, "bold"), anchor="w")
        self.lbl_pasta.pack(side="left", fill="x", expand=True)
        Botao(linha, "Escolher outra pasta…", self.escolher_pasta, COR["azul"],
              fg="#06223a", pad=(14, 6), tamanho=9).pack(side="right")

    # ------------------------------------------------------ formulário ---
    def _bloco_form(self, pai):
        card, corpo = criar_card(pai, "2 · SEUS DADOS E O REPOSITÓRIO", COR["roxo"])
        card.pack(fill="x", pady=(0, 8))
        corpo.columnconfigure(1, weight=1)
        corpo.columnconfigure(3, weight=1)

        def rotulo(texto, l, c):
            tk.Label(corpo, text=texto, bg=COR["card"], fg=COR["suave"],
                     font=(FONTE, 9, "bold")).grid(row=l, column=c, sticky="w", padx=(0, 8), pady=4)

        rotulo("Seu nome", 0, 0)
        self.e_nome = criar_campo(corpo)
        self.e_nome.grid(row=0, column=1, sticky="ew", ipady=4, padx=(0, 16))
        rotulo("Seu e-mail", 0, 2)
        self.e_email = criar_campo(corpo)
        self.e_email.grid(row=0, column=3, sticky="ew", ipady=4)

        rotulo("Repositório", 1, 0)
        self.e_repo = criar_campo(corpo)
        self.e_repo.grid(row=1, column=1, sticky="ew", ipady=4, padx=(0, 16))
        rotulo("Mensagem", 1, 2)
        self.e_msg = criar_campo(corpo, "Primeiro envio do projeto")
        self.e_msg.grid(row=1, column=3, sticky="ew", ipady=4)

        tk.Label(corpo, text="Formato: usuario/nome-do-projeto (ou cole o link)",
                 bg=COR["card"], fg=COR["suave"], font=(FONTE, 8)).grid(
            row=2, column=1, sticky="w", pady=(0, 4))
        tk.Label(corpo, text="Em poucas palavras, o que você está enviando",
                 bg=COR["card"], fg=COR["suave"], font=(FONTE, 8)).grid(
            row=2, column=3, sticky="w", pady=(0, 4))

        opc = tk.Frame(corpo, bg=COR["card"])
        opc.grid(row=3, column=0, columnspan=4, sticky="ew", pady=(4, 0))
        self.var_criar = tk.BooleanVar(value=True)
        self.var_privado = tk.BooleanVar(value=True)
        self.var_ignorar = tk.BooleanVar(value=True)
        self.var_force = tk.BooleanVar(value=False)
        l1 = tk.Frame(opc, bg=COR["card"])
        l1.pack(fill="x")
        criar_check(l1, "Criar o repositório automaticamente se não existir",
                    self.var_criar, COR["verde"]).pack(side="left", padx=(0, 14))
        criar_check(l1, "Repositório privado", self.var_privado, COR["amarelo"]).pack(side="left")
        l2 = tk.Frame(opc, bg=COR["card"])
        l2.pack(fill="x")
        criar_check(l2, "Ignorar pastas pesadas (.gitignore)", self.var_ignorar,
                    COR["azul"]).pack(side="left", padx=(0, 14))
        criar_check(l2, "Forçar envio (substitui o que já está no GitHub)", self.var_force,
                    COR["vermelho"]).pack(side="left")

    # --------------------------------------------------------- arquivos ---
    def _bloco_arquivos(self, pai):
        card, corpo = criar_card(pai, "3 · ARQUIVOS QUE SERÃO ENVIADOS", COR["verde"])
        card.pack(fill="both", expand=True, pady=(0, 8))
        barra = tk.Frame(corpo, bg=COR["card"])
        barra.pack(fill="x", pady=(0, 6))
        self.lbl_total = tk.Label(barra, text="Carregando…", bg=COR["card"], fg=COR["verde"],
                                  font=(FONTE, 9, "bold"))
        self.lbl_total.pack(side="left")
        Botao(barra, "Atualizar lista", self.listar_arquivos, COR["verde"],
              fg="#04210f", pad=(12, 4), tamanho=9).pack(side="right")

        quadro = tk.Frame(corpo, bg=COR["card2"])
        quadro.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(quadro, columns=("arquivo", "tipo", "tamanho"),
                                 show="headings", height=4)
        self.tree.heading("arquivo", text="Arquivo")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("tamanho", text="Tamanho")
        self.tree.column("arquivo", width=520)
        self.tree.column("tipo", width=100, anchor="center")
        self.tree.column("tamanho", width=100, anchor="e")
        for chave, (_r, cor, _e) in CATEGORIAS.items():
            self.tree.tag_configure(chave, foreground=COR[cor])
        self.tree.tag_configure("outro", foreground=COR["texto"])
        self.tree.tag_configure("grande", foreground=COR["vermelho"])
        sb = ttk.Scrollbar(quadro, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    # ------------------------------------------------------------ passos ---
    def _bloco_passos(self, pai):
        quadro = tk.Frame(pai, bg=COR["bg"])
        quadro.pack(side="bottom", fill="x", pady=(0, 8))
        linha = tk.Frame(quadro, bg=COR["bg"])
        linha.pack(fill="x")
        for nome in NOMES_PASSOS:
            lbl = tk.Label(linha, text=f"●  {nome}", bg=COR["card2"], fg=COR["suave"],
                           padx=9, pady=5, font=(FONTE, 9, "bold"))
            lbl.pack(side="left", padx=(0, 6))
            self.chips.append(lbl)
        self.barra = ttk.Progressbar(quadro, maximum=len(NOMES_PASSOS), value=0)
        self.barra.pack(fill="x", pady=(8, 0))

    def _chip(self, i, estado):
        lbl = self.chips[i]
        nome = NOMES_PASSOS[i]
        if estado == "ativo":
            lbl.configure(text=f"▶  {nome}", bg=COR["amarelo"], fg="#2a1f00")
        elif estado == "ok":
            lbl.configure(text=f"✔  {nome}", bg=COR["verde"], fg="#04210f")
        elif estado == "erro":
            lbl.configure(text=f"✖  {nome}", bg=COR["vermelho"], fg="#2b0606")
        else:
            lbl.configure(text=f"●  {nome}", bg=COR["card2"], fg=COR["suave"])

    # ------------------------------------------------------------ botão ---
    def _bloco_botao(self, pai):
        # faixa do código de login (escondida até ser necessária)
        self.banner = tk.Frame(pai, bg=COR["amarelo"])
        tk.Label(self.banner, text="Digite este código na página do GitHub que abriu no navegador:",
                 bg=COR["amarelo"], fg="#2a1f00", font=(FONTE, 10, "bold")).pack(side="left", padx=12, pady=8)
        self.lbl_codigo = tk.Label(self.banner, text="", bg="#2a1f00", fg=COR["amarelo"],
                                   font=("Monospace", 16, "bold"), padx=12, pady=2)
        self.lbl_codigo.pack(side="left")
        Botao(self.banner, "Copiar", self.copiar_codigo, COR["roxo"], pad=(12, 5), tamanho=9).pack(
            side="left", padx=10)

        self.frame_botao = tk.Frame(pai, bg=COR["bg"])
        self.frame_botao.pack(side="bottom", fill="x", pady=(0, 8))
        self.btn = Botao(self.frame_botao, "Conectar e enviar tudo para o GitHub",
                         self.iniciar, COR["roxo"], pad=(26, 12), tamanho=12)
        self.btn.pack(fill="x")

    # -------------------------------------------------------------- log ---
    def _bloco_log(self, pai):
        card, corpo = criar_card(pai, "ACOMPANHE O PROGRESSO", COR["rosa"])
        card.pack(side="bottom", fill="x")
        self.log_box = scrolledtext.ScrolledText(
            corpo, height=6, state="disabled", bg="#0a0e1a", fg=COR["texto"],
            insertbackground=COR["texto"], relief="flat", font=("Monospace", 9),
            highlightthickness=0, wrap="word")
        self.log_box.pack(fill="x")
        for tag, cor in (("cmd", COR["azul"]), ("ok", COR["verde"]), ("erro", COR["vermelho"]),
                         ("aviso", COR["amarelo"]), ("info", COR["suave"]), ("titulo", COR["rosa"])):
            self.log_box.tag_configure(tag, foreground=cor)
        self.log_box.tag_configure("titulo", font=("Monospace", 9, "bold"))
        self.log_box.tag_configure("normal", foreground=COR["texto"])

    def log(self, texto, tag="normal"):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", texto + "\n", tag)
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    # ------------------------------------------------------ ações de UI ---
    def escolher_pasta(self):
        if self.ocupado:
            return
        nova = filedialog.askdirectory(initialdir=self.pasta, title="Escolha a pasta do seu projeto")
        if nova:
            self.atualizar_pasta(nova)

    def atualizar_pasta(self, pasta, inicial=False):
        self.pasta = pasta
        self.lbl_pasta.configure(text=pasta)
        if not self.e_nome.get():
            self.e_nome.insert(0, self.silencioso(["git", "config", "--global", "user.name"]))
        if not self.e_email.get():
            self.e_email.insert(0, self.silencioso(["git", "config", "--global", "user.email"]))
        repo = self.detectar_repo()
        if repo:
            self.e_repo.delete(0, "end")
            self.e_repo.insert(0, repo)
        self.listar_arquivos()
        if inicial:
            self.log("Bem-vindo! Confira a pasta, preencha os dados e clique no botão roxo.", "info")
            if self.pasta in (os.path.expanduser("~"), "/"):
                self.log("Atenção: você está na pasta pessoal. Clique em 'Escolher outra pasta…' "
                         "e selecione a pasta do seu projeto.", "aviso")

    def silencioso(self, cmd):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, cwd=self.pasta)
            return r.stdout.strip()
        except Exception:
            return ""

    def detectar_repo(self):
        url = self.silencioso(["git", "remote", "get-url", "origin"])
        if "github.com" in url:
            return normalizar_repo(url)
        return ""

    def obter_arquivos(self):
        if os.path.isdir(os.path.join(self.pasta, ".git")) and shutil.which("git"):
            try:
                r = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"],
                                   capture_output=True, text=True, cwd=self.pasta)
                if r.returncode == 0:
                    rels = [p for p in r.stdout.split("\0") if p]
                    return [p for p in rels if os.path.isfile(os.path.join(self.pasta, p))]
            except Exception:
                pass
        achados = []
        for raiz, dirs, nomes in os.walk(self.pasta):
            dirs[:] = sorted(d for d in dirs if d != ".git" and not (
                self.var_ignorar.get() and d in IGNORAR_DIRS))
            for n in sorted(nomes):
                achados.append(os.path.relpath(os.path.join(raiz, n), self.pasta))
        return achados

    def listar_arquivos(self):
        self.tree.delete(*self.tree.get_children())
        arquivos = self.obter_arquivos()
        total_bytes = 0
        grandes = 0
        for rel in arquivos[:5000]:
            try:
                tam = os.path.getsize(os.path.join(self.pasta, rel))
            except OSError:
                tam = 0
            total_bytes += tam
            chave, rotulo = categoria_do_arquivo(rel)
            tag = chave
            if tam >= LIMITE_GITHUB:
                tag, grandes = "grande", grandes + 1
            self.tree.insert("", "end", values=(rel, rotulo, formatar_tamanho(tam)), tags=(tag,))
        extra = f"  (mostrando 5000 de {len(arquivos)})" if len(arquivos) > 5000 else ""
        texto = f"{len(arquivos)} arquivo(s) · {formatar_tamanho(total_bytes)}{extra}"
        if grandes:
            texto += f"  ·  {grandes} acima de 100 MB (o GitHub vai recusar!)"
            self.lbl_total.configure(fg=COR["vermelho"])
        else:
            self.lbl_total.configure(fg=COR["verde"])
        self.lbl_total.configure(text=texto)

    def copiar_codigo(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.lbl_codigo.cget("text"))
        self.log("Código copiado para a área de transferência.", "ok")

    # --------------------------------------------------------- iniciar ---
    def iniciar(self):
        if self.ocupado:
            return
        nome = self.e_nome.get().strip()
        email = self.e_email.get().strip()
        repo = normalizar_repo(self.e_repo.get())
        msg = self.e_msg.get().strip() or "Primeiro envio do projeto"

        if self.pasta in (os.path.expanduser("~"), "/"):
            messagebox.showerror("Pasta inválida",
                                 "Você selecionou a pasta pessoal (ou a raiz do sistema).\n"
                                 "Escolha a pasta do seu projeto.")
            return
        if not nome or not email or not repo:
            messagebox.showwarning("Faltam dados", "Preencha seu nome, seu e-mail e o repositório.")
            return
        if not re.match(r"^[\w.-]+/[\w.-]+$", repo):
            messagebox.showwarning("Repositório inválido",
                                   "Use o formato  usuario/nome-do-projeto  (sem espaços).")
            return
        if self.var_force.get() and not messagebox.askyesno(
                "Tem certeza?",
                "O envio forçado SUBSTITUI o que já está no GitHub pelo conteúdo desta pasta.\n\nContinuar?"):
            return

        self.e_repo.delete(0, "end")
        self.e_repo.insert(0, repo)
        self.ocupado = True
        self.passos_ok = 0
        self.barra.configure(value=0)
        for i in range(len(NOMES_PASSOS)):
            self._chip(i, "pendente")
        self.banner.pack_forget()
        self.btn.definir_ativo(False, "Enviando… aguarde")
        self.log("", "normal")
        self.log("══════════  NOVO ENVIO  ══════════", "titulo")
        config = dict(pasta=self.pasta, nome=nome, email=email, repo=repo, msg=msg,
                      criar=self.var_criar.get(), privado=self.var_privado.get(),
                      ignorar=self.var_ignorar.get(), force=self.var_force.get())
        threading.Thread(target=self.processo, args=(config,), daemon=True).start()

    # ---------------------------------------------- trabalho em segundo plano ---
    def rodar(self, cmd, pasta, mostrar=True):
        """Executa um comando, envia a saída para o log e devolve (código, saída)."""
        if mostrar:
            self.q.put(("log", "$ " + " ".join(cmd), "cmd"))
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0", LC_ALL="C.UTF-8")
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                stdin=subprocess.DEVNULL, text=True, cwd=pasta, env=env)
        linhas = []
        for linha in proc.stdout:
            linha = linha.rstrip()
            linhas.append(linha)
            if "one-time code" in linha:
                m = re.search(r"\b[A-Z0-9]{4}-[A-Z0-9]{4}\b", linha)
                if m:
                    self.q.put(("codigo", m.group(0)))
                    webbrowser.open("https://github.com/login/device")
            if mostrar and linha:
                baixo = linha.lower()
                tag = "erro" if ("fatal" in baixo or "error" in baixo or "erro" in baixo) else \
                      "aviso" if "warning" in baixo else "normal"
                self.q.put(("log", linha, tag))
        proc.wait()
        return proc.returncode, "\n".join(linhas)

    def exigir(self, cmd, pasta, mostrar=True):
        rc, saida = self.rodar(cmd, pasta, mostrar)
        if rc != 0:
            raise Falha(explicar_erro(saida) or f"O comando falhou: {' '.join(cmd)}")
        return saida

    def processo(self, c):
        P = self.q.put
        pasta = c["pasta"]
        atual = 0

        def passo(i, estado="ativo"):
            nonlocal atual
            atual = i
            P(("passo", i, estado))

        try:
            for exe, dica in (("git", "sudo apt install -y git"), ("gh", "sudo apt install -y gh")):
                if not shutil.which(exe):
                    raise Falha(f"O programa '{exe}' não está instalado. Rode no terminal:  {dica}")

            # 1) identidade
            passo(0)
            self.exigir(["git", "config", "--global", "user.name", c["nome"]], pasta)
            self.exigir(["git", "config", "--global", "user.email", c["email"]], pasta)
            passo(0, "ok")

            # 2) login
            passo(1)
            rc, _ = self.rodar(["gh", "auth", "status"], pasta)
            if rc != 0:
                P(("log", "Você ainda não está conectado ao GitHub. Vou abrir o navegador…", "aviso"))
                self.exigir(["gh", "auth", "login", "--hostname", "github.com",
                             "--git-protocol", "https", "--web"], pasta)
                P(("log", "Login concluído!", "ok"))
            P(("esconder_banner",))
            self.exigir(["gh", "auth", "setup-git"], pasta)
            passo(1, "ok")

            # 3) pasta / git init
            passo(2)
            gi = os.path.join(pasta, ".gitignore")
            if c["ignorar"] and not os.path.exists(gi):
                with open(gi, "w", encoding="utf-8") as f:
                    f.write(GITIGNORE_PADRAO)
                P(("log", "Criei um .gitignore para não enviar pastas pesadas.", "info"))
            if not os.path.isdir(os.path.join(pasta, ".git")):
                self.exigir(["git", "init"], pasta)
            tem_commits = self.rodar(["git", "rev-parse", "--verify", "HEAD"], pasta, False)[0] == 0
            if tem_commits:
                self.exigir(["git", "branch", "-M", "main"], pasta)
            else:
                self.exigir(["git", "symbolic-ref", "HEAD", "refs/heads/main"], pasta)
            passo(2, "ok")

            # 4) repositório
            passo(3)
            if c["criar"]:
                existe = self.rodar(["gh", "repo", "view", c["repo"]], pasta, False)[0] == 0
                if existe:
                    P(("log", f"O repositório {c['repo']} já existe no GitHub.", "info"))
                else:
                    visib = "--private" if c["privado"] else "--public"
                    self.exigir(["gh", "repo", "create", c["repo"], visib], pasta)
                    P(("log", "Repositório criado!", "ok"))
            url = f"https://github.com/{c['repo']}.git"
            if self.rodar(["git", "remote", "get-url", "origin"], pasta, False)[0] == 0:
                self.exigir(["git", "remote", "set-url", "origin", url], pasta)
            else:
                self.exigir(["git", "remote", "add", "origin", url], pasta)
            passo(3, "ok")

            # 5) adicionar
            passo(4)
            self.exigir(["git", "add", "-A"], pasta)
            passo(4, "ok")

            # 6) commit
            passo(5)
            mudancas = self.rodar(["git", "status", "--porcelain"], pasta, False)[1].strip()
            if mudancas:
                self.exigir(["git", "commit", "-m", c["msg"]], pasta)
            elif tem_commits:
                P(("log", "Nada de novo para registrar — vou enviar o que já está salvo.", "info"))
            else:
                raise Falha("A pasta está vazia ou todos os arquivos foram ignorados. "
                            "Coloque seus arquivos na pasta e tente de novo.")
            passo(5, "ok")

            # 7) enviar
            passo(6)
            cmd = ["git", "push", "-u", "origin", "main"]
            if c["force"]:
                cmd.append("--force")
            self.exigir(cmd, pasta)
            passo(6, "ok")
            P(("fim", True, c["repo"]))

        except Falha as e:
            P(("log", f"ERRO: {e}", "erro"))
            P(("passo", atual, "erro"))
            P(("fim", False, c["repo"]))
        except Exception as e:  # imprevisto
            P(("log", f"ERRO inesperado: {e}", "erro"))
            P(("passo", atual, "erro"))
            P(("fim", False, c["repo"]))

    # ------------------------------------------- fila (thread → interface) ---
    def _processar_fila(self):
        try:
            while True:
                item = self.q.get_nowait()
                tipo = item[0]
                if tipo == "log":
                    self.log(item[1], item[2])
                elif tipo == "passo":
                    _, i, estado = item
                    self._chip(i, estado)
                    if estado == "ok":
                        self.passos_ok += 1
                        self.barra.configure(value=self.passos_ok)
                elif tipo == "codigo":
                    self.lbl_codigo.configure(text=item[1])
                    self.banner.pack(side="bottom", fill="x", pady=(0, 8), after=self.frame_botao)
                    self.log(f"Código de autorização: {item[1]}", "aviso")
                elif tipo == "esconder_banner":
                    self.banner.pack_forget()
                elif tipo == "fim":
                    self._finalizar(item[1], item[2])
        except queue.Empty:
            pass
        self.root.after(80, self._processar_fila)

    def _finalizar(self, sucesso, repo):
        self.ocupado = False
        self.btn.definir_ativo(True, "Conectar e enviar tudo para o GitHub")
        self.banner.pack_forget()
        if sucesso:
            link = f"https://github.com/{repo}"
            self.log(f"SUCESSO! Seu projeto está em {link}", "ok")
            if messagebox.askyesno("Pronto!",
                                   f"Projeto enviado com sucesso para:\n{link}\n\nAbrir no navegador agora?"):
                webbrowser.open(link)
        else:
            messagebox.showerror("Algo deu errado",
                                 "O envio não terminou. Leia a mensagem em vermelho no log "
                                 "(parte de baixo da janela) — ela explica o que fazer.")


def main():
    pasta = os.getcwd()
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
        pasta = os.path.abspath(sys.argv[1])
    root = tk.Tk()
    App(root, pasta)
    root.mainloop()


if __name__ == "__main__":
    main()
