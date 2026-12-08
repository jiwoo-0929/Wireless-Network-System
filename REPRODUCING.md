# Wi-Fi hazard sharing for smart factory robots
Group 5, Wireless Networks, Fall 2026. Reproduce Figs. 9–13 and their source data with Python 3 and Matplotlib.
```sh
python -m pip install -r requirements.txt
python reproduce.py
```
Each file in results/ has the same stem as its CSV. The five sweeps vary fleet size, robot–AP distance, status payload size, travel speed and handoff margin. CSV column names include units. All outputs are model predictions. The link budget uses the course convention 32.44 for km and MHz. Payload calculations include IPv4 fragmentation, OFDM symbol rounding and mean initial backoff. The position sweep assumes symmetric AP powers and attenuation.
