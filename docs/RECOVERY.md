# Backup, restauração e recuperação de acesso
Decisões 005, 013, 017, 018. Backup consistente, cifrado e autenticado, formato independente, histórico com estado de verificação honesto. Não copiar banco ativo sem protocolo validado. Somente backup plenamente verificado pode acionar expurgo; distinguir estrutura/manifesto de verificação autenticada completa com credencial. 
## Política
Frequência e retenção personalizáveis por cofre; valores abaixo candidatos, não aprovados individualmente:
- frequência 6/12/24/48/168h, padrão 24h; elegibilidade apenas cofre desbloqueado/app ativo, sem desbloqueio em background. Catch-up único quando elegível; referência ao último automático verificado, manual não reinicia relógio (candidato).
- diários 1–30 (padrão 7), semanais 0–12 (4), mensais 0–12 (3); união de buckets UTC. Proteger último verificado, manuais e pré-migração conforme política; não expurgar desconhecido/não autenticado; expiração manual explícita, sem remover última cópia íntegra. 
- destino personalizável protegido, testar mídia e comportamento de flush/desconexão; alertar mesmo disco não protege contra perda física. Falhas de espaço/destino bloqueiam expurgo e mantêm pendência no histórico protegido.
## Restore
Apenas novo destino exclusivo. Validar backup com credenciais históricas; manter VaultId, KeyGenerationId, RK, estado e envelopes históricos; mesma linhagem, não clone independente. Original e backup intactos. Não gerar raiz/credenciais novas obrigatoriamente nem substituir cofre ativo. Staging cifrado, verificação pré/pós-publicação e Locked. Informar que versão antiga da senha/R pode ser necessária. Impedir uso concorrente da mesma linhagem conhecida; não prometer reconhecer cópias em todos os dispositivos. Rewrap posterior separado conforme MA-DEC-018.
## Recuperar acesso
Não é restauração de conteúdo: R válida permite reproteger envelope P no cofre existente. Regenerar R é cerimônia separada, mudança de credenciais não altera backups históricos. Sem P/R válidas e sem cópia acessível, recuperação pode ser impossível. Não há recuperação pelo desenvolvedor.
## Gate
02 deve definir formato autenticado V1, algoritmo de snapshot e verificação, limites, retenção, falhas e recuperação controlada; 01 define contratos, 03 diferencia backup/restore/recovery na linguagem da interface.
