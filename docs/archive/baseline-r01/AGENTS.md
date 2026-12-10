# Regras permanentes — My Another

Direção Geral (00) coordena o produto; Koda aprova decisões e autoriza tarefas. Departamentos 01 Core & Architecture, 02 Cryptography & Storage e 03 GUI & User Experience trabalham dentro dos limites de `docs/ARCHITECTURE.md`.

- Ler `docs/DECISIONS.md`, `docs/TASKS.md` e contratos pertinentes antes de qualquer alteração.
- Não implementar tarefas sem autorização explícita. Não tratar propostas como decisões aprovadas.
- Não modificar arquivos de outro departamento sem coordenação. Mudanças de contrato requerem revisão dos consumidores e da Direção.
- Manter funcionamento offline, sem telemetria, servidores, plugins externos ou segredos nos logs/repositório.
- Não criar primitivas criptográficas próprias. Não usar dados reais em testes. Não criar persistência sensível em texto puro.
- Não afirmar que um teste foi executado sem evidência. Informar limitações, riscos e desvios.
- Atualizar a documentação correspondente na mesma entrega; registrar decisões novas e impactos no changelog quando autorizados.
- Não compartilhar senhas, chaves, cofres reais ou backups nos chats.

## Fluxo
Proposta → autorização → implementação (quando aplicável) → testes → revisão → homologação pela Direção Geral com aprovação de Koda.

Relatório de entrega: ID e revisão; escopo; arquivos alterados; decisões; comandos e resultados reais; riscos/pendências; instruções de reprodução; impactos em outros departamentos. Não avançar para outra tarefa sem autorização.
