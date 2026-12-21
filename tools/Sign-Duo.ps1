# SPDX-License-Identifier: GPL-2.0-or-later
# Use a reviewed copy of this script on the signing PC, outside the build runner.
[CmdletBinding(DefaultParameterSetName='Sign')]
param(
    [Parameter(Mandatory)][string]$Apk,
    [Parameter(Mandatory)][ValidatePattern('^[0-9a-fA-F]{64}$')][string]$ExpectedSha256,
    [Parameter(Mandatory, ParameterSetName='Verify')][switch]$VerifyOnly,
    [Parameter(Mandatory, ParameterSetName='Sign')][string]$PreviousApk,
    [Parameter(Mandatory, ParameterSetName='Sign')][string]$KeyDirectory,
    [Parameter(Mandatory, ParameterSetName='Sign')][string]$OutputApk,
    [string]$JavaHome = "$env:ProgramFiles\Android\Android Studio\jbr",
    [string]$BuildTools = "$env:LOCALAPPDATA\Android\Sdk\build-tools\36.0.0",
    [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$cert = '82ef79f6aa3eafe00f170f7513eda82c204ce62fe181fc8672e7580e937e4174'
$java = Join-Path $JavaHome 'bin\java.exe'
$tool = Join-Path $BuildTools 'lib\apksigner.jar'
$check = Join-Path (Split-Path -Parent $PSScriptRoot) 'verify.py'

function Get-DuoCode([string]$Path) {
    $info = & "$BuildTools\aapt2.exe" dump badging $Path
    if ($LASTEXITCODE -ne 0 -or $info[0] -cnotmatch "^package: name='io\.github\.krystovirus\.dolphinduo' versionCode='([0-9]+)' ") {
        throw 'Unexpected application ID or missing version code'
    }
    return [int]$Matches[1]
}

function Assert-DuoSignature([string]$Path) {
    $info = & $java --enable-native-access=ALL-UNNAMED -jar $tool verify --verbose --print-certs $Path
    if ($LASTEXITCODE -ne 0 -or $info -notcontains 'Number of signers: 1' -or
        $info -notcontains "Signer #1 certificate SHA-256 digest: $cert" -or
        -not ($info -match '^Verified using v2 scheme .*: true$') -or
        -not ($info -match '^Verified using v3 scheme .*: true$')) {
        throw 'Invalid signature or unexpected release key'
    }
}

function Assert-DuoPayload([string]$Path) {
    & "$BuildTools\zipalign.exe" -c -P 16 4 $Path
    if ($LASTEXITCODE -ne 0) { throw 'APK alignment check failed' }
    & $Python $check $Path
    if ($LASTEXITCODE -ne 0) { throw 'GBA integration check failed' }
}

$inputPath = (Resolve-Path -LiteralPath $Apk).Path
if ((Get-FileHash -LiteralPath $inputPath -Algorithm SHA256).Hash -ne $ExpectedSha256) {
    throw 'Unexpected APK checksum'
}
$code = Get-DuoCode $inputPath
if ($VerifyOnly) {
    Assert-DuoSignature $inputPath
    Assert-DuoPayload $inputPath
    Write-Output "Verified signed Dolphin Duo, version code $code"
    return
}
$prior = (Resolve-Path -LiteralPath $PreviousApk).Path
Assert-DuoSignature $prior
if ($code -le [Math]::Max(260903981, (Get-DuoCode $prior)) -or $code -ge 2100000000) {
    throw 'Version code must increase over the previous release'
}
$dest = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputApk)
if (-not $dest.EndsWith('.apk') -or (Test-Path -LiteralPath $dest)) { throw 'Choose a new APK output path' }
$dir = (Resolve-Path -LiteralPath $KeyDirectory).Path
$temp = $dest + '.' + [Guid]::NewGuid().ToString('N') + '.tmp.apk'
try {
    [IO.File]::Copy($inputPath, $temp, $false)
    if ((Get-FileHash -LiteralPath $temp).Hash -ne $ExpectedSha256) { throw 'APK changed' }
    Assert-DuoPayload $temp
    Add-Type -AssemblyName System.Security
    $protected = [IO.File]::ReadAllBytes((Join-Path $dir 'duo.dpapi'))
    if (Test-Path Env:\DUO_PASSPHRASE) { throw 'Use a clean signing environment' }
    try {
        $env:DUO_PASSPHRASE = [Convert]::ToBase64String([Security.Cryptography.ProtectedData]::Unprotect(
            $protected, $null, [Security.Cryptography.DataProtectionScope]::CurrentUser))
        & $java --enable-native-access=ALL-UNNAMED -jar $tool sign --ks "$dir\duo.p12" --ks-key-alias duo --ks-pass env:DUO_PASSPHRASE --key-pass env:DUO_PASSPHRASE --v4-signing-enabled false $temp
        if ($LASTEXITCODE -ne 0) { throw 'Signing failed' }
    } finally {
        Remove-Item Env:\DUO_PASSPHRASE -ErrorAction SilentlyContinue
    }
    Assert-DuoSignature $temp
    Assert-DuoPayload $temp
    if ((Get-DuoCode $temp) -ne $code) { throw 'Version mismatch' }
    [IO.File]::Move($temp, $dest)
    Get-FileHash -LiteralPath $dest -Algorithm SHA256
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp }
}
