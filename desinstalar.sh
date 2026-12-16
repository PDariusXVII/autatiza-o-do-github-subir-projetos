#!/usr/bin/env bash
# Remove o "Subir no GitHub" do computador (não mexe nos seus projetos)
sudo rm -f /usr/local/bin/subir-github-gui
rm -f "$HOME/.local/share/applications/subir-github-gui.desktop"
rm -f "$HOME/.local/share/nautilus/scripts/Enviar para o GitHub"
rm -f "$HOME/.local/share/nemo/scripts/Enviar para o GitHub"
echo "Removido com sucesso."
