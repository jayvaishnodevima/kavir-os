# Read-only compatibility report. No disk writes, serial numbers or identifiers.
$ErrorActionPreference = 'Stop'
$kavirComputer = Get-CimInstance Win32_ComputerSystem
$kavirProcessor = @(Get-CimInstance Win32_Processor)
$kavirVideo = @(Get-CimInstance Win32_VideoController)
$kavirArchitectureNames = @{ 0 = 'x86'; 5 = 'ARM'; 9 = 'x86_64'; 12 = 'ARM64' }
$kavirUsb = @()
try {
    $kavirUsb = @(Get-Disk | Where-Object BusType -eq 'USB' | ForEach-Object {
        [ordered]@{ Model = $_.FriendlyName; CapacityGiB = [math]::Round($_.Size / 1GB, 1) }
    })
} catch { }
[ordered]@{
    Manufacturer = $kavirComputer.Manufacturer
    Model = $kavirComputer.Model
    MemoryGiB = [math]::Round($kavirComputer.TotalPhysicalMemory / 1GB, 1)
    Processors = @($kavirProcessor | ForEach-Object {
        [ordered]@{ Name = $_.Name; Architecture = $kavirArchitectureNames[[int]$_.Architecture] }
    })
    Graphics = @($kavirVideo | ForEach-Object { $_.Name })
    UsbDrives = $kavirUsb
    PhysicalKavirBootTest = 'NOT TESTED'
} | ConvertTo-Json -Depth 5
