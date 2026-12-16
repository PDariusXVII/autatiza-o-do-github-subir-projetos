<div align="center">

# 🚀 Subir no GitHub

**Envie qualquer pasta para o GitHub com alguns cliques — sem decorar comando nenhum.**

![Linux](https://img.shields.io/badge/Linux-Ubuntu%20%7C%20Debian%20%7C%20Mint-orange?logo=linux&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

<img src="https://github.com/PDariusXVII/autatiza-o-do-github-subir-projetos/blob/main/tela-principal.png?raw=true" alt="Tela principal do Subir no GitHub" width="640">

</div>

## 📑 Índice

1. [O que é?](#o-que-é)
2. [✨ Recursos](#-recursos)
3. [🧠 Antes de tudo: o que é o GitHub?](#-antes-de-tudo-o-que-é-o-github)
4. [👤 Etapa 1: Criar sua conta no GitHub](#-etapa-1-criar-sua-conta-no-github)
5. [📦 Etapa 2: Instalar o programa](#-etapa-2-instalar-o-programa)
6. [▶️ Etapa 3: Abrir o programa](#-etapa-3-abrir-o-programa)
7. [📁 Etapa 4: Escolher a pasta do projeto](#-etapa-4-escolher-a-pasta-do-projeto)
8. [📝 Etapa 5: Preencher seus dados](#-etapa-5-preencher-seus-dados)
9. [🚀 Etapa 6: Enviar tudo para o GitHub](#-etapa-6-enviar-tudo-para-o-github)
10. [✅ Etapa 7: Pronto! E atualizações futuras](#-etapa-7-pronto-e-atualizações-futuras)
11. [🛠️ O que acontece por trás](#-o-que-acontece-por-trás)
12. [🆘 Algo deu errado?](#-algo-deu-errado)
13. [🔒 Segurança](#-segurança)
14. [🧾 Resumo rápido](#-resumo-rápido)
15. [🗑️ Desinstalar](#-desinstalar)
16. [📄 Licença](#-licença)

---

## O que é?

O **Subir no GitHub** é um programa com **janela gráfica** que faz todo o caminho até o GitHub por você:
configura o Git, faz o login na sua conta, cria o repositório, junta os arquivos, registra as alterações (commit)
e envia tudo (push) — **um clique só**.

Ele foi pensado para **quem nunca usou Git e tem medo do terminal**: você só precisa escolher a pasta,
preencher 3 campos e clicar em um botão. Na primeira vez leva cerca de **10 minutos**; nas próximas, menos de 1.

---

## ✨ Recursos

- 🎨 Interface escura, colorida e fácil de entender
- 📁 Escolha da pasta por janela (ou abre direto na pasta do terminal)
- 📋 Lista de todos os arquivos que serão enviados, com tipo, tamanho e cores
- 🔴 Aviso de arquivos acima de **100 MB** (limite do GitHub) antes de enviar
- 🔐 Login no GitHub pelo navegador, com o código de autorização em destaque e botão **Copiar**
- 🆕 Cria o repositório automaticamente (público ou privado) se ele ainda não existir
- 🧹 Cria um `.gitignore` para não enviar `node_modules`, `venv`, `__pycache__` etc.
- 🧭 Etapas coloridas + barra de progresso + log em tempo real
- 💬 Erros traduzidos para português simples, dizendo exatamente o que fazer
- 🖱️ Atalho no menu de aplicativos e no **botão direito** do gerenciador de arquivos

---

## 🧠 Antes de tudo: o que é o GitHub?

O **GitHub** é um site onde você guarda seus projetos (códigos, sites, documentos) na internet.
É como um "Google Drive para programadores": ele guarda **todas as versões** do seu trabalho,
serve de backup e permite compartilhar com outras pessoas.

Alguns nomes que vão aparecer neste guia:

| Palavra | O que significa, sem complicação |
|---|---|
| **Repositório** | A "pasta do seu projeto" dentro do GitHub |
| **Commit** | Uma "foto" do projeto naquele momento, com um recado dizendo o que mudou |
| **Push / Enviar** | Mandar suas fotos (commits) do computador para o GitHub |
| **Login** | Entrar na sua conta do GitHub |

O programa faz tudo isso por você. Você só precisa preencher 3 campos e clicar em um botão.

---

## 👤 Etapa 1: Criar sua conta no GitHub

*Só na primeira vez. Já tem conta? Pule para a [Etapa 2](#-etapa-2-instalar-o-programa).*

1. Abra **https://github.com** no navegador.
2. Clique em **Sign up** (Cadastrar-se).
3. Informe e-mail, senha e um **nome de usuário** (ex.: `joaosilva`).
   - ⚠️ Anote esse nome de usuário: ele vira o início de todos os seus links (`github.com/joaosilva/...`).
4. Confirme o e-mail que o GitHub enviar para você.

---

## 📦 Etapa 2: Instalar o programa

*O instalador coloca o comando `subir-github-gui` no sistema e instala, se faltar, o `python3-tk`, o `git` e o `gh`.*
*Só precisa ser feito uma vez.*

### Opção A — Baixando o ZIP (mais fácil)

1. Baixe o projeto em formato **ZIP** e **extraia** (botão direito → *Extrair aqui*).
2. Abra a pasta extraída.
3. Clique com o botão direito em um espaço vazio e escolha **Abrir no Terminal**.
4. Digite o comando abaixo e aperte **Enter**:

```bash
bash instalar.sh
```

5. O terminal vai pedir a **senha do seu computador**. Digite (as letras não aparecem na tela, é normal) e aperte Enter.
6. Aguarde aparecer **"Tudo pronto!"** em verde.

### Opção B — Pelo terminal (com `git` já instalado)

```bash
git clone https://github.com/PDariusXVII/autatiza-o-do-github-subir-projetos.git
cd autatiza-o-do-github-subir-projetos
./instalar.sh
```

> 💡 Não tem o `git` ainda? Use a **Opção A** (ZIP).

> 💡 Apareceu `Permissão negada` ao rodar `./instalar.sh`? Digite `bash instalar.sh` no lugar — funciona do mesmo jeito.

---

## ▶️ Etapa 3: Abrir o programa

Escolha **um** dos jeitos:

- **Pelo menu de aplicativos:** procure por **Subir no GitHub**.
- **Pelo botão direito:** no gerenciador de arquivos, clique com o botão direito na pasta do seu projeto →
  **Scripts** → **Enviar para o GitHub**.
- **Pelo terminal: dentro do projeto, digite subir-github-gui e aperte Enter. Lá, ele mostrará todos os arquivos que estão no projeto e que serão enviados para o GitHub.

A janela colorida vai abrir. 🎉

---

## 📁 Etapa 4: Escolher a pasta do projeto

No quadro azul **"1 · PASTA DO PROJETO"** aparece a pasta que será enviada.

- Está errada? Clique em **Escolher outra pasta…** e selecione a pasta certa.
- ⚠️ **Nunca** escolha a sua pasta pessoal inteira (`/home/seunome`). O programa bloqueia isso para proteger você
  (um dia você mandaria senhas, fotos e documentos sem querer).

No quadro verde **"3 · ARQUIVOS QUE SERÃO ENVIADOS"** aparece a lista de tudo que vai subir.
Confira se não tem nada que você **não** quer publicar (senhas, documentos pessoais, etc.).

> 🔴 Se algum arquivo aparecer em **vermelho**, ele tem mais de 100 MB e o GitHub **não aceita**.
> Tire-o da pasta e clique em **Atualizar lista**.

---

## 📝 Etapa 5: Preencher seus dados

No quadro roxo **"2 · SEUS DADOS E O REPOSITÓRIO"**:

| Campo | O que colocar | Exemplo |
|---|---|---|
| **Seu nome** | Seu nome (aparece nos seus envios) | `João Silva` |
| **Seu e-mail** | O **mesmo e-mail** da sua conta GitHub | `joao@email.com` |
| **Repositório** | `seu-usuario/nome-do-projeto` | `joaosilva/meu-site` |
| **Mensagem** | Uma frase curta dizendo o que você está enviando | `Primeira versão do site` |

**Dicas para o campo Repositório:**

- O nome do projeto **não pode ter espaços**. Use hífen: `meu-site`, não `meu site`.
- Pode colar o **link completo** do GitHub; o programa ajusta sozinho.
- Se o repositório ainda **não existe**, não se preocupe: deixe marcada a opção
  **"Criar o repositório automaticamente"** e ele será criado para você.

**As quatro opções:**

| Opção | Quando usar |
|---|---|
| ☑️ Criar o repositório automaticamente | Deixe marcada se é um projeto novo |
| ☑️ Repositório privado | Marcada = só você vê. Desmarque para deixar **público** (todos veem) |
| ☑️ Ignorar pastas pesadas (.gitignore) | Deixe marcada; evita subir lixo como `node_modules` |
| ⬜ Forçar envio | **Deixe desmarcada.** Só use se o programa pedir (veja [Algo deu errado?](#-algo-deu-errado)) |

---

## 🚀 Etapa 6: Enviar tudo para o GitHub

Clique em **Conectar e enviar tudo para o GitHub**.

Embaixo, as etapas vão acendendo uma por uma:

`Identidade → Login GitHub → Pasta → Repositório → Arquivos → Commit → Envio`

- 🟨 **Amarelo** = fazendo agora
- 🟩 **Verde** = concluído
- 🟥 **Vermelho** = deu problema (leia a mensagem vermelha no quadro de baixo)

### 🔐 Na primeira vez: o login

Se você ainda não entrou na sua conta pelo programa, acontece isto:

1. O **navegador abre** sozinho numa página do GitHub.
2. Aparece uma **faixa amarela** na janela do programa com um **código** (algo como `ABCD-1234`).
3. Clique em **Copiar**, cole o código na página do GitHub e clique em **Continue**.
4. Clique em **Authorize** para permitir.
5. Volte para a janela do programa: ele continua sozinho.

Nas próximas vezes não precisa repetir: o login fica salvo.

---

## ✅ Etapa 7: Pronto! E atualizações futuras

Quando todas as etapas ficarem **verdes**, aparece a mensagem **"Projeto enviado com sucesso"**
e a pergunta **"Abrir no navegador agora?"**. Clique em **Sim** para ver seu projeto no GitHub.

O endereço será sempre:

```
https://github.com/seu-usuario/nome-do-projeto
```

### 🔄 Quando você mudar algo no projeto

Basta abrir o programa de novo na mesma pasta, escrever uma **mensagem nova**
(ex.: `Corrigi o menu`) e clicar no botão roxo. Só o que mudou será atualizado — não precisa repetir o login.

---

## 🛠️ O que acontece por trás

Para quem quiser saber o que o programa executa (tudo são comandos comuns do Git e do `gh`):

| Etapa | Comando equivalente |
|---|---|
| Identidade | `git config --global user.name / user.email` |
| Login GitHub | `gh auth login --web` e `gh auth setup-git` |
| Pasta | `git init`, branch `main`, `.gitignore` |
| Repositório | `gh repo create` (se não existir) + `git remote add origin` |
| Arquivos | `git add -A` |
| Commit | `git commit -m "sua mensagem"` |
| Envio | `git push -u origin main` (`--force` só se você marcar) |

---

## 🆘 Algo deu errado?

O programa escreve em **vermelho** o motivo e o que fazer. Os casos mais comuns:

### "O GitHub já tem arquivos diferentes dos seus"
O repositório já existe e tem conteúdo diferente do que está na sua pasta.
- Se você **quer substituir** o que está no GitHub pelo que está na pasta: marque **Forçar envio** e tente de novo.
- Se **não** quer perder o que está lá: **não force**. Use outro nome de repositório.

### "Repositório não encontrado"
- Confira se escreveu `usuario/projeto` certinho (sem espaço, sem erro de digitação).
- Marque **Criar o repositório automaticamente**.

### "Problema de login ou permissão"
- No navegador, confirme que está logado na conta **dona** do repositório.
- Tente de novo: o programa abrirá o login outra vez se precisar.

### "Já existe um repositório com esse nome na sua conta"
Escolha outro nome de projeto.

### "Existe um arquivo maior que 100 MB"
Tire o arquivo grande da pasta (ele aparece em vermelho na lista) e tente de novo.

### "O programa 'git' / 'gh' não está instalado"
Rode o instalador de novo (`bash instalar.sh`) ou instale manualmente:

```bash
sudo apt install -y git gh
```

### "Sem conexão com a internet"
Verifique o Wi-Fi/cabo e tente novamente.

### A janela diz "Pasta inválida"
Você selecionou a pasta pessoal. Clique em **Escolher outra pasta…** e selecione a pasta do projeto.

### O comando `subir-github-gui` não é encontrado
Rode `bash instalar.sh` de novo. Se ainda assim falhar, feche e abra o terminal.

---

## 🔒 Segurança — leia com atenção

- **Nunca envie senhas, chaves ou arquivos `.env`** para um repositório **público**. Qualquer pessoa pode ver.
- Em dúvida, deixe **"Repositório privado"** marcado.
- O programa **não guarda** sua senha do GitHub: o login é feito pelo site oficial, pelo navegador.
- O **Forçar envio** apaga o que está no GitHub e coloca o conteúdo da sua pasta no lugar. Use só se tiver certeza.

---

## 🧾 Resumo rápido

1. Criar conta em [github.com](https://github.com) *(só na primeira vez)*
2. `bash instalar.sh` *(só na primeira vez)*
3. Abrir **Subir no GitHub**
4. Conferir a pasta → preencher nome, e-mail, `usuario/projeto` e mensagem
5. Clicar no botão roxo → autorizar no navegador *(só na primeira vez)*
6. Esperar tudo ficar verde ✅

Pronto: seu projeto está no GitHub. 🚀

---

## 🗑️ Desinstalar

```bash
./desinstalar.sh
```

Remove o comando `subir-github-gui` e o atalho do menu de aplicativos. **Seus projetos não são tocados.**

---

## 📄 Licença

[MIT](LICENSE) — use, modifique e compartilhe à vontade.
