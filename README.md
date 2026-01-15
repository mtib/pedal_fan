# Pedal Fan

## Controller

Install ESPHome

```sh
brew install esphome
```

Copy `secrets.example.yaml` to `secrets.yaml` and fill values.

Connect controller via USB and run

```sh
esphome run pedal_fan.yaml
```

## Monitor

Copy and fill out `.env.example` to `.env`

Set up .venv via

```sh
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
```

run

```sh
python3 set_fan.py <1|2> <speed:1–100>

# e.g.:
# fan 1 max speed
python3 set_fan.py 1 100
# fan 2 50%
python3 set_fan.py 2 50
# fan 2 off
python3 set_fan.py 2 0
```

or

```sh
# get current temperature, humidity and fan speeds
python3 get_stats.py
```

or

```sh
python3 monitor.py <1|2>

# e.g.:
# take control of fan 1: make sure .env is filled with display coordinates
python3 monitor.py 1
```

## Development

Do the above.

Freeze requirements:

```sh
pip freeze > requirements.txt
```