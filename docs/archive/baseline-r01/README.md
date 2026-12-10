# My Another
Created by Koda · V0.0.1 — Conception · alvo V0.1.0 — Foundation

Aplicativo de organização pessoal e empresarial, exclusivamente para Windows, offline, em Rust + Iced, com cofres locais criptografados.

Este pacote é uma base de planejamento e um esqueleto Cargo sem funcionalidades. Não é um aplicativo utilizável nem deve receber dados reais. A implementação depende de autorização da Direção Geral.

## Como começar
1. Extraia o ZIP em uma pasta nova, sem sobrescrever um repositório existente.
2. Leia `AGENTS.md`, `docs/DECISIONS.md` e `docs/TASKS.md`.
3. Envie os arquivos `docs/prompts/01-CORE.md`, `02-SECURITY.md` e `03-GUI.md` aos respectivos chats, juntamente com a documentação comum.
4. Aguarde autorização das tarefas. O primeiro trabalho proposto é especificação, não implementação.

## Verificação local do esqueleto (PowerShell)
Na raiz, com Rust/Cargo instalados:
```powershell
cargo metadata --no-deps --format-version 1
cargo fmt --all -- --check
cargo check --workspace
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```
Os crates não têm dependências externas nem testes funcionais nesta etapa. Cargo.lock deverá ser gerado e versionado na primeira validação local. Nenhum desses comandos foi executado no ambiente de geração do pacote, que não possui Cargo.

## Licença
Open Source aprovado como modelo. Licença específica ainda pendente (Apache-2.0 recomendada anteriormente). Não publicar/distribuir como código aberto até inserir a licença escolhida e revisar as dependências. Não há arquivo LICENSE neste pacote para evitar declarar uma licença não aprovada.
