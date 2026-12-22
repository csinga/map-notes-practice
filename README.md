# Map Notes · Git and GitHub practice

Learn a branch, commit and review cycle by changing one point on a map. Open [the GeoJSON](data/stops.geojson) to preview two fictional stops. Read the [source note](docs/source.md).

## Exercise

Fork the repository if you want to publish your practice branch. From a local clone, run the following commands with Git and Python 3.

```sh
git switch -c add-library-stop
python check_stops.py
python -m unittest -v
```

Start with two valid stops. Edit `data/stops.geojson` to add this object as a third feature. Remember the comma between features.

```json
{"type":"Feature","properties":{"name":"Library"},"geometry":{"type":"Point","coordinates":[-75.48,40.61]}}
```

Run the checks again. The script should report three stops. Try a latitude of 140.61 and inspect the error. Restore the valid coordinate before committing.

```sh
python check_stops.py
python -m unittest -v
git diff
git add data/stops.geojson
git commit -m "Add a fictional library stop"
git log -1 --stat
```

If your remote is your own fork, push the branch with `git push -u origin add-library-stop`. Review the diff in a pull request against your own fork. Explain the coordinate order and describe the failed test in your review.

The checker validates point structure and coordinate ranges. It cannot determine whether a location is real. Keep private locations out of the exercise.

Author · Cedric Singa
