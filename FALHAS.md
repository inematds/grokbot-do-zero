# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-07 | Vídeo aula 1 parou depois de enviar o avatar (02:16): o rodar.sh morreu com a sessão (causa provável, não verificada) e ninguém baixava o id | rodar.sh sempre em `systemd-run --user` + bilhete no vigia continua; relançado retoma pelo id do manifest | infra |
| 2026-12-07 | traduzir.py traduziu ids do mapa, peças e setas do fluxo (pecas/acende/ligar/de/para/id) e o EN/ES quebrou | restaura-ids.py copia esses campos do PT depois da tradução | infra |
