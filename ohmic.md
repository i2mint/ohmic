> built 2026-12-24 05:56 UTC from c1d8ab4 (master) · ohmic 0.1.2. Details: build_info.json

# index.html.md

# ohmic

Python tools for Electric Power Quality

To install:	`pip install ohmic`


# api.html.md

# API reference

| [`ohmic`](_autosummary/ohmic.html.md#module-ohmic)   | Tools for Electrical Power Quality Analysis.   |
|-----------------------------------------------------------------------|------------------------------------------------|


# _autosummary/ohmic.html.md

# ohmic

Tools for Electrical Power Quality Analysis.

```pycon
>>> wf = range(-10, 20)
>>> stats = power_quality_stats(wf)
>>> stats['total_power']
135
>>> float(stats['mean_power'])
4.5
```

### Functions

| [`power_quality_stats`](_autosummary/ohmic.html.md#ohmic.power_quality_stats)(wf)   | Compute power quality statistics from a waveform.   |
|----------------------------------------------------------------------------|-----------------------------------------------------|

### ohmic.power_quality_stats(wf)

Compute power quality statistics from a waveform.

### Modules

| [`metrics`](_autosummary/ohmic.metrics.html.md#module-ohmic.metrics)   | Metrics of electric power quality.   |
|---------------------------------------------------------------------------------|--------------------------------------|


# _autosummary/ohmic.metrics.html.md

# ohmic.metrics

Metrics of electric power quality.

Example usage:

```pycon
>>> voltage = 230 # in Volts
>>> current = 10 # in Amperes
>>> power_factor_angle = cmath.acos(0.8) # in Radians
>>> voltage_harmonics = [230, 3, 5]
>>> current_harmonics = [10, 0.5, 0.8]
>>> positive_seq_voltage = 230
>>> negative_seq_voltage = 5
>>> positive_seq_current = 10
>>> negative_seq_current = 1
>>> voltage_changes = [2, 1, 3, -2, 1]
```

```pycon
>>> tp = true_power(voltage, current)
>>> ap = apparent_power(voltage, current)
>>> rp = reactive_power(voltage, current, power_factor_angle)
>>> pf = power_factor(tp, ap)
>>> v_thd = voltage_thd(voltage_harmonics)
>>> c_thd = current_thd(current_harmonics)
>>> vuf = voltage_unbalance_factor(positive_seq_voltage, negative_seq_voltage)
>>> iuf = current_unbalance_factor(positive_seq_current, negative_seq_current)
>>> pst = flicker_pst(voltage_changes)
```

```pycon
>>> print("True Power: {}W".format(tp))
True Power: 2300W
>>> print("Apparent Power: {}VA".format(ap))
Apparent Power: 2300VA
>>> print("Reactive Power: {}VAR".format(rp))
Reactive Power: 1379.9999999999998VAR
>>> print("Power Factor: {}".format(pf))
Power Factor: 1.0
>>> print("Voltage THD: {}".format(v_thd))
Voltage THD: 0.02535196476019696
>>> print("Current THD: {}".format(c_thd))
Current THD: 0.09433981132056604
>>> print("Voltage Unbalance Factor: {}%".format(vuf))
Voltage Unbalance Factor: 2.1739130434782608%
>>> print("Current Unbalance Factor: {}%".format(iuf))
Current Unbalance Factor: 10.0%
>>> print("Flicker (Pst): {}".format(pst))
Flicker (Pst): 1.378404875209022
```

With plain numbers, the true power is the one of a current in phase with the voltage. To
include the phase angle, give the voltage and the current as complex numbers (phasors):

```pycon
>>> lagging_current = cmath.rect(current, -power_factor_angle.real)
>>> tp = true_power(voltage, lagging_current)
>>> print(f"True Power: {tp:.1f}W")
True Power: 1840.0W
>>> print(f"Power Factor: {power_factor(tp, apparent_power(voltage, lagging_current)):.2f}")
Power Factor: 0.80
```

### Functions

| `apparent_power`(voltage, current)                                                           |                                                                                |
|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| `current_thd`(current_harmonics)                                                             |                                                                                |
| `current_unbalance_factor`(...)                                                              |                                                                                |
| [`flicker_pst`](_autosummary/ohmic.metrics.html.md#ohmic.metrics.flicker_pst)(voltage_changes[, time_period]) | Square root of the sum of the squared voltage changes over the time period.    |
| `power_factor`(true_power, apparent_power)                                                   |                                                                                |
| [`reactive_power`](_autosummary/ohmic.metrics.html.md#ohmic.metrics.reactive_power)(voltage, current, ...)       | Magnitude of voltage, times magnitude of current, times the sine of the angle. |
| [`true_power`](_autosummary/ohmic.metrics.html.md#ohmic.metrics.true_power)(voltage, current)                | The real part of voltage times the conjugate of current.                       |
| `voltage_thd`(voltage_harmonics)                                                             |                                                                                |
| `voltage_unbalance_factor`(...)                                                              |                                                                                |

### ohmic.metrics.flicker_pst(voltage_changes, time_period=10)

Square root of the sum of the squared voltage changes over the time period.

A rough figure to compare series of changes with each other. Despite the name of the
function, it is not the short-term flicker severity (Pst) of IEC 61000-4-15, which
comes from a model of lamp, eye and brain, and from the statistics of its output.

* **Parameters:**
  * **voltage_changes** – The changes in voltage
  * **time_period** – Their period, in minutes (generally 10)

### ohmic.metrics.reactive_power(voltage, current, power_factor_angle)

Magnitude of voltage, times magnitude of current, times the sine of the angle.

The angle can be a complex number without an imaginary part, as cmath.acos gives.

### ohmic.metrics.true_power(voltage, current)

The real part of voltage times the conjugate of current.

For complex numbers (phasors), it includes the angle between them. For real numbers
(in phase), it is their product.


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-24 05:56 UTC** from commit c1d8ab4 on branch master, for **ohmic 0.1.2** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.2) is behind the latest release on PyPI (0.1.3): `pip install ohmic` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | c1d8ab4af2b3f600bec2dabd35b71486a0402218 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ohmic          |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ohmic                                                                  |
| Run          | 51521765610                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | c1d8ab4af2b3f600bec2dabd35b71486a0402218 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #93342c                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.3, newer than the documented version (0.1.2).

## Reproduce

```bash
git clone https://github.com/i2mint/ohmic && cd ohmic
git checkout c1d8ab4af2b3f600bec2dabd35b71486a0402218
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


