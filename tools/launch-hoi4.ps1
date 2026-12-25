[CmdletBinding()]
param(
    [ValidateSet('Auto', 'Save', 'Fresh', 'Menu')]
    [string]$Mode = 'Auto',
    [ValidatePattern('^[A-Z0-9]{3}$')]
    [string]$Country = 'VOI',
    [string]$Save,
    [switch]$GameDebug,
    [switch]$Preview,
    [string]$GameDirectory = 'E:/SteamLibrary/steamapps/common/Hearts of Iron IV'
)

$ErrorActionPreference = 'Stop'
$userDirectory = (Resolve-Path (Join-Path $PSScriptRoot '../../..')).Path
$saveDirectory = Join-Path $userDirectory 'save games'
$continueFile = Join-Path $userDirectory 'continue_game.json'
$exe = Join-Path $GameDirectory 'hoi4.exe'
if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) { throw "HOI4 executable missing: $exe" }
if ($Save -and $Mode -in 'Fresh', 'Menu') { throw '-Save requires Auto or Save mode.' }

$selected = $null
if ($Save) {
    if ([IO.Path]::GetFileName($Save) -ne $Save -or $Save -notlike '*.hoi4') {
        throw '-Save must be a .hoi4 filename in the local save games folder.'
    }
    $selected = Get-Item -LiteralPath (Join-Path $saveDirectory $Save)
    if ($selected.PSIsContainer) { throw '-Save must name a save file.' }
} elseif ($Mode -in 'Auto', 'Save') {
    $selected = Get-ChildItem -LiteralPath $saveDirectory -Filter "${Country}_*.hoi4" -File -ErrorAction SilentlyContinue |
        Sort-Object LastWriteTimeUtc, Name -Descending | Select-Object -First 1
}
if ($Mode -eq 'Save' -and -not $selected) { throw "No prepared $Country save found." }

$launchArguments = @()
if ($GameDebug) { $launchArguments += '-debug' }
if ($selected) {
    $launchArguments += '-continuelastsave'
    Write-Host "Resume $($selected.Name)"
} elseif ($Mode -ne 'Menu') {
    $launchArguments += "-start_tag=$Country"
    Write-Host "Start a fresh game as $Country"
} else {
    Write-Host 'Open the main menu'
}
Write-Host "Arguments: $($launchArguments -join ' ')"
# Playtests use the shared local Azir checkout. Never swap in a standalone package.
$settings = Get-Content -LiteralPath (Join-Path $userDirectory 'dlc_load.json') -Raw | ConvertFrom-Json
$enabled = @($settings.enabled_mods | ForEach-Object { $_ -replace '\\', '/' })
$required = @('mod/ugc_3032467701.mod', 'mod/Azir.mod')
$allowed = $required + 'mod/RuneterraRadio.mod'
$missing = @($required | Where-Object { $_ -notin $enabled })
$extra = @($enabled | Where-Object { $_ -notin $allowed })
if ($missing.Count -or $extra.Count -or ($enabled | Sort-Object -Unique).Count -ne $enabled.Count) {
    throw "Select Workshop Runeterra and local Azir, with optional Runeterra Radio only. Quarior is integrated. Current mods: $($enabled -join ', ')."
}
$checkout = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
foreach ($mod in $enabled) {
    $descriptor = Join-Path $userDirectory $mod
    $target = @(Select-String -LiteralPath $descriptor -Pattern '^\s*path\s*=\s*"([^"]+)"\s*$')
    if ($target.Count -ne 1) { throw "Expected one package path in $descriptor." }
    $folder = [IO.Path]::GetFullPath($target[0].Matches[0].Groups[1].Value, $userDirectory).TrimEnd('\', '/')
    if ($mod -eq 'mod/Azir.mod') {
        if ($folder -ne $checkout) { throw "$descriptor must point to $checkout. Found $folder." }
        foreach ($file in @($descriptor, (Join-Path $checkout 'descriptor.mod'))) {
            $content = Get-Content -LiteralPath $file -Raw
            if ($content -notmatch 'dependencies\s*=\s*\{\s*"Runeterra"\s*\}') {
                throw "Expected Runeterra as the sole dependency in $file."
            }
        }
        foreach ($part in @('common/defines/zzz_Runeterra-00_defines.lua', 'events/MageRebellion.txt', 'common/ideas/MRE.txt')) {
            if (-not (Test-Path -LiteralPath (Join-Path $checkout $part) -PathType Leaf)) {
                throw "Missing integrated Quarior file: $part"
            }
        }
    } elseif ($mod -eq 'mod/RuneterraRadio.mod') {
        if ($folder -ne (Join-Path $userDirectory 'mod/RuneterraRadio')) { throw "Unexpected Radio path in $descriptor." }
    } elseif ($mod -match '^mod/ugc_(\d+)\.mod$') {
        if ($folder -notmatch "[\\/]workshop[\\/]content[\\/]394360[\\/]$($Matches[1])$") {
            throw "Unexpected Workshop dependency path in $descriptor. Found $folder."
        }
    }
    if (-not (Test-Path -LiteralPath (Join-Path $folder 'descriptor.mod') -PathType Leaf)) {
        throw "Missing descriptor.mod in $folder."
    }
}
Write-Host "Verified main Azir checkout at $checkout. Enabled mods: $($enabled -join ', ')."
if ($Preview) { return }
if (Get-Process hoi4 -ErrorAction SilentlyContinue) {
    throw 'HOI4 is already running. Exit it before launching a different test session.'
}

if ($selected) {
    $current = if (Test-Path -LiteralPath $continueFile) {
        Get-Content -LiteralPath $continueFile -Raw | ConvertFrom-Json
    }
    if ($current.filename -ne $selected.Name -or $current.is_remote) {
        if (Test-Path -LiteralPath $continueFile) {
            Copy-Item -LiteralPath $continueFile -Destination "$continueFile.azir-previous"
        }
        $pointer = @{
            title = $selected.BaseName
            desc = ''
            date = $selected.LastWriteTime.ToString('ddd MMM d HH:mm:ss yyyy', [Globalization.CultureInfo]::InvariantCulture)
            filename = $selected.Name
            is_remote = $false
        } | ConvertTo-Json
        [IO.File]::WriteAllText($continueFile, $pointer)
    }
}

$launch = @{ FilePath = $exe; WorkingDirectory = $GameDirectory; WindowStyle = 'Normal' }
if ($launchArguments.Count) { $launch.ArgumentList = $launchArguments }
Start-Process @launch
