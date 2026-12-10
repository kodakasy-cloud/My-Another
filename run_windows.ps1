$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force evidence | Out-Null
rustc -Vv | Tee-Object evidence/rustc.txt
cargo -V | Tee-Object evidence/cargo.txt
if ($LASTEXITCODE -ne 0) { throw "Cargo indisponível" }
Push-Location iced
try {
    cargo check --offline 2>&1 | Tee-Object ../evidence/iced-check.txt
    if ($LASTEXITCODE -ne 0) { throw "Check offline falhou. Não baixar dependências sem decisão da Direção." }
    cargo tree --offline | Tee-Object ../evidence/iced-tree.txt
    cargo metadata --offline --format-version 1 | Set-Content ../evidence/iced-metadata.json
    cargo run --offline
    if ($LASTEXITCODE -ne 0) { throw "Execução falhou." }
} finally { Pop-Location }
