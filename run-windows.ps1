$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if ($env:OS -ne 'Windows_NT') { throw 'Windows required' }
$root = Join-Path $PSScriptRoot ('run-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $root | Out-Null
function Run-Cargo { param([string[]]$Arguments) & cargo @Arguments; if ($LASTEXITCODE -ne 0) { throw "Cargo failed: $LASTEXITCODE" } }
Start-Transcript -Path (Join-Path $root 'transcript.txt')
try {
  rustc -vV
  if ((rustc -vV | Out-String) -notmatch 'host: x86_64-pc-windows-msvc') { throw 'MSVC x64 required' }
  Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors
  Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,TotalVisibleMemorySize
  if (!(Test-Path -LiteralPath 'Cargo.lock')) { Run-Cargo -Arguments @('generate-lockfile') }
  Run-Cargo -Arguments @('fetch','--locked')
  Run-Cargo -Arguments @('tree','--locked','-e','features')
  cargo metadata --locked --format-version 1 | Set-Content -Encoding UTF8 (Join-Path $root 'metadata.json')
  if ($LASTEXITCODE -ne 0) { throw 'metadata failed' }
  Run-Cargo -Arguments @('build','--release','--locked','--offline')
  & (Join-Path $PSScriptRoot 'target\release\ma-fnd-005-b-probe.exe') (Join-Path $root 'db-probe')
  if ($LASTEXITCODE -ne 0) { throw 'probe failed' }
  & (Join-Path $PSScriptRoot 'ntfs-probe.ps1') $root
} finally { Stop-Transcript }
