# My Another — Registro oficial de decisões
**MA-FND-004-R02 | 09/12/2026 | Autoridade: Koda | 00 — General Direction**

23/23 decisões de direção aprovadas. Este registro prevalece sobre os pareceres R01, que são fontes históricas, não contratos homologados. A aprovação de políticas não fixa parâmetros técnicos candidatos nem autoriza implementação funcional. A licença e a plataforma propostas foram aprovadas separadamente. Os detalhes abaixo são desdobramentos operacionais para revisão documental, não aprovações adicionais de Koda.

| ID | Modelo aprovado | Norma de produto |
|---|---|---|
| MA-DEC-001 | C — Cofres e espaços de trabalho | Cofre é a fronteira criptográfica; workspaces organizam seu interior. |
| MA-DEC-002 | A — Windows exclusivo | Primeira homologação Windows 11 x64 MSVC; sem compromisso inicial com Windows 10, x86, ARM64 ou outros sistemas. |
| MA-DEC-003 | A — Senha individual por cofre | Sem senha mestre global; cada cofre com credencial independente. |
| MA-DEC-004 | B — Banco de dados criptografado | Banco separado por cofre, não arquivos de registros em claro. |
| MA-DEC-005 | C — Sistema completo de recuperação | Backup manual/automático, histórico, verificação, restauração e recuperação de acesso offline. |
| MA-DEC-006 | A — Open Source | Apache License 2.0 aprovada; licença não equivale a publicação autorizada. |
| MA-DEC-007 | D — Adaptive | Claro, escuro, automático conforme Windows e destaque personalizável. |
| MA-DEC-008 | A — Foundation | V0.1.0 constrói a base; notas, agenda, finanças e dashboard produtivo ficam fora. |
| MA-DEC-009 | B — Monólito modular com Cargo Workspace | Um executável, crates com fronteiras explícitas. |
| MA-DEC-010 | A — Chave de recuperação visual controlada | R exibível apenas em cerimônia controlada; nunca expor RK e subchaves. |
| MA-DEC-011 | B — Criação transacional em duas fases | Preparar cofre cifrado; confirmar guarda de R antes de publicar. |
| MA-DEC-012 | B — Diretório estruturado | Unidade de cofre é diretório com cabeçalho e banco, backup é artefato distinto. |
| MA-DEC-013 | B — Restauração em novo destino | Preservar original, backup, identidade/linhagem e credenciais históricas; sem sobrescrita. |
| MA-DEC-014 | B — Coordenador e worker dedicado | Controle e revogação independentes de I/O; worker serializa operações sensíveis. |
| MA-DEC-015 | C — Bloqueio adaptável | Tempo configurável com gatilhos obrigatórios de segurança; sem desbloqueio automático. |
| MA-DEC-016 | C — Perfis selecionáveis pelo usuário | Perfis de segurança identificáveis e escolhidos explicitamente; sem ajuste silencioso. |
| MA-DEC-017 | C — Sistema de backup personalizável | Frequência, retenção e destino configuráveis mantendo verificação e proteção de cópias. |
| MA-DEC-018 | A — Reproteção das credenciais | Alterar envelopes de senha/R, manter raiz e banco; rotação integral adiada. |
| MA-DEC-019 | B — Workspaces modulares | Organização por espaços com módulos extensíveis; sem funcionalidade produtiva nesta fase. |
| MA-DEC-020 | C — Privacidade personalizável | Exposição de metadados públicos somente mediante escolha consciente, padrão restritivo. |
| MA-DEC-021 | B — Contratos tipados e recuperação controlada | Resultados, revisões, IDs e falhas explícitos; reconciliação autenticada, sem retry cego. |
| MA-DEC-022 | B — Stack estável e controlada | Versões fixadas após aferição, dependências auditadas e builds offline reproduzíveis. |
| MA-DEC-023 | B — Design System Adaptive | Tokens semânticos, componentes centralizados, acessibilidade e consistência. |

## Aprovações complementares
- Licença **Apache License 2.0**, texto integral em LICENSE. Revisão de dependências, ativos e avisos antes de distribuir. Metadados Cargo ainda não alterados: escopo apenas documental.
- Plataforma proposta: Windows 11 x64 com target x86_64-pc-windows-msvc; primeira distribuição pretendida como ZIP portátil, executável e runtimes/ativos necessários, sem Rust/Cargo no computador de uso e sem rede. Instalador, assinatura e versões exatas do SDK/toolchain sujeitos à validação. Windows 10 não homologado nesta fase, sem alegação de incompatibilidade.
- Autorização atual: consolidação documental e preparação dos prompts de revisão R02. Implementação, publicação e execução com dados reais não autorizadas.
## Hierarquia
DECISIONS.md e autorização expressa de Koda > documentos normativos R02 > propostas técnicas explicitamente marcadas > fontes R01 arquivadas. Divergências devem ser escaladas à Direção, não decididas por um departamento.
Detalhes: PRODUCT, ARCHITECTURE, CONTRACTS, SECURITY, STORAGE_FORMAT, RECOVERY, DESIGN_SYSTEM, PLATFORM, THREAT_MODEL, VALIDATION, TASKS e RECONCILIATION.
