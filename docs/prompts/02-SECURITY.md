# MY ANOTHER — ORDEM DOCUMENTAL DE REVISÃO FINAL R02
**Emissor:** 00 — General Direction | **Referência:** MA-FND-004-R02 | **Data:** 09/12/2026
**Destinatário:** 02 — Cryptography & Storage

Koda aprovou MA-DEC-001–023, Apache License 2.0 e a plataforma Windows proposta. Autorizou apenas a consolidação documental e preparação dos prompts. Leia o ZIP comum My-Another-MA-FND-004-R02.zip, especialmente AGENTS.md, docs/DECISIONS.md, TASKS.md, RECONCILIATION.md e os seis relatórios R01 arquivados. DECISIONS prevalece sobre pareceres antigos. Parâmetros rotulados candidatos não foram individualmente homologados. Se houver conflito, registre proposta; não mude decisão aprovada.

**Escopo:** emitir somente um novo parecer Markdown de revisão final do seu departamento. Não modificar arquivos do pacote, implementar código funcional, prototipar, alterar Cargo, instalar dependências, criar banco, executar build/testes funcionais, publicar ou iniciar MA-FND-005–010. Não afirmar resultados de testes não realizados. Dados exclusivamente fictícios.

## Responsabilidades desta revisão
- Conferir SECURITY, STORAGE_FORMAT, RECOVERY, THREAT_MODEL, CONTRACTS e projeto de GUI. Separar R de RK/subchaves; especificar cerimônia visual, reentrada, expiração, transferência de propriedade, limpeza, rewrap.
- Propor formato V1 completo (campos, encoding, limites antes de alocação, AAD, MAC, versionamento, salts/nonces/IDs/slots/revisões, compatibilidade SQLCipher e backup); proposta documental, não implementar. Não inventar primitivas.
- Fechar protocolos de criação, lease por handles, flush/publicação sem overwrite, rewrap de header, snapshot consistente, verificação, restauro em novo destino com identidade e credenciais históricas, crash checkpoints e reconciliação. Sem swap de banco/gerações/rotação RK/clone/WAL inicial.
- Detalhar perfis selecionáveis, limites e mitigação KDF, validação de senha histórica, backup e retenção personalizáveis, catch-up, destino, logs e verificação; não alegar benchmark ou teste criptográfico.
- Produzir matriz de falha por fase (antes/depois commit, disco cheio, mídia removida, OS lock/suspend, header inválido, versão superior, revogação, preservação do original/storage), estado final e recuperação.
- Responder INT-01–16 e IR complementares SECURITY R01, com gates de Windows, dependências nativas, licença/codec release, tipos secretos e API para 01/03.

## Entregável
Entregar um único arquivo **MA-FND-004-SECURITY-REVIEW-R02.md**. Estrutura:
1. Identificação, baseline e documentos lidos (versões/hash quando disponível).
2. Matriz das 23 decisões (aplicável / compatível / conflito / não aplicável justificado), com referências ao arquivo/seção R02.
3. Respostas às divergências atribuídas e aos contratos de outros departamentos.
4. Especificação semântica revisada; parâmetros candidatos, alternativas, motivos e riscos explícitos; nenhum código funcional.
5. Lista de bloqueadores documentais vs. provas futuras, responsável, evidência exigida, gravidade e critério de fechamento.
6. Plano de validação futuro, sem alegar execução.
7. Parecer: favorável, favorável com ressalvas ou desfavorável à homologação **documental**; handoff para 00 e perguntas que exigem decisão de Koda.

Não aprovar sua própria etapa nem iniciar outra. Retorne o parecer a Koda para encaminhamento à Direção Geral.
