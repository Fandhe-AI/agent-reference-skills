# Power and Thermal Management

Power supply requirements and thermal management of the DGX Spark. The thermal management guidance applies to the DGX Spark Founders Edition.

## Signature / Usage

Check what is limiting GPU clocks while the workload is running and the slowdown is occurring:

```
nvidia-smi -q -d PERFORMANCE
```

Read the GPU temperature once per second:

```
nvidia-smi --query-gpu=temperature.gpu --format=csv -l 1
```

Check GPU thermal headroom:

```
nvidia-smi -q -d TEMPERATURE
```

Identify the thermal sensors by their thermal zone device paths:

```
grep -H . /sys/class/thermal/thermal_zone*/device/path
```

Match the last component of each device path to the zone name in the Thermal Zones table. The `temp` file in that zone's directory holds thousandths of a degree Celsius. For example, when `thermal_zone0` is TSOC, read the SoC package temperature with:

```
cat /sys/class/thermal/thermal_zone0/temp
```

Read available fan speeds (RPM):

```
grep -H . /sys/class/hwmon/hwmon*/fan*_input
```

Sample GPU power draw and graphics clock speed once per second (press Ctrl+C to stop):

```
nvidia-smi --query-gpu=power.draw --format=csv -l 1
```

```
nvidia-smi --query-gpu=clocks.current.graphics --format=csv -l 1
```

## Options / Props

### Power Requirements

| Item | Value |
| --- | --- |
| Power Supply | 240W external power supply (included) |
| GB10 SOC TDP | 140W |
| Available for system components | 100W (ConnectX-7, Wi-Fi, SSD, USB-C) |
| Input Voltage | Standard AC power input |

### Thermal Zones

| Example Zone Index | Zone Name | Measurement |
| --- | --- | --- |
| 0 | TSOC | SoC package temperature |
| 1 | TS0E | Maximum E-core temperature (CPU cores 0–4) |
| 2 | TS0P | Maximum P-core temperature (CPU cores 5–9) |
| 3 | TS1E | Maximum E-core temperature (CPU cores 10–14) |
| 4 | TS1P | Maximum P-core temperature (CPU cores 15–19) |
| 5 | TGPU | Maximum GPU temperature |
| 6 | TUNC | Maximum uncore temperature |

## Notes

- Use of the provided 240W power supply is required for optimal performance. Using a different or lower-rated power supply may result in reduced system performance, failure to boot, or unexpected shutdowns.
- Temperatures depend on the workload, how long it runs, room temperature, and airflow. Internal sensor readings do not measure the temperature of the chassis.
- Operating conditions: keep the room temperature within the operating range in Environmental Requirements (ideal operating temperature 5°C to 30°C, 41°F to 86°F). Place the system horizontally on a flat, solid surface, keep the front and rear vents clear, avoid enclosed cabinets, and keep the vents free of dust.
- Under heavy workloads, the bottom of the system can become hotter than the top. Avoid touching the bottom during operation and let the system cool before moving it.
- The integrated cooling system adjusts fan speed automatically. Manual fan control is not supported. The system monitors each die separately and can reduce power and clock speeds to manage heat; if thermal throttling occurs, it reduces CPU and GPU clock speeds to lower SoC power. At the shutdown limit, the system powers down automatically.
- A lower clock speed alone does not indicate thermal throttling. Under Clock Event Reasons, look for SW Thermal Slowdown and HW Thermal Slowdown. An active thermal slowdown reason means thermal protection is reducing clock speeds; it does not by itself indicate a hardware fault. An inactive status after the GPU cools does not rule out earlier throttling. SW Power Cap is a separate condition.
- `GPU Current T.Limit Temp` is the signed margin, in degrees Celsius, to the GPU's maximum operating temperature; it decreases as the GPU warms. A reading of zero or less means the GPU may adjust its clocks in response to temperature. `GPU Max Operating T.Limit Temp Specification` reports the margin below which GPU software adjusts clocks. Earlier `nvidia-smi` versions use `GPU T.Limit Temp` and `GPU Max Operating T.Limit Temp` for these fields.
- If the fan speed command reports `No such file or directory` for the pattern, it found no fan-speed entries. This does not mean the fans have stopped.
- High temperatures (stay high after a workload ends, performance drops, or shutdown): check placement and airflow (after a shutdown, correct airflow problems and let the system cool completely before restarting); review temperatures, fan speeds, and GPU thermal slowdown; reduce system load by stopping only unnecessary processes (find them with `htop` or `nvidia-smi`) or by reducing batch size, CPU thread count, or concurrent requests, and let it cool completely before resuming; install available OS and firmware updates when the system is stable; if the issue persists, collect system logs and temperature and fan readings from idle, load, and cooldown, record room conditions, workload, and OS and firmware versions, and contact NVIDIA Support.
- Source: https://docs.nvidia.com/dgx/dgx-spark/hardware.html (retrieved 2026-12-23)

## Related

- [System Specifications](./system-specs.md)
- [Physical Specifications](./physical-specs.md)
