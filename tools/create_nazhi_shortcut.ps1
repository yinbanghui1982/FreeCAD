$ErrorActionPreference = "Stop"

$exe = "D:\gongyeruanjian\freecad101\freecad_gitee\FreeCAD_Build\bin\FreeCAD.exe"
$icon = "D:\gongyeruanjian\freecad101\freecad_gitee\freecad-main\src\Main\icon.ico"
$desktop = [Environment]::GetFolderPath("Desktop")
$shortcutPath = Join-Path $desktop "纳智工软.lnk"

if (-not (Test-Path $exe)) {
    throw "FreeCAD.exe not found: $exe"
}
if (-not (Test-Path $icon)) {
    throw "icon.ico not found: $icon"
}

$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)
$shortcut.TargetPath = $exe
$shortcut.WorkingDirectory = Split-Path $exe -Parent
$shortcut.Description = "Nazhi Industrial Software"
$shortcut.IconLocation = ($icon + ",0")
$shortcut.Save()

Write-Host "Created shortcut: $shortcutPath"
