# storage-capacity-forecaster

Created and owned by Shoukhin.

Estimate storage exhaustion from timestamped capacity samples using a least-squares growth model.

## Usage (Python 3.10+)

```sh
python tool.py capacity.json
python -m unittest -v
```

Example JSON input:

```json
{
  "capacity_bytes": 1000000,
  "samples": [
    {
      "at": 0,
      "used_bytes": 400000
    },
    {
      "at": 86400,
      "used_bytes": 410000
    },
    {
      "at": 172800,
      "used_bytes": 420000
    }
  ]
}
```

Times are strictly increasing integer seconds on a common clock, from 0 through 10^12. Bytes are nonnegative integer counts up to 2^63-1. The trend is estimated by ordinary least squares; remaining time is extrapolated from the actual latest observed usage, not the fitted line. A nonpositive trend gives no exhaustion estimate unless capacity is already reached. Forecasts assume constant capacity and trend, are not statistical confidence bounds, and are unsuitable for predicting sudden usage spikes or changes to retention policy. Use synthetic samples for public demonstrations.

## License
MIT. See LICENSE.
