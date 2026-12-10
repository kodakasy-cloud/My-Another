# MY ANOTHER — ORDEM DOCUMENTAL DE REVISÃO FINAL R02
**Emissor:** 00 — General Direction | **Referência:** MA-FND-004-R02 | **Data:** 09/12/2026
**Destinatário:** 03 — GUI & User Experience

Koda aprovou MA-DEC-001–023, Apache License 2.0 e a plataforma Windows proposta. Autorizou apenas a consolidação documental e preparação dos prompts. Leia o ZIP comum My-Another-MA-FND-004-R02.zip, especialmente AGENTS.md, docs/DECISIONS.md, TASKS.md, RECONCILIATION.md e os seis relatórios R01 arquivados. DECISIONS prevalece sobre pareceres antigos. Parâmetros rotulados candidatos não foram individualmente homologados. Se houver conflito, registre proposta; não mude decisão aprovada.

**Escopo:** emitir somente um novo parecer Markdown de revisão final do seu departamento. Não modificar arquivos do pacote, implementar código funcional, prototipar, alterar Cargo, instalar dependências, criar banco, executar build/testes funcionais, publicar ou iniciar MA-FND-005–010. Não afirmar resultados de testes não realizados. Dados exclusivamente fictícios.

## Responsabilidades desta revisão
- Revisar DESIGN_SYSTEM, PRODUCT, CONTRACTS, SECURITY, RECOVERY e fluxos R01. Entregar wireframes textuais de baixa fidelidade (sem código/protótipo funcional), telas, transições, microcopy e estados.
- Adequar biblioteca opt-in, alias neutro, seletores separados; criação em duas fases, exibição controlada/reentrada de R e confirmação de guarda antes do commit, Locked após sucesso, cancelar por fase e lidar com resultado incerto.
- Separar bloqueio visual imediato de conclusão real; invalidar respostas de epoch anterior, não representar cancelamento como rollback; Iced Clone/Debug/IME/UIA/clipboard e caminho secreto são gates conjuntos; não prometer acesso a chaves internas.
- Especificar UI de perfis escolhidos explicitamente, bloqueio adaptável e configurações backup/retensão/destino; aliases e privacidade; workspace modular sem funções produtivas.
- Restore em novo destino, credencial histórica, mesma linhagem, sem nova raiz obrigatória; diferenciar recuperar acesso, restaurar e regenerar R; alertar sobre backups históricos e recomendar backup após novo unlock.
- Tokens Adaptive, tema Windows/claro/escuro/destaque, estado acessível, contraste, teclado, foco, Narrator/UIA/DPI, redimensionamento, latência; verificar a viabilidade como proposta, sem afirmar testes. Responder REV-GUI-01–22 e explicitar dependências de 01/02.

## Entregável
Entregar um único arquivo **MA-FND-004-GUI-REVIEW-R02.md**. Estrutura:
1. Identificação, baseline e documentos lidos (versões/hash quando disponível).
2. Matriz das 23 decisões (aplicável / compatível / conflito / não aplicável justificado), com referências ao arquivo/seção R02.
3. Respostas às divergências atribuídas e aos contratos de outros departamentos.
4. Especificação semântica revisada; parâmetros candidatos, alternativas, motivos e riscos explícitos; nenhum código funcional.
5. Lista de bloqueadores documentais vs. provas futuras, responsável, evidência exigida, gravidade e critério de fechamento.
6. Plano de validação futuro, sem alegar execução.
7. Parecer: favorável, favorável com ressalvas ou desfavorável à homologação **documental**; handoff para 00 e perguntas que exigem decisão de Koda.

Não aprovar sua própria etapa nem iniciar outra. Retorne o parecer a Koda para encaminhamento à Direção Geral.
