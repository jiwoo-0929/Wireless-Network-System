# Wi-Fi Hazard Sharing for Smart Factory Robots (Group 5)

Computational material for the Wireless Networks Integrated Team Project, Fall 2026, Hanyang University.

## Files

| File | Contents |
|---|---|
| `code.py` | 802.11 OFDM exchange time, packet framing and fragmentation, fleet airtime on routes R1 and R2, payload sweep crossings, link budget, boundary-crossing rate, handoff positions. Running it prints the values used in the report. |
| `figs.py` | Generates Figs. 10–14 of the final report (fleet size, distance, status payload, robot speed, handoff margin sweeps). |
| `results/` | PNG outputs of `figs.py`. |

## How to run

```
pip install numpy matplotlib
python code.py     # prints the operating-point numbers
python figs.py      # writes results/*.png and results/*.csv
```

Python 3.10 or later. All parameters are the base values in Table 3 of the report (10 robots, 1,000 B status reports, 20 MHz at 5 GHz, 6 Mb/s fallback, 18/36 Mb/s relay, 5 km/h, 3 dB handoff margin).
