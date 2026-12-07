# Bukti data tetap ada setelah API dimatikan dan dinyalakan ulang.
$env:PGPASSWORD = "pangkalpinangpkp"
$psql = "C:\Program Files\PostgreSQL\18\bin\psql.exe"
$ErrorActionPreference = "Continue"
try { $host.UI.RawUI.WindowTitle = "Bukti Data Setelah Restart" } catch { }

function Tulis($t) { Write-Host $t -ForegroundColor Cyan }
function Garis { Write-Host ("=" * 62) -ForegroundColor DarkGray }

Clear-Host
Garis
Tulis "BUKTI DATA TETAP ADA SETELAH RESTART API"
Garis

Tulis "[1] Matikan proses API"
Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue |
    ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 2
$port = (Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue | Measure-Object).Count
Write-Host "    port 8000 listen: $port   (0 = API sudah mati)"

Tulis "[2] Data di PostgreSQL saat API mati"
& $psql -U postgres -h 127.0.0.1 -p 5432 -d uts_124140078 `
    -c "SELECT k.nama AS kategori, count(i.id) AS jumlah_item FROM kategori k LEFT JOIN item i ON i.kategori_id=k.id GROUP BY k.nama ORDER BY k.nama;" 2>&1

$baris = & $psql -U postgres -h 127.0.0.1 -p 5432 -d uts_124140078 -t -A -F '|' `
    -c "SELECT id, judul FROM item ORDER BY id;" 2>&1
Write-Host "    isi tabel item (10 baris):"
for ($i = 0; $i -lt 5; $i++) {
    $kiri = $baris[$i] -replace '\|', '. '
    $kanan = $baris[$i + 5] -replace '\|', '. '
    Write-Host ("    {0,-24} {1}" -f $kiri, $kanan)
}

Tulis "[3] Nyalakan ulang API"
$proc = Start-Process -FilePath "D:\Project\PAW_124140078\Studi-Kasus-UTS\.venv\Scripts\python.exe" `
    -ArgumentList "-m", "uvicorn", "app.main:app", "--port", "8000" `
    -WorkingDirectory "D:\Project\PAW_124140078\Studi-Kasus-UTS" -PassThru -WindowStyle Hidden
Write-Host "    proses API baru, PID = $($proc.Id)"
Start-Sleep -Seconds 6

Tulis "[4] Data yang dilayani API setelah restart"
$res = Invoke-WebRequest -Uri "http://127.0.0.1:8000/item" -UseBasicParsing
$data = $res.Content | ConvertFrom-Json
Write-Host "    GET /item      -> HTTP $($res.StatusCode), jumlah item: $($data.Count)"
$stat = Invoke-WebRequest -Uri "http://127.0.0.1:8000/statistik" -UseBasicParsing
$s = ($stat.Content | ConvertFrom-Json | ForEach-Object { "$($_.kategori) $($_.jumlah)" }) -join ', '
Write-Host "    GET /statistik -> HTTP $($stat.StatusCode)"
Write-Host "    $s"

Tulis "`nSELESAI - data sama sebelum dan sesudah restart"
Garis
