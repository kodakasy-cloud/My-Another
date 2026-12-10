param([Parameter(Mandatory=$true)][string]$Root)
$ErrorActionPreference='Stop'
$rootPath=(Resolve-Path -LiteralPath $Root).Path
$drive=[System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot($rootPath))
if ($drive.DriveFormat -ne 'NTFS' -or $drive.DriveType -ne 'Fixed') { throw 'Local fixed NTFS required' }
$p=Join-Path $rootPath ('ntfs-'+[guid]::NewGuid().ToString('N'))
[IO.Directory]::CreateDirectory($p)|Out-Null
$lock=Join-Path $p 'lease'
$f=[IO.File]::Open($lock,'CreateNew','ReadWrite','ReadWrite')
try {
  $f.Lock(0,1)
  $job=Start-Job -ArgumentList $lock -ScriptBlock { param($l) $g=[IO.File]::Open($l,'Open','ReadWrite','ReadWrite'); try { try {$g.Lock(0,1); 'UNEXPECTED'} catch [IO.IOException] {'BUSY'} } finally {$g.Dispose()} }
  $result=Receive-Job -Job $job -Wait; Remove-Job $job
  if ($result -ne 'BUSY') {throw 'Lease contention failed'}
  'lease contention: PASS'
} finally {$f.Dispose()}
$g=[IO.File]::Open($lock,'Open','ReadWrite','ReadWrite'); try {$g.Lock(0,1); 'lease reacquisition: PASS'} finally {$g.Dispose()}
$a=Join-Path $p 'staging'; $b=Join-Path $p 'final'
[IO.File]::WriteAllText($a,'synthetic-new'); [IO.File]::WriteAllText($b,'synthetic-existing')
$failed=$false
try {[IO.File]::Move($a,$b)} catch [IO.IOException] {$failed=$true}
if (!$failed -or [IO.File]::ReadAllText($b) -ne 'synthetic-existing') {throw 'overwrite protection failed'}
'collision no overwrite: PASS'
$c=Join-Path $p 'published'
[IO.File]::Move($a,$c)
if ([IO.File]::ReadAllText($c) -ne 'synthetic-new') {throw 'publication failed'}
'publication same volume: PASS'
# .NET Replace maps to Windows replacement semantics; not a durability/TOCTOU proof.
$d=Join-Path $p 'candidate'; $old=Join-Path $p 'previous'
[IO.File]::WriteAllText($d,'synthetic-next')
$h=[IO.File]::Open($d,'Open','ReadWrite','None'); try {$h.Flush($true)} finally {$h.Dispose()}
[IO.File]::Replace($d,$c,$old)
if ([IO.File]::ReadAllText($c) -ne 'synthetic-next' -or [IO.File]::ReadAllText($old) -ne 'synthetic-new') {throw 'replace failed'}
'replace + previous: PASS; power loss not tested'
