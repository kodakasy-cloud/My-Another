# Registro de decisões

Data de aprovação conceitual: 05/12/2026. Autoridade: Koda, com apoio da Direção Geral.

| ID | Decisão aprovada | Consequência |
|---|---|---|
| MA-DEC-001 | Modelo C — Cofres e espaços de trabalho | Isolamento por cofre; espaços organizacionais internos. |
| MA-DEC-002 | Modelo A — Windows exclusivo | Sem compromisso com outras plataformas. |
| MA-DEC-003 | Modelo A — Senha individual por cofre | Sem senha geral obrigatória do aplicativo. |
| MA-DEC-004 | Modelo B — Banco de dados criptografado | Banco independente por cofre. |
| MA-DEC-005 | Modelo C — Sistema completo de recuperação | Backups manuais/automáticos, histórico, verificação, restauração e chave de recuperação individual. |
| MA-DEC-006 | Modelo A — Open Source | Licença exata ainda não aprovada. |
| MA-DEC-007 | Modelo D — Adaptive | Temas claro/escuro, seguir Windows e cor de destaque personalizável. |
| MA-DEC-008 | Modelo A — Foundation | V0.1.0 sem módulos funcionais de notas, agenda e finanças. |
| MA-DEC-009 | Modelo B — Monólito modular com Cargo Workspace | Um aplicativo, crates separados por responsabilidade. |

## Pendências (não aprovadas)
- Licença específica; Apache-2.0 é a recomendação anterior. Revisar licenças transitivas e ativos.
- Versões/arquiteturas Windows, toolchain Rust e versões das dependências; instalador/portabilidade.
- SQLite/SQLCipher, rusqlite, Argon2id, zeroize e UUID são candidatos, não dependências aprovadas.
- Extensão `.myanother`, layout físico, gerenciamento de chaves e migrações.
- Política de senha, bloqueio de 5 minutos, troca de cofre, suspensão, retenção e frequência de backups.
- Idioma inicial pt-BR, paletas Midnight/Minimal, navegação e acessibilidade detalhada.
- Nomes exatos de crates, edição Rust 2024 e divisão de tarefas deste pacote são propostas operacionais.

A aprovação da concepção não autoriza implementação funcional nem publicação. Mudanças futuras devem ter ID, data, contexto, alternativas, decisão, consequências e aprovação.
