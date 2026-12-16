# Read-only diagnostic: no install, build, signing or policy changes.
$ErrorActionPreference = 'Stop'
$root = Join-Path ${env:ProgramFiles(x86)} 'Windows Kits\10'
$include = Join-Path $root 'Include'
$versions = @()
if (Test-Path -LiteralPath $include) {
    $versions = @(Get-ChildItem -LiteralPath $include -Directory | Where-Object {
        Test-Path -LiteralPath (Join-Path $_.FullName 'km\ntddk.h')
    } | ForEach-Object { $_.Name } | Sort-Object)
}
$msbuild = Get-Command MSBuild.exe -ErrorAction SilentlyContinue
$vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
$vs = @()
$msbuildCandidates = @()
$libVersions = @()
$libRoot = Join-Path $root "Lib"
if (Test-Path -LiteralPath $libRoot) {
    $libVersions = @(Get-ChildItem -LiteralPath $libRoot -Directory | Where-Object {
        Test-Path -LiteralPath (Join-Path $_.FullName "km\x64\ntoskrnl.lib")
    } | ForEach-Object { $_.Name } | Sort-Object)
}
if (Test-Path -LiteralPath $vswhere) {
    $vs = @(& $vswhere -products '*' -requires Microsoft.Component.MSBuild -property installationVersion)
    if ($LASTEXITCODE -ne 0) { throw 'vswhere inventory failed' }
    $msbuildCandidates = @(& $vswhere -products '*' -requires Microsoft.Component.MSBuild -find 'MSBuild\**\Bin\MSBuild.exe' | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf })
    if ($LASTEXITCODE -ne 0) { throw 'vswhere MSBuild discovery failed' }
}
[ordered]@{
    kernelHeaderVersions = $versions
    x64KernelLibraryVersions = $libVersions
    msbuildOnPath = [bool]$msbuild
    msbuildFoundViaVswhere = ($msbuildCandidates.Count -gt 0)
    visualStudioMSBuildVersions = $vs
    nativeWdkBuild = 'NOT_RUN'
} | ConvertTo-Json -Compress
