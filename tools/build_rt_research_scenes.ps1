# Export the inherited research wallpapers from the author's local card art archive.
param([string]$Archive = 'E:/Downloads/League Universe/Legends of Runeterra/Card Art/Artist Portfolios/SIXMOREVODKA')
$ErrorActionPreference = 'Stop'
$out = Join-Path $PSScriptRoot '../gfx/interface/techtree'
# Width and height match the original sprite bounds, including odd-sized panels.
$scenes = @(
    'infantry 1920 1080 01PZ055 Astute Academic'
    'creatures 2276 1280 03DE006 Screeching Dragon'
    'support 1920 1228 01DE043 War Chefs'
    'naval 1920 756 02BW027 Hunting Fleet'
    'robotics 1920 948 01PZ003 Assembly Bot'
    'engineering 1920 841 01PZ019 Eager Apprentice'
    'air 1920 1080 01DE004 Silverwing Vanguard'
    'school 1920 906 01NX033 Trifarian Assessor'
    'vehicles 1920 1080 01PZ007 Parade Electrorig'
    'industry 1920 904 01DE034 Battlesmith'
    'tribal 2276 1280 01FR037 Avarosan Outriders'
    'implants 1220 1730 01PZ013 Augmented Experimenter'
    'doctrine_automated_warfare 460 1406 01PZ006 Plaza Guardian'
    'doctrine_elite_army 460 1406 01DE001 Vanguard Bannerman'
    'doctrine_grand_army 460 1406 01NX010 Legion General'
    'doctrine_terror_tactics 460 1406 01SI024 Spectral Rider'
    'doctrine_outsider_warfare 460 1406 01FR040 Rimetusk Shaman'
    'doctrine_navy 460 1412 02NX001 The Leviathan'
    'doctrine_air_de 461 1412 01DE030 Silverwing Diver'
    'doctrine_air_pa 461 1412 01PZ009 Amateur Aeronaut'
    'doctrine_air_ed 461 1412 01IO021 Windfarer Hatchling'
)
$wallpapers = @()
foreach ($scene in $scenes) {
    $key, $w, $h, $id, $title = $scene -split ' ', 5
    $source = Join-Path $Archive "$id - $title - 2560x1280.jpg"
    if (!(Test-Path -LiteralPath $source)) { throw "Missing $source" }
    $size = "${w}x${h}"
    $panel = $key.StartsWith('doctrine_')
    $brightness = if ($panel) { 26 } else { 72 }
    $export = @('-define','dds:mipmaps=0','-define','dds:compression=dxt5')
    $argsArt = @($source,'-resize',"$size^",'-gravity','center','-extent',$size,
        '-modulate',"$brightness,68,100",'-fill','#0b151e','-colorize','16%')
    if ($key -in 'industry','vehicles') {
        # These two legacy pictures are no longer bound to the campaign GUI.
        $argsArt += @('(','-size',$size,'xc:white','-shave','36x36','-bordercolor','black',
            '-border','36x36','-blur','0x42','-evaluate','multiply','0.53',')','-compose','CopyOpacity','-composite')
    } else {
        $wallpapers += Join-Path $out "rt_scene_$key.dds"
    }
    magick @argsArt @export (Join-Path $out "rt_scene_$key.dds")
    if ($LASTEXITCODE) { throw "Failed to export $key" }
    if ($key -eq 'doctrine_air_de') {
        # The GUI places this smaller backing sprite under the first air panel.
        magick @argsArt -gravity northwest -crop '360x660+0+0' +repage @export (Join-Path $out 'rt_scene_strategic_destruction.dds')
        if ($LASTEXITCODE) { throw 'Failed to export air backing' }
        $wallpapers += Join-Path $out 'rt_scene_strategic_destruction.dds'
    }
}
& "$PSScriptRoot/fade_research_art.ps1" -Textures $wallpapers
