# iot-edge-device

Script Python per dispositivo edge IoT industriale. Pubblica telemetria 
reale (CPU, RAM, temperatura) via MQTT verso un broker centrale.

## Requisiti
```bash
pip3 install paho-mqtt psutil
```

## Configurazione

Modifica le variabili in cima a `device_simulator.py`:
```python
BROKER = "IP_DEL_TUO_SERVER"  # IP del Mac o server con Mosquitto
PORT = 1885
TOPIC = "fabbrica/raspberry/telemetria"
```

## Avvio
```bash
python3 device_simulator.py
```

Pubblica ogni 5 secondi:
```json
{"cpu": 0.6, "ram": 29.5, "temp": 50.4}
```

## Architettura
```
[Raspberry Pi / Dispositivo Edge]
        ↓ MQTT
    Mosquitto Broker (:1885)
        ↓
    Node-RED (routing)
        ↓
    ThingsBoard (dashboard)
```

## Hardware testato
- Raspberry Pi (dati CPU/RAM/temp reali)
- Qualsiasi Linux con Python 3

## Collegamento con iot-stack-demo
Avvia prima lo stack con iot-stack-demo, poi lancia questo script.
