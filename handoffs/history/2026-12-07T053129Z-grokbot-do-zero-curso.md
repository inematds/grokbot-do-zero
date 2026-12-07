# Handoff — curso grokbot-do-zero (07–08/12/2026)

## Objetivo
Pedido do Nei: "quero um curso completo com todos os capítulos em outro projeto ... e depois um vídeo de cada capítulo", "publica no inema.agentes e no portal", "quiero v73", "pode fazer completo".

## Feito (verificado)
- Curso v7.3, 11 aulas, PT/EN/ES: https://inematds.github.io/grokbot-do-zero/ (200 em PT/EN/ES). Repo inematds/grokbot-do-zero (main, autor inematds).
- Fonte das aulas: longrun/2026-12-07-curso-v73/marcadores/*.json (com @@arquivo@@). Fluxo: cp → conteudo/pt/aulas → resolver-kit.py → gerar.py → validar.py; EN/ES: traduzir.py . en es → restaura-ids.py . en es → gerar.py --lang.
- Revisora leiga (persona Sônia, mesma lista): 6 → 6,5 → 7 → APROVADO 8. Todas registradas no revisor-nota.py.
- Originalidade (claude -p sonnet, autoral-prompt.txt): 4 rodadas, textos reescritos; resta só método (pedido em 4 partes, 3 regras, pasta cérebro em 4 partes, ordem dos capítulos) — decisão do Nei pendente.
- Kit inematds/grokbot-do-zero-kit: main atualizada. Tags aula1–11 refeitas SÓ NO LOCAL (worktree scratchpad/kitwt, branch por-aula6). Force-push negado pela permissão; Nei disse "sim troca" → pedi para ele rodar `! cd ~/projetos/grokbot-do-zero-kit && git push -f origin --tags`.
- Portal: id 394, portal 0f340ab, inemabuscas 8c26926, inemapro ccbc62b; EN/ES em translated-courses; backlink no rodapé.
- Telegram INEMA.AGENTES: https://t.me/c/2433384436/7653 (MENU 7667, VIP 306 35466).
- Fix na skill v73: traduzir.py pula pecas/acende/ligar/de/para (FALHAS.md do curso).

## Em andamento
- Vídeo aula 1: longrun/.../videos/rodar.sh grokbot-do-zero-aula01 (pasta ~/projetos/explicavideos/textos/grokbot-do-zero-aula01; RESULTADO no fim). Pedidos das 11 em videos/pedidos.json.

## Próximo
1. Conferir tags no GitHub depois do push do Nei.
2. Conferir vídeo aula 1 (assistir quadros, link no lives3); se ok, rodar aulas 2–11 (vigia continua para espera longa).
3. Pôr os vídeos no curso (curso.json videos + seção vídeo por aula), regenerar PT/EN/ES, push.


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: d88152a35f8055969f3da4e6f1984a1ee2e06ab4 · branch: main
- arquivos sujos fora de handoffs/: 0
<!-- handoff-estado:fim -->
