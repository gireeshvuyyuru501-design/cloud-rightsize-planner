# Cloud capacity planner

Estimate monthly cost using synthetic hourly prices, observed peak CPU demand and a safety margin. No cloud resources are changed.

![Dashboard with sample results](screenshot.png)

## Tools

Python 3.11+, Python · Capacity planning, HTML, CSS and vanilla JavaScript. The included data is synthetic.


## Run locally

From this project directory with an activated virtual environment

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Visit http://127.0.0.1:8000 and edit the JSON input. Select **Run analysis** to recompute the results, or **Reset** to restore the example. Download the result as JSON.

## Docker

```sh
docker build -t cloud-rightsize-planner .
docker run --rm -p 127.0.0.1:8000:8000 cloud-rightsize-planner
```

## Reproduce the experiment

The browser posts JSON to `/run`. The local HTTP handler delegates to `engine.run` and returns a summary, measurements and evidence. Each request runs independently. Use synthetic inputs only. This is a local prototype without authentication.

Try changing the sample as in the second unit test

```python
data['peak_cores']=10
```

The expected condition is `result['summary']=='No instance fits'`. Inspect the results alongside the implementation in [engine.py](engine.py).

## License

[MIT](LICENSE)
