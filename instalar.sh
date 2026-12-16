#!/usr/bin/env bash
# Instalador do "Subir no GitHub" (Ubuntu / Debian / Mint e derivados)
set -e

VERDE='\033[1;32m'; AZUL='\033[1;36m'; AMARELO='\033[1;33m'; VERMELHO='\033[1;31m'; FIM='\033[0m'
ok()   { echo -e "${VERDE}✔ $1${FIM}"; }
info() { echo -e "${AZUL}➜ $1${FIM}"; }
aviso(){ echo -e "${AMARELO}! $1${FIM}"; }

DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$DIR/subir-github-gui.py" ]; then
  echo -e "${VERMELHO}Não achei o arquivo subir-github-gui.py ao lado deste instalador.${FIM}"
  exit 1
fi

info "Instalando dependências (vai pedir sua senha)..."
sudo apt update
sudo apt install -y python3 python3-tk git
if ! sudo apt install -y gh; then
  aviso "Não consegui instalar o 'gh' pelo apt."
  aviso "Instale pelo guia oficial: https://github.com/cli/cli/blob/trunk/docs/install_linux.md"
fi

info "Instalando o programa..."
sudo install -m 755 "$DIR/subir-github-gui.py" /usr/local/bin/subir-github-gui
ok "Comando 'subir-github-gui' instalado."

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
