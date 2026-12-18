<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-dark-mode-elevation-surfaces.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-dark-mode-elevation-surfaces'
)

$ErrorActionPreference = 'Stop'
$SkillId = '297'
$SkillSlug = 'uxd-dark-mode-elevation-surfaces'
$RepoUrl = 'https://github.com/vbc-official/uxd-dark-mode-elevation-surfaces.git'

$RequiredInputs = @(
    @{ Field = 'Light-Mode Semantic Tokens'; Detail = 'Existing background, surface, text, border, and accent semantic tokens.' },
    @{ Field = 'Brand Hue & Mood'; Detail = 'Whether dark surfaces should be pure neutral, cool-tinted, or warm-tinted.' },
    @{ Field = 'Elevation Tiers'; Detail = 'Number of stacked layers (Canvas, Card, Popover/Dropdown, Modal, Tooltip).' },
    @{ Field = 'Contrast Requirements'; Detail = 'WCAG 2.2 AA / APCA targets for text, muted captions, and borders.' }
)
$Checklist = @(
    'Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values.',
    'Complete semantic token mapping mirroring all light-mode keys.',
    'Contrast audit confirming >= 4.5:1 text and >= 3:1 input/focus boundaries on elevated surfaces.',
    'Media/SVG adaptation checklist preventing invisible dark logos or harsh white image boxes.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Crafting Balanced Dark Mode Surfaces, Borders, and Elevation'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
