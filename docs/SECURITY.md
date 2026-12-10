# Segurança — política e candidatos de validação
Decisões 003–005, 010–011, 014–018, 020–022.
## Chaves e credenciais
P = senha por cofre; R = credencial recuperável aleatória individual (candidato 32 bytes/Base32); RK = raiz aleatória do cofre (candidato 32 bytes) nunca exibida. Subchaves independentes derivadas com separação de domínio; não confundir R/RK/K-db/KEKs/K-header. Dois envelopes independentes permitem desbloquear RK mediante P ou R; R não guardada em claro. Autenticar cabeçalho e identidade antes de usar conteúdo. Nenhuma credencial universal.
R visual única sob cerimônia autorizada, confirmação ativa de guarda por reentrada, não copiar automaticamente, não persistir em claro, nenhum log/Debug/cópia desnecessária; colagem voluntária de entrada a revisar. Eliminar buffers quando possível e reconhecer limites de memória/OS/fotografia. Abandonar cerimônia antes de publicação não cria cofre ativo.
## Perfis escolhidos pelo usuário (parâmetros candidatos)
| Perfil | Memória Argon2id | Iterações | Paralelismo candidato |
|---|---:|---:|---:|
| Padrão | 64 MiB | 3 | 4 |
| Avançado | 128 MiB | 4 | 4 |
| Máximo | 256 MiB | 6 | 4 |
Limites candidatos 64–256 MiB, t3–10, p1–4, salt 16 bytes; validar antes de alocar. Não reduzir automaticamente perfil por benchmark; recomendar opções após medir hardware, permitir mudança expressa por rewrap. Senha candidata 12 escalares Unicode mínimo, 1024 bytes UTF-8 máximo, sem normalização, truncamento ou regra de composição; confirmação e espaços permitidos. Atraso candidato depois de 3 erros: 1s, exponencial até 30s; não limita ataque offline.
Suite proposta: Argon2id, XChaCha20-Poly1305 para envelopes, HKDF-SHA256 para subchaves, HMAC-SHA256 para cabeçalho, SQLCipher com chave derivada independente, RNG do SO, zeroize e tipos secretos. Validar byte format, AAD, versões, integridade, CSPRNG, ciclo de chaves, side channels e compatibilidade; sem criptografia própria, sem fallback em claro.
## Bloqueio adaptável
Candidatos 1/3/5/10/15/30 min; padrão 5, sem desativação. Ctrl+L/manual, troca de cofre, bloqueio da sessão Windows, suspensão, troca usuário e saída obrigatórios; minimizar opcional. Atividade humana medida por relógio monotônico, eventos de background não renovam tempo. Ocultar UI imediatamente; invalidar epoch e acesso; worker drena/fecha, confirma descarte, sem desbloqueio automático.
## Reproteção
Troca de senha reautentica; recuperação de acesso mediante R + nova senha; regeneração R confirma guarda antes de invalidar o envelope anterior. Commit altera apenas header autenticado, não troca RK/banco. Invalidar sessão e voltar Locked; orientar backup novo verificado após unlock. Cópias antigas podem continuar acessíveis com credenciais históricas; rewrap não revoga backups nem corrige comprometimento de RK. Rotação integral fora da Foundation.
