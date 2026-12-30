# DroneLab Propeller RPM Estimator

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Estimate propeller RPM, tip speed, pitch speed and motor KV matching for drone builds.

## Features

- RPM from motor KV, voltage and throttle with load factor
- Tip speed and Mach number check for noise/efficiency
- Pitch speed (theoretical top speed) from prop pitch
- Static thrust estimate from prop diameter and RPM
- KV selection table for 3S-6S battery setups

## How to run

```bash
python3 dronelab_propeller_rpm_estimator.py
```

No external dependencies — Python 3 standard library only. The script runs a built-in demo and prints its results.

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
