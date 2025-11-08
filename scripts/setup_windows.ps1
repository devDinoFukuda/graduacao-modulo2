param(
    [string]$VirtualEnvPath = ".venv",
    [switch]$Force = $false
)

Write-Host "=== Configurando ambiente Python 3.12 no Windows ==="

$pythonLauncher = "py"
$pythonArgs = "-3.12"

try {
    $pythonVersion = & $pythonLauncher $pythonArgs -c "import platform; print(platform.python_version())"
    Write-Host "Python detectado: $pythonVersion"
} catch {
    Write-Error "Python 3.12 não encontrado. Instale a versão 3.12 e execute novamente." -ErrorAction Stop
}

if (Test-Path $VirtualEnvPath) {
    if ($Force) {
        Remove-Item -Recurse -Force $VirtualEnvPath
        Write-Host "Ambiente virtual existente removido." -ForegroundColor Yellow
    } else {
        Write-Host "Ambiente virtual já existe em $VirtualEnvPath. Utilizando configuração existente." -ForegroundColor Yellow
    }
}

& $pythonLauncher $pythonArgs -m venv $VirtualEnvPath

$venvPython = Join-Path $VirtualEnvPath "Scripts\python.exe"

if (!(Test-Path $venvPython)) {
    Write-Error "Falha ao criar ambiente virtual em $VirtualEnvPath" -ErrorAction Stop
}

& $venvPython -m ensurepip --upgrade
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -r requirements.txt
& $venvPython -m pip install -e .

Write-Host "Ambiente configurado com sucesso." -ForegroundColor Green
Write-Host "Ative o ambiente executando:`n`n    $VirtualEnvPath\Scripts\Activate.ps1`n" -ForegroundColor Cyan
Write-Host "Com o ambiente ativo você poderá rodar:" -ForegroundColor Cyan
Write-Host "    coverage run --branch -m unittest discover -s tests" -ForegroundColor Gray
Write-Host "    coverage report -m" -ForegroundColor Gray
Write-Host "    python -m industrial_automation.cli.app" -ForegroundColor Gray

