# Grok Bot do zero

**Você para de fazer o trabalho repetido: seus bots preparam tudo e só agem com o seu sim.**

Curso grátis em 11 aulas, no formato INEMA Learning v7.3. Você monta, peça por peça, uma equipe de bots no Grok Bot: o bot principal com o manual do seu negócio e as suas regras, apps conectados sem entregar senha, rotinas que chegam sozinhas, skills, especialistas, um grupo de bots, a pasta cérebro e a revisão do mês.

- Curso: https://inematds.github.io/grokbot-do-zero/ (também em [inglês](https://inematds.github.io/grokbot-do-zero/en/) e [espanhol](https://inematds.github.io/grokbot-do-zero/es/))
- Kit (os textos para colar no bot, uma tag por aula): https://github.com/inematds/grokbot-do-zero-kit
- Kit irmão, para quem usa mais de um agente: [Cérebro com portaria](https://inematds.github.io/cerebro-com-portaria/guia/)

Curso independente: não é oficial do Grok Bot nem da xAI. Números e telas conferidos em dezembro de 2026; o app muda, confira na documentação oficial.

## As aulas

| # | Aula | Peças do mapa |
|---|---|---|
| 1 | Grok Bot: o que é e quando vale a pena | todas |
| 2 | Instalar e fazer o primeiro pedido | você, principal |
| 3 | O manual do negócio e as regras do jogo | memória, regras, cartão |
| 4 | Conectar apps sem entregar senha | apps, computador, regras |
| 5 | Rotinas: o trabalho chega sozinho | rotinas, principal, cartão |
| 6 | Skills: do seu jeito, igual toda vez | rotinas, principal |
| 7 | O bot nas suas reuniões | principal, apps, rotinas, cartão |
| 8 | A sua equipe de especialistas | especialistas, principal, memória |
| 9 | Bots em grupo e a pasta cérebro | especialistas, cérebro, regras |
| 10 | O computador do bot e o celular | computador, você |
| 11 | Modelos, gasto e a revisão do mês | apps, regras, rotinas, computador, especialistas |

## O processo, do início ao fim

🧠 sessão com o Nei · ⚙️ script · 🤖 `claude -p` / Codex

1. 🧠 Fatos do produto numa ficha (`longrun/…/fatos.md`, fora do repo), escritos a partir de material de estudo, com texto e exemplos próprios.
2. 🧠 Kit: `~/projetos/grokbot-do-zero-kit`, um commit e uma tag por aula (`git tag aulaN`), `git push --tags`.
3. 🧠 Aulas em JSON com marcadores `@@arquivo:aulaN:<arquivo>@@` guardadas em `longrun/…/marcadores/`; copiar para `conteudo/pt/aulas/` e rodar `python3 resolver-kit.py .` (troca os marcadores pelo arquivo do kit) e `python3 resolver-kit.py . --conferir`.
4. 🤖 Imagens: `longrun/…/imagens.sh` (Codex image_gen pela assinatura) → `assets/img/capa.jpg` e `assets/img/hero/*.jpg`.
5. ⚙️ Portão: `python3 gerar.py && python3 validar.py --links` e `node ~/.claude/skills/formato-curso-v73/scripts/conferir-tela.cjs .`; cada conferidor com `python3 conferir.py <aula> --exemplo` (passa) e `--errado` (falha).
6. 🤖 Revisor independente (persona leiga), nota em `~/projetos/wifi/scripts/revisor-nota.py`.
7. 🤖 Tradução: `python3 ~/.claude/skills/formato-curso-v73/scripts/traduzir.py . en es` (tradutor central `inema-traduz`, cache em `i18n/`), depois `gerar.py --lang en|es` e `validar.py --lang en|es`.
8. 🧠 Publicar: commit + push na `main` (GitHub Pages da raiz). Portal (skill `atualiza-portal`) e tópico no INEMA.AGENTES (skill `postar-telegram`).
9. 🤖 Um explicavideo 16:9 por aula (fases do explicavideos pela sessão: ficha → avatar no estúdio HeyGen → visual → entrega no lives3) e o vídeo entra na aula.

Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club/).

## Mais no INEMA.CLUB

- [Ficha deste curso](https://www.inema.club/cursos/394-grok-bot-do-zero-seus-bots-preparam-o-trabalho-repetido-e-so-agem-com-o-seu-sim-11-aulas/)
- [Guia: como aprender inteligência artificial](https://www.inema.club/aprender-inteligencia-artificial/)
- [Todos os cursos](https://www.inema.club/cursos/)
