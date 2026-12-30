$base = (Get-Location).Path
$saida = "saida.txt"

$blacklist = @(
  "app\static\imgs",
  "app\static\icons",
  "app\static\fonts",
  "app\static\css\vendor",
  ".git",
  "__pycache__",
  "node_modules",
  ".venv",
  "venv",
  $saida
)

$extensoes = @(".py", ".html", ".css", ".js", ".ts", ".json", ".md", ".txt", ".toml")
"" | Set-Content -Path $saida -Encoding utf8

Get-ChildItem -Path $base -Recurse -File | ForEach-Object {
  $rel = $_.FullName.Substring($base.Length).TrimStart('\')

  $bloqueado = $false
  foreach ($item in $blacklist) {
    $alvo = $item.TrimEnd('\')
    if ($rel -eq $alvo -or $rel.StartsWith("$alvo\")) {
      $bloqueado = $true
      break
    }
  }

  if (-not $bloqueado -and ($extensoes -contains $_.Extension.ToLower())) {
    "[$rel]" | Add-Content -Path $saida -Encoding utf8
    Get-Content -Path $_.FullName -Raw -Encoding utf8 | Add-Content -Path $saida -Encoding utf8
    "" | Add-Content -Path $saida -Encoding utf8
  }
}