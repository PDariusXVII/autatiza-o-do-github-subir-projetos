#!/usr/bin/env bash
# Instalador do "Subir no GitHub" (Ubuntu / Debian / Mint e derivados)
set -e

VERDE='\033[1;32m'; AZUL='\033[1;36m'; AMARELO='\033[1;33m'; VERMELHO='\033[1;31m'; FIM='\033[0m'
ok()    { echo -e "${VERDE}✔ $1${FIM}"; }
info()  { echo -e "${AZUL}➜ $1${FIM}"; }
aviso() { echo -e "${AMARELO}! $1${FIM}"; }
erro()  { echo -e "${VERMELHO}✘ $1${FIM}"; }

DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$DIR/subir-github-gui.py" ]; then
  erro "Não achei o arquivo subir-github-gui.py ao lado deste instalador."
  echo "  Clone o repositório inteiro e rode o instalador de dentro dele:"
  echo "  git clone https://github.com/PDariusXVII/autatiza-o-do-github-subir-projetos.git"
  echo "  cd autatiza-o-do-github-subir-projetos && ./instalar.sh"
  exit 1
fi

# ---------------------------------------------------------------- sudo ---
if [ "$(id -u)" -eq 0 ]; then
  SUDO=""
elif command -v sudo >/dev/null 2>&1; then
  SUDO="sudo"
else
  erro "Este instalador precisa de 'sudo' (ou de ser rodado como root)."
  echo "  Instale o sudo ou rode: su -c 'bash instalar.sh'"
  exit 1
fi

TEM_APT=0
if command -v apt-get >/dev/null 2>&1 || command -v apt >/dev/null 2>&1; then
  TEM_APT=1
fi

# --------------------------------------------------------- dependências ---
if [ "$TEM_APT" -eq 1 ]; then
  info "Instalando dependências (vai pedir sua senha)..."
  $SUDO apt-get update || aviso "Não consegui atualizar a lista de pacotes (seguindo mesmo assim)."
  $SUDO apt-get install -y python3 python3-tk git || erro "Falha ao instalar python3/python3-tk/git pelo apt."
  if ! $SUDO apt-get install -y gh; then
    aviso "Não consegui instalar o 'gh' pelo apt."
    aviso "Instale pelo guia oficial: https://github.com/cli/cli/blob/trunk/docs/install_linux.md"
  fi
else
  aviso "Sistema sem 'apt' (não é Debian/Ubuntu). Vou verificar o que já existe."
fi

# Verifica se o essencial está disponível
FALTA=""
command -v python3 >/dev/null 2>&1 || FALTA="$FALTA python3"
command -v git     >/dev/null 2>&1 || FALTA="$FALTA git"
if [ -n "$FALTA" ]; then
  erro "Faltou instalar:$FALTA"
  echo "  Instale manualmente e rode o instalador de novo."
  exit 1
fi

if ! python3 -c "import tkinter" >/dev/null 2>&1; then
  erro "O Python não encontrou a biblioteca tkinter (interface gráfica)."
  echo "  Instale com: sudo apt install -y python3-tk"
  exit 1
fi
ok "Dependências ok (python3, tkinter, git$(command -v gh >/dev/null 2>&1 && echo ", gh"))."

# ------------------------------------------------------------- programa ---
info "Instalando o programa..."
$SUDO install -m 755 "$DIR/subir-github-gui.py" /usr/local/bin/subir-github-gui
ok "Comando 'subir-github-gui' instalado."

# ------------------------------------------------------------ atalhos -----
info "Criando atalho no menu de aplicativos..."
mkdir -p "$HOME/.local/share/applications"
cat > "$HOME/.local/share/applications/subir-github-gui.desktop" <<DESK
[Desktop Entry]
Name=Subir no GitHub
Comment=Envie uma pasta para o GitHub com alguns cliques
Exec=subir-github-gui
Path=$HOME
Icon=folder-remote
Terminal=false
Type=Application
Categories=Development;Utility;
DESK
ok "Atalho criado."

info "Criando atalho do botão direito (gerenciador de arquivos Nautilus/Nemo)..."
for ALVO in "$HOME/.local/share/nautilus/scripts" "$HOME/.local/share/nemo/scripts"; do
  mkdir -p "$ALVO"
  cat > "$ALVO/Enviar para o GitHub" <<'SCR'
#!/usr/bin/env bash
# Se você clicou com o botão direito em uma pasta, usa ela; senão usa a pasta aberta.
if [ -n "$1" ] && [ -d "$1" ]; then DIR="$1"; else DIR="$(pwd)"; fi
exec subir-github-gui "$DIR"
SCR
  chmod +x "$ALVO/Enviar para o GitHub"
done
ok "Atalho de botão direito criado (Scripts > Enviar para o GitHub)."

echo
ok "Tudo pronto!"
echo "  • Abra o menu de aplicativos e procure por: Subir no GitHub"
echo "  • Ou, no terminal, dentro da pasta do projeto, digite: subir-github-gui"
if ! command -v gh >/dev/null 2>&1; then
  echo
  aviso "O 'gh' ainda não está instalado: sem ele, o login no GitHub é manual."
  aviso "Instale depois com: sudo apt install -y gh"
fi
