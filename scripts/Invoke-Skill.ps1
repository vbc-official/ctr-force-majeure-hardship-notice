<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-force-majeure-hardship-notice.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-force-majeure-hardship-notice'
)

$ErrorActionPreference = 'Stop'
$SkillId = '123'
$SkillSlug = 'ctr-force-majeure-hardship-notice'
$RepoUrl = 'https://github.com/vbc-official/ctr-force-majeure-hardship-notice.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Hai Bên & Hợp đồng'; Detail = 'Số hợp đồng, nghĩa vụ đang bị ảnh hưởng (giao hàng, thi công, thanh toán).' },
    @{ Field = 'Loại sự kiện & Mô tả thực tế'; Detail = 'Sự kiện Bất khả kháng (Force Majeure) hay Hoàn cảnh thay đổi cơ bản (Hardship); ngày bắt đầu xảy ra.' },
    @{ Field = 'Tài liệu chứng minh khách quan'; Detail = 'Văn bản của cơ quan nhà nước, xác nhận của VCCI, thông báo hãng tàu/cảng, chỉ số giá thị trường.' },
    @{ Field = 'Mức độ tác động trực tiếp'; Detail = 'Giải thích mối quan hệ nhân quả giữa sự kiện và việc không thể thực hiện nghĩa vụ hợp đồng.' },
    @{ Field = 'Đề xuất giải pháp'; Detail = 'Xin gia hạn tiến độ bao nhiêu ngày, tạm hoãn thực hiện, hay đề xuất đàm phán lại đơn giá/chia sẻ chi phí.' }
)
$Checklist = @(
    'Công văn Thông báo Sự kiện bất khả kháng hoặc Yêu cầu đàm phán lại (Điều 420 BLDS) chuẩn NĐ 30/2020.',
    'Phần lập luận đáp ứng đủ 3 tiêu chí Bất khả kháng (Điều 156 BLDS) hoặc 5 tiêu chí Hardship (Điều 420 BLDS).',
    'Danh mục tài liệu chứng minh khách quan cần đính kèm.',
    'Đề xuất lộ trình gia hạn/đàm phán lại và lưu ý tiếp tục thực hiện nghĩa vụ trong thời gian chờ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn Thông báo sự kiện bất khả kháng và yêu cầu đàm phán lại hợp đồng'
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
