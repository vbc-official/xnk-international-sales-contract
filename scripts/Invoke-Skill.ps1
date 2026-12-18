<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-international-sales-contract.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-international-sales-contract'
)

$ErrorActionPreference = 'Stop'
$SkillId = '253'
$SkillSlug = 'xnk-international-sales-contract'
$RepoUrl = 'https://github.com/vbc-official/xnk-international-sales-contract.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin pháp nhân 2 bên'; Detail = 'Tên đầy đủ, địa chỉ đăng ký, số đăng ký kinh doanh/Tax ID, người đại diện có thẩm quyền ký.' },
    @{ Field = 'Chi tiết hàng hóa & quy cách'; Detail = 'Tên hàng, mã HS dự kiến, tiêu chuẩn chất lượng, số lượng, dung sai (tolerance), quy cách đóng gói.' },
    @{ Field = 'Giá cả, tiền tệ & Incoterms'; Detail = 'Đơn giá, tổng trị giá (bằng số và bằng chữ), đồng tiền thanh toán, điều kiện Incoterms 2020.' },
    @{ Field = 'Thanh toán & giao hàng'; Detail = 'Phương thức thanh toán (T/T, L/C, D/P), tiến độ giao hàng, cảng xếp/dỡ, giao hàng từng phần hay chuyển tải.' }
)
$Checklist = @(
    'Bản dự thảo Sales Contract song ngữ (Anh - Việt) hoặc tiếng Anh chuẩn thương mại quốc tế.',
    'Bảng tóm tắt các điều khoản rủi ro cần đàm phán sửa đổi (nếu rà soát hợp đồng từ đối tác).',
    'Danh mục chứng từ giao hàng đính kèm hợp đồng.',
    'Checklist đối chiếu thông tin ngân hàng và thẩm quyền người ký.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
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
