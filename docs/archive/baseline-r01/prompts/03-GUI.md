# MA-FND-003 — 03 — GUI & User Experience

## Ordem de serviço — 09/12/2026
Emissor: 00 — General Direction; autorização expressa de Koda. Versão atual V0.0.1; alvo V0.1.0 Foundation. Execute exclusivamente a especificação desta tarefa. Esta ordem substitui a espera por autorização do prompt inicial e a situação anterior em TASKS.md. Não autoriza implementação funcional, instalação de dependências, alteração de manifests, publicação ou execução de outras tarefas.

Leia README.md, AGENTS.md e todos os documentos relevantes em docs/. Preserve MA-DEC-001 a 009: cofres e workspaces; Windows exclusivo; senha por cofre; banco criptografado por cofre; recuperação completa; Open Source (licença específica pendente); Adaptive; Foundation; monólito modular Cargo Workspace. Offline, sem servidor, telemetria ou plugins externos. Notas, agenda e finanças funcionais estão fora do escopo. Não use dados ou credenciais reais. Não trate candidatos tecnológicos ou parâmetros propostos como aprovados.

Trabalho paralelo: não presuma acesso aos outros chats. Registre perguntas e propostas de contrato para a Direção encaminhar. Não altere contratos compartilhados unilateralmente. Use somente documentação de proposta; exemplos em pseudocódigo são permitidos, não código funcional. Se consultar fontes técnicas, registre URLs, versões e data; diferencie evidência documental de testes futuros. Não declare testes executados sem evidência.

Responsável por crates/gui/ e assets/. Não acessar SQL ou chaves de dados diretamente, nem implementar regras de segurança.

## Especificar
1. Fluxos e wireframes: primeira abertura, lista/criação/importação de cofres, desbloqueio, bloqueio, troca/fechamento, espaços de trabalho, configurações, backup, restauração e recuperação de acesso. Não criar módulos funcionais de produtividade.
2. Estados de tela alinhados aos contratos propostos: carregamento, vazio, ocupado, erro, cancelamento, confirmação destrutiva, falha de bloqueio e recuperação. Não exibir dados sensíveis após bloqueio; minimizar vida útil de senha na interface e definir limites de clipboard.
3. Design system Adaptive: tokens semânticos, temas claro/escuro, acompanhar Windows, cor de destaque com contraste adequado, tipografia, espaçamento, componentes, teclado, foco, acessibilidade e DPI/redimensionamento. Midnight e pt-BR são propostas, não decisões finais.
4. Avaliar Iced e integração Windows, arquitetura de mensagens/estados, tarefas assíncronas sem travar a interface, cancelamento e descarte de respostas obsoletas. Propor contratos de UI para 01/02; não fixar assinaturas unilateralmente.
5. Propor textos de erro seguros, orientações para guardar chave separadamente e confirmação de backup/restauração; nunca prometer recuperação sem credenciais válidas. Revisar licenças de fontes/ícones.
6. Matriz de testes futuros: navegação por teclado, contraste, DPI, tema, operações demoradas, falhas, bloqueio e ausência de dados sensíveis na tela/logs.

Arquivo: MA-FND-003-R01-GUI.md. Handoff: fluxos, estados e perguntas para 01/02.

## Entrega obrigatória
Entregue um arquivo Markdown autocontido com ID/revisão R01, resumo, escopo, premissas, alternativas e recomendação fundamentada, decisões pendentes numeradas, contratos propostos (sem homologação), riscos e mitigação, dependências entre departamentos, matriz de testes futuros com critérios objetivos, referências e limitações. Indique arquivos que deverão ser atualizados após aprovação. Inclua um handoff resumido para 00 com perguntas que exigem decisão e estado “especificação entregue — aguardando revisão”. Não avance para implementação nem declare homologação. Se faltar informação, explicite a premissa ou bloqueio; não invente resultados.
