#!/usr/bin/env bash
# Remove o "Subir no GitHub" do computador e apaga a pasta do projeto
set -e

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Removendo arquivos instalados..."
sudo rm -f /usr/local/bin/subir-github-gui
rm -f "$HOME/.local/share/applications/subir-github-gui.desktop"
rm -f "$HOME/.local/share/nautilus/scripts/Enviar para o GitHub"
rm -f "$HOME/.local/share/nemo/scripts/Enviar para o GitHub"
update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true

# Garante que não vai apagar uma pasta crítica do sistema por acidente
case "$REPO_DIR" in
  "" | "/" | "$HOME" | "/usr" | "/usr/local" | "/opt" | "/etc" | "/var")
    echo "Erro: pasta insegura para remoção ($REPO_DIR)." >&2
    exit 1
    ;;
esac

cd "$HOME"
rm -rf -- "$REPO_DIR"
echo "Removido com sucesso, incluindo a pasta: $REPO_DIR"
