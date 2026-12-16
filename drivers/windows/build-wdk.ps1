param(
    [Parameter(Mandatory=$true)][string]$KitVersion,
    [string]$MSBuildPath
)
$ErrorActionPreference = 'Stop'
if ($KitVersion -notmatch '^\d+\.\d+\.\d+\.\d+$') { throw 'Specify an installed WDK kit version' }
$kits = Join-Path ${env:ProgramFiles(x86)} 'Windows Kits\10'
$header = Join-Path $kits "Include\$KitVersion\km\ntddk.h"
if (!(Test-Path -LiteralPath $header)) { throw "WDK kernel headers unavailable: $KitVersion" }
$lib = Join-Path $kits "Lib\$KitVersion\km\x64\ntoskrnl.lib"
if (!(Test-Path -LiteralPath $lib -PathType Leaf)) { throw "WDK x64 kernel library unavailable: $KitVersion" }
if ($MSBuildPath) {
    $exe = Get-Item -LiteralPath $MSBuildPath -ErrorAction Stop
    if ($exe.PSIsContainer -or $exe.Name -ine 'MSBuild.exe') { throw 'Expected an explicit trusted MSBuild.exe path' }
    $msbuild = $exe.FullName
} else {
    $msbuild = (Get-Command MSBuild.exe -ErrorAction Stop).Source
}
$python = (Get-Command python.exe -ErrorAction Stop).Source
$project = Join-Path $PSScriptRoot 'CryoLab.vcxproj'
$started = [DateTime]::UtcNow
& $msbuild $project /t:Rebuild /p:Configuration=Debug /p:Platform=x64 "/p:WindowsTargetPlatformVersion=$KitVersion" /m:1 /nologo
if ($LASTEXITCODE -ne 0) { throw "WDK build failed: $LASTEXITCODE" }
$drivers = @(Get-ChildItem -LiteralPath $PSScriptRoot -Filter 'CryoLab.sys' -File -Recurse)
$drivers = @($drivers | Where-Object { $_.LastWriteTimeUtc -ge $started -and $_.Length -gt 0 })
if ($drivers.Count -eq 0) { throw 'No fresh nonempty compiled driver artifact found' }
foreach ($driver in $drivers) {
    & $python (Join-Path $PSScriptRoot 'pe_gate.py') $driver.FullName
    if ($LASTEXITCODE -ne 0) { throw 'Driver PE structural gate failed' }
}
$drivers | Get-FileHash -Algorithm SHA256 | Format-Table -AutoSize
Write-Output 'CRYO_WDK_BUILD_PASS'
