# MA-FND-004-R02 — parecer de consolidação da Direção
**09/12/2026 | 00 — General Direction | Revisão documental, não homologação funcional.**
Base: My-Another-MA-FND-001-003-R01.zip, SHA-256 718fb21ee639ee100c988d0243f89cbab4f01198f393920c038c8ae98741a05b; três especificações e três pareceres R01, íntegros em archive/department-reports-r01. Baseline documental em archive/baseline-r01. Todos os pareceres convergem quanto à concepção, mas não receberam homologação de contratos.
## Rastreabilidade das divergências
Os IDs IR abaixo são os da revisão CORE (não os IR-01–06 da revisão SECURITY). INT pertence a SECURITY; REV-GUI pertence a GUI. D01–D14 são propostas da revisão CORE; DR-01–12 da GUI. Fechamento de política não é prova de viabilidade nem aprovação de bytes/assinaturas.
| Tema | Conflitos R01 | MA-DEC | Resolução / gate restante |
|---|---|---|---|
| R visual | IR-01/15, INT-02/03, REV-GUI-01 | 010 | Exceção só R; entrega única e reentrada; caminho de segredo Iced/Core/worker pendente. |
| Criação | IR-02/08, INT-04, REV-GUI-02 | 011 | Confirmar guarda antes de publicar; Locked após verificação; protocolo crash pendente. |
| Plataforma | IR-03/19, INT-13, REV-GUI-19 | 002/022/023 | Win11 x64 MSVC; candidatos de versão e MSRV não homologados; aferição posterior. |
| Controle | IR-04/07/18, INT-05/06/14, REV-GUI-08/09/11 | 014/015/021 | Coordenador prioritário + worker; lease até Close candidato; distinguir barreira visual de Locked real. Actor e fronteira de admissão pendentes. |
| Persistência | IR-05/17, INT-09, REV-GUI-04/20 | 012/021 | Layout mínimo de diretório; staging no mesmo volume, sem swaps/gerações; formato binário e Windows crash gate. |
| Contrato | IR-06/13/20, INT-06/12/15, REV-GUI-07/08/10/17 | 021 | IDs/épocas/revisões diferentes, CAS, erro pré-auth genérico, reconciliação. Planos vinculados à origem, destino, credencial e prazo; sem autorização cruzada com backup. |
| Restore | IR-09, INT-09/10, REV-GUI-14/15 | 013/018 | Preserva histórico, RK e linhagem; supera recomendações de nova RK/credenciais obrigatórias do Core e GUI. Sem clone/substituição. |
| Privacidade | IR-10, INT-08/16, REV-GUI-03/18 | 020 | Sem histórico padrão, alias explícito e metadados opt-in; conteúdo protegido; preferências globais separadas. |
| Workspace | IR-11, INT-07, REV-GUI-05/06 | 019 | Modular; Principal atômico/invariante candidato, sem exclusão inicial. Vazio inesperado é reconciliação, não reparo arbitrário. |
| Backup | IR-12/18, INT-11/16, REV-GUI-12/13/21 | 017 | Personalizável; publicação só após verificação completa, externo pode estar não verificado; retenção segura; não reabrir DB após revogação. |
| Rewrap | IR-14/20, INT-12, REV-GUI-16 | 018 | R+nova P em submissão autorizada; reproteger apenas envelopes; regeneração confirma guarda; Locked, histórico preservado. |
| Adaptive | IR-16/19, REV-GUI-18/19/22 | 007/023 | Cor inválida proposta: preservar última válida; fallback visual por preferência antiga corrompida não sobrescreve sem decisão explícita. Gates de contraste, DPI, UIA e latência. |
| Perfis | D03, DR-08 | 016 | Seleção explícita; números de KDF/validação senha candidatos; não calibração silenciosa. |
| Licença | D02, DR-12 | 006/022 | Apache-2.0 aprovada; inventário e auditoria pendentes, manifests intocados. |
## Resolução de propostas agrupadas
D01→002/022; D02→006; D03→016; D04→010/011; D05→019; D06→020; D07→012/014; D08→014/015; D09→017; D10→013; D11→021; D12→007/023; D13→018; D14→012/021. DR-01/02→010/011; DR-03→013; DR-04→014/021; DR-05→020/012; DR-06→019; DR-07→015/014; DR-08→016; DR-09→017; DR-10→023/022; DR-11→018; DR-12→006/022. SECURITY IR-01→010/011, IR-02→014/015/021, IR-03→012/018, IR-04→013/018, IR-05→019/020, IR-06→002/022/023.
## Parâmetros que não representam aprovação isolada
Nomes/extensões, suíte/encoding exatos, perfis e números de KDF, limites de senha e workspace (64 escalares/100 espaços propostos, 80 escalares no R01), 5 min/5s e presets, prazos/retensão, NTFS e mídia, idioma/paletas/contraste/latência, versões de libs e toolchain. R02 deve confirmar ou apresentar alternativa com motivo, impacto e gate. Não selecionar número arbitrário como requisito de segurança validado.
## Parecer e encaminhamento
MA-FND-004: favorável à revisão documental final, NÃO homologado. Bloqueadores: contrato de transferência de segredo, schema/header/backup V1, durable commit/lease Windows, restauração histórica, matriz de revogação/cancelamento, viabilidade Iced, MSRV/dependências, auditoria. A revisão escrita deve separar incerteza técnica que exige futura prova e contradição documental que pode ser resolvida agora. A Direção receberá os três pareceres; somente Koda autoriza implementação após homologação. Nenhuma execução funcional.
