# Planned, not executed here. No downloads or edits to official project.
param([string]$BaselineZip, [switch]$ProbeCachedStack)
$ErrorActionPreference = 'Stop'
$root = Join-Path ([System.IO.Path]::GetTempPath()) ("MA-FND-0050-A-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $root | Out-Null
$log = Join-Path $root 'results.txt'
function Run([string]$exe,[string[]]$argv) {
    & $exe @argv 2>&1 | ForEach-Object { "$_" -replace [regex]::Escape($env:USERPROFILE),'[USERPROFILE]' -replace [regex]::Escape($root),'[FIXTURE]' } | Tee-Object -FilePath $log -Append
    if ($LASTEXITCODE -ne 0) { throw "$exe failed: $LASTEXITCODE" }
}
Write-Host "Fixture: $root; no network, no installation. Keep for evidence."
try {
    Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber,OSArchitecture | Out-String | Tee-Object -FilePath $log -Append
    Get-CimInstance Win32_Processor | Select-Object Name,NumberOfLogicalProcessors | Out-String | Tee-Object -FilePath $log -Append
    Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory | Out-String | Tee-Object -FilePath $log -Append
    if ($BaselineZip) {
        $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $BaselineZip).Hash
        "Baseline SHA256: $hash" | Tee-Object -FilePath $log -Append
        if ($hash -ne 'a3c27f3c72cd767c8ad3298281ea9e28950617dfba6007284b82fb973209ab90') { throw 'Baseline mismatch' }
    }
    Run rustc @('-Vv')
    Run cargo @('-V')
    Run rustup @('target','list','--installed')
    if (-not (Get-Command cl.exe -ErrorAction SilentlyContinue)) { 'cl.exe not in PATH; use VS Developer PowerShell' | Tee-Object -FilePath $log -Append }
    else { Run cl.exe @('/?') }
    $env:CARGO_NET_OFFLINE='true'
    $env:CARGO_TARGET_DIR=Join-Path $root 'target'
    $fixture=Join-Path $root 'probe'
    New-Item -ItemType Directory -Path (Join-Path $fixture 'src') -Force | Out-Null
    @'
[package]
name = "ma-0050-a-probe"
version = "0.0.0"
edition = "2024"
publish = false
[dependencies]
'@ | Set-Content -Encoding ascii (Join-Path $fixture 'Cargo.toml')
    'fn main() { println!("MA-0050 synthetic offline smoke"); }' | Set-Content -Encoding ascii (Join-Path $fixture 'src/main.rs')
    Push-Location $fixture
    try {
        Run cargo @('generate-lockfile','--offline')
        Run cargo @('build','--offline','--locked','--release','--target','x86_64-pc-windows-msvc')
        $binary=Join-Path $env:CARGO_TARGET_DIR 'x86_64-pc-windows-msvc/release/ma-0050-a-probe.exe'
        Run $binary @()
        Get-FileHash -Algorithm SHA256 $binary | Select-Object Hash | Out-String | Tee-Object -FilePath $log -Append
        Compress-Archive -LiteralPath $binary -DestinationPath (Join-Path $root 'offline-smoke.zip')
        if ($ProbeCachedStack) {
            @'
iced = "=0.14.0"
rusqlite = { version = "=0.43.0", features = ["bundled-sqlcipher-vendored-openssl"] }
argon2 = "=0.5.3"
chacha20poly1305 = "=0.10.1"
hkdf = "0.12"
hmac = "0.12"
sha2 = "0.10"
zeroize = "1"
uuid = { version = "1", features = ["v4"] }
'@ | Add-Content -Encoding ascii Cargo.toml
            'fn main() { let c = rusqlite::Connection::open_in_memory().unwrap(); let v:String = c.query_row("PRAGMA cipher_version", [], |r| r.get(0)).expect("SQLCipher codec missing"); assert!(!v.is_empty()); println!("cipher_version={v}"); }' | Set-Content -Encoding ascii src/main.rs
            Run cargo @('generate-lockfile','--offline')
            Run cargo @('tree','--offline','--locked','--target','x86_64-pc-windows-msvc','-e','features')
            Run cargo @('metadata','--offline','--locked','--filter-platform','x86_64-pc-windows-msvc','--format-version','1')
            Run cargo @('build','--offline','--locked','--release','--target','x86_64-pc-windows-msvc')
            Run $binary @()
        }
    } finally { Pop-Location }
} finally {
    Write-Host "Evidence folder: $root. Review results.txt for private paths before sharing. No automatic deletion."
}
