# Plataforma e stack
Aprovação complementar de Koda: Windows exclusivo, plataforma proposta Windows 11 x64 MSVC; ZIP portátil inicial com runtime e ativos necessários, uso offline sem instalação Rust/Cargo. Homologação de versões exatas do Windows/SDK, assinatura, SmartScreen e dependências nativas pendente. Windows 10, ARM64, x86 não fazem parte da primeira matriz.
| Componente | Candidato (não fixado, não instalado) |
|---|---|
| Cargo | workspace, edição 2024/resolver 3 já no esqueleto |
| Rust | 1.100.1 (R01) ou 1.98.1 disponível no PC de Koda, após confirmar/auditar |
| GUI | Iced 0.14 |
| DB | SQLCipher 4.x Community + rusqlite compatível |
| Criptografia | bibliotecas consolidadas para suite SECURITY.md |
Fixar versões após validação da árvore completa, target e features; MSRV real demonstrado (inicialmente pode coincidir com toolchain de release); Cargo.lock, rust-toolchain, fontes vendorizadas/cache, SDK/runtime/ativos inventariados; não prometer builds bit a bit até testar. Sem downloads durante uso. 
Apache-2.0 do produto aprovada; revisar licenças transitivas/nativas (incl. SQLCipher), fontes, ícones, avisos e SBOM antes de release. Manifests mantidos byte a byte, inclusive comentário histórico de licença pendente; DECISIONS.md e LICENSE são a autoridade documental; sincronização Cargo em tarefa futura autorizada, não agora.
