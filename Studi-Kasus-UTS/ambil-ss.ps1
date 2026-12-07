Add-Type -AssemblyName System.Windows.Forms, System.Drawing

$out = "D:\Project\PAW_124140078\Studi-Kasus-UTS\screenshots\12-bukti-data-setelah-restart.png"

# Ambil judul window PowerShell terbaru yang masih terbuka
$shell = New-Object -ComObject WScript.Shell
Start-Sleep -Seconds 2

# Cari window powershell lewat proses
$procs = Get-Process | Where-Object { $_.MainWindowTitle -like "*bukti-restart*" -or $_.MainWindowTitle -like "*PowerShell*" }

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
"@

$target = $procs | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $target) { Write-Output "TIDAK ADA WINDOW"; exit 1 }

$h = $target.MainWindowHandle
[Win]::ShowWindow($h, 3) | Out-Null   # 3 = maximize
[Win]::SetForegroundWindow($h) | Out-Null
Start-Sleep -Seconds 2

$rect = New-Object Win+RECT
[Win]::GetWindowRect($h, [ref]$rect) | Out-Null
$w = $rect.Right - $rect.Left
$ht = $rect.Bottom - $rect.Top

$bmp = New-Object System.Drawing.Bitmap $w, $ht
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($rect.Left, $rect.Top, 0, 0, $bmp.Size)
$bmp.Save($out, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()

Write-Output "tersimpan: $out ($w x $ht)"
