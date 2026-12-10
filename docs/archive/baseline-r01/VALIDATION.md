# Critérios de homologação — proposta

## Esqueleto V0.0.1
Validar manifests, membros do workspace e ausência de dependências externas. Executar localmente cargo metadata, fmt, check, clippy e test. Registrar toolchain e ambiente. O pacote não contém testes funcionais.

## Foundation V0.1.0
- Build e execução em versões Windows homologadas, sem internet e sem conta online.
- Criação/abertura/fechamento de múltiplos cofres; senha incorreta rejeitada; dados isolados; persistência após reinício.
- Criação e seleção de workspaces; nenhuma exposição de dados entre cofres.
- Evidência de proteção de banco e arquivos auxiliares; verificação de adulteração e corrupção; logs sem segredos.
- Interrupção de gravação e migração; concorrência; erros de disco e restauração sem perda indevida do original.
- Backup manual/automático, histórico, verificação, restauração e recuperação de senha com chave válida; rejeição de chave inválida; testar credenciais antigas.
- GUI: temas claro/escuro/automático, destaque, navegação por teclado, redimensionamento, estados de erro e operação sem bloqueio prolongado.
- Testes unitários e integração com dados sintéticos; fmt/check/clippy/build/test; revisão de dependências/licenças e documentação atualizada.

Não declarar segurança comprovada apenas pela aprovação de testes. Relatar evidência, escopo, riscos residuais e resultados reais. Homologação depende de aprovação de Koda.
