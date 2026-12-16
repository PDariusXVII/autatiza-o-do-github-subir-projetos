<div align="center">

# 🚀 Subir no GitHub

**Envie qualquer pasta para o GitHub com alguns cliques — sem decorar comando nenhum.**

![Linux](https://img.shields.io/badge/Linux-Ubuntu%20%7C%20Debian%20%7C%20Mint-orange?logo=linux&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

<img src="[imagens/tela-principal.png](https://github.com/PDariusXVII/autatiza-o-do-github-subir-projetos/blob/main/tela-principal.png?raw=true)" alt="Tela principal do Subir no GitHub" width="640">

</div>

---

## O que é?

Um programa com **janela gráfica** que automatiza todo o caminho até o GitHub:
configurar o Git, fazer login, criar o repositório, juntar os arquivos, registrar (commit) e enviar (push).
Foi pensado para **quem nunca usou Git** e tem medo do terminal.

## ✨ Recursos

- 🎨 Interface escura, colorida e fácil de entender
- 📁 Escolha da pasta por janela (ou abre direto na pasta do terminal)
- 📋 Lista de todos os arquivos que serão enviados, com tipo, tamanho e cores
- 🔴 Aviso de arquivos acima de **100 MB** (limite do GitHub) antes de enviar
- 🔐 Login no GitHub pelo navegador, com o código de autorização em destaque e botão **Copiar**
- 🆕 Cria o repositório automaticamente (público ou privado) se ele ainda não existir
- 🧹 Cria um `.gitignore` para não enviar `node_modules`, `venv`, `__pycache__` etc.
- 🧭 Etapas coloridas + barra de progresso + log em tempo real
- 💬 Erros traduzidos para português simples, dizendo o que fazer
- 🖱️ Atalho no menu de aplicativos e no **botão direito** do gerenciador de arquivos

## 📦 Instalação (1 minuto)

```bash
git clone https://github.com/PDariusXVII/autatiza-o-do-github-subir-projetos.git
cd subir-github-gui
./instalar.sh
```

> Não tem o `git` ainda? Baixe o ZIP do projeto, extraia, abra o terminal dentro da pasta e rode `bash instalar.sh`.

O instalador coloca o comando `subir-github-gui` no sistema e instala `python3-tk`, `git` e `gh`.

## ▶️ Como usar

1. Abra **Subir no GitHub** no menu de aplicativos (ou, dentro da pasta do projeto, digite `subir-github-gui` no terminal).
2. Confira a pasta e a lista de arquivos.
3. Preencha **nome**, **e-mail** e **repositório** (`usuario/nome-do-projeto`).
4. Clique em **Conectar e enviar tudo para o GitHub**.

👉 Passo a passo completo, com explicações para iniciantes: **[COMO-USAR.md](COMO-USAR.md)**

## 🛠️ O que acontece por trás

| Etapa | Comando equivalente |
|---|---|
| Identidade | `git config --global user.name / user.email` |
| Login GitHub | `gh auth login --web` e `gh auth setup-git` |
| Pasta | `git init`, branch `main`, `.gitignore` |
| Repositório | `gh repo create` (se não existir) + `git remote add origin` |
| Arquivos | `git add -A` |
| Commit | `git commit -m "sua mensagem"` |
| Envio | `git push -u origin main` (`--force` só se você marcar) |

## ❓ Problemas comuns

Veja a seção de dúvidas no [COMO-USAR.md](COMO-USAR.md#-algo-deu-errado).

## 🗑️ Desinstalar

```bash
./desinstalar.sh
```

Seus projetos não são tocados.

## 📄 Licença

[MIT](LICENSE) — use, modifique e compartilhe à vontade.
