<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-logistics-3pl-warehousing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-logistics-3pl-warehousing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '117'
$SkillSlug = 'ctr-logistics-3pl-warehousing'
$RepoUrl = 'https://github.com/vbc-official/ctr-logistics-3pl-warehousing.git'

$RequiredInputs = @(
    @{ Field = 'Chủ hàng & Đơn vị 3PL'; Detail = 'Thông tin pháp nhân, địa chỉ kho bãi, giấy phép kinh doanh vận tải/PCCC kho.' },
    @{ Field = 'Đặc tính hàng hóa'; Detail = 'Loại hàng, yêu cầu bảo quản đặc biệt (nhiệt độ kho lạnh, hàng dễ vỡ, hàng nguy hiểm), giá trị hàng hóa.' },
    @{ Field = 'Phạm vi dịch vụ 3PL'; Detail = 'Vận chuyển tuyến nào, lưu kho (pallet/m2), bốc xếp, dán tem, kiểm kê định kỳ, giao hàng thu hộ COD (nếu có).' },
    @{ Field = 'Bảng giá & Phụ phí'; Detail = 'Cước vận chuyển, phí lưu kho, phí bốc xếp, phí chờ xe (demurrage), phụ phí nhiên liệu.' },
    @{ Field = 'Mức bồi thường & Bảo hiểm'; Detail = 'Mức bồi thường hàng mất/hỏng (100% giá trị hóa đơn hay theo giới hạn NĐ 163), trách nhiệm mua bảo hiểm hàng hóa.' }
)
$Checklist = @(
    'Hợp đồng dịch vụ vận chuyển và kho vận 3PL chuẩn Luật Thương mại 2005 & NĐ 163/2017.',
    'Phụ lục Bảng giá cước, phụ phí, KPI giao hàng (OTIF) và quy trình kiểm kê tồn kho.',
    'Điều khoản khai báo giá trị hàng hóa, bảo hiểm và mức bồi thường tổn thất rõ ràng.',
    'Quy trình xử lý sự cố, lập biên bản hiện trường và thời hạn khiếu nại.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
