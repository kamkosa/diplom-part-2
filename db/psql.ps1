# Запуск psql без локальной установки — через Docker.
# Использование:
#   .\db\psql.ps1 <хост_стенда>                    — интерактивная сессия
#   .\db\psql.ps1 <хост_стенда> -File sql\01_задание_курьеры_в_доставке.sql

param(
    [Parameter(Mandatory = $true)][string]$Host_,
    [string]$File = ""
)

$user = "morty"
$pass = "smith"
$base = "scooter_rent"

if ($File) {
    $local = Join-Path (Split-Path -Parent $PSScriptRoot) $File
    docker run --rm -e PGPASSWORD=$pass -v "${local}:/q.sql:ro" postgres:16-alpine \
        psql -h $Host_ -U $user -d $base -f /q.sql
} else {
    docker run -it --rm -e PGPASSWORD=$pass postgres:16-alpine \
        psql -h $Host_ -U $user -d $base
}
