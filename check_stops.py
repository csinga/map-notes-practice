import json
from pathlib import Path

data = json.loads(Path("data/stops.geojson").read_text(encoding="utf-8"))
if data["type"] != "FeatureCollection" or not data["features"]:
    raise SystemExit("Expected a nonempty FeatureCollection")

for stop in data["features"]:
    point = stop["geometry"]
    if stop["type"] != "Feature" or point["type"] != "Point":
        raise SystemExit("Expected a point feature")
    lon, lat = point["coordinates"]
    if type(lon) not in (float, int) or type(lat) not in (float, int):
        raise SystemExit("Coordinates must be numbers")
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise SystemExit("Coordinates outside allowed range")

print(len(data["features"]), "stops passed")
