param([string]$Root = 'F:\FATHER_POLYGON_WORKSPACE')
$ErrorActionPreference = 'Stop'
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Git not found' }
New-Item -ItemType Directory -Path $Root -Force | Out-Null
$repos = @(
 @{Name='mindforge-polygon-framework'; Branch='docs/polygon-idea-v0.1'; Files=@('agents/REGISTRY.json','DOCS/concept/CORE_TO_PRODUCT.md')},
 @{Name='FATHER-Engineering-Competency-Lab'; Branch='main'; Files=@('services/father-controller/config/agent_zoo.json','services/father-controller/father/core/agent_zoo.py','services/father-controller/config/contracts/agent_contract_v1.json')},
 @{Name='FATHER-Universal-AI-Engine'; Branch='main'; Files=@('README.md','agents/life_companion/agent.yaml')}
)
$rows = @()
foreach ($r in $repos) {
 $path = Join-Path $Root $r.Name
 $url = 'https://github.com/VictorKVS/' + $r.Name + '.git'
 $status = 'EXISTING_UNCHANGED'
 if (-not (Test-Path -LiteralPath $path)) {
  & git clone --branch $r.Branch --single-branch $url $path
  if ($LASTEXITCODE -ne 0) { $rows += @{repository=$r.Name;path=$path;status='CLONE_FAILED'}; continue }
  $status = 'CLONED'
 }
 if (-not (Test-Path -LiteralPath (Join-Path $path '.git'))) { $rows += @{repository=$r.Name;path=$path;status='EXISTING_NOT_GIT'}; continue }
 $remote = & git -C $path remote get-url origin
 if ($LASTEXITCODE -ne 0 -or $remote -notin @($url,('git@github.com:VictorKVS/'+$r.Name+'.git'),($url -replace '\.git$',''))) {
  $rows += @{repository=$r.Name;path=$path;status='ORIGIN_NOT_VERIFIED'}; continue
 }
 $sha = & git -C $path rev-parse HEAD
 $branch = & git -C $path branch --show-current
 $checks = foreach ($file in $r.Files) { @{path=$file;present=(Test-Path -LiteralPath (Join-Path $path $file) -PathType Leaf)} }
 $rows += @{repository=$r.Name;path=$path;status=$status;head=$sha;branch=$branch;files=@($checks);qualification='NOT_PERFORMED'}
}
$report = Join-Path $Root ('POLYGON_LOCAL_INVENTORY_'+(Get-Date -Format 'yyyyMMdd_HHmmss_fff')+'.json')
if (Test-Path -LiteralPath $report) { throw 'Report already exists' }
@{timestamp=(Get-Date -Format o);root=$Root;repositories=$rows} | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath $report -Encoding UTF8
Write-Host $report
Start-Process explorer.exe -ArgumentList ('/select,"'+$report+'"')
