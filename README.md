# Edge Latency

Find which pipeline stage dominates a frame using CSV traces from edge inference runs.

## Run

Python 3.10+ with the standard library. The included trace is synthetic.

```bash
python3 latency.py example.csv
python3 -m unittest
```

Supply one row per frame with nonnegative finite values in **preprocess_ms**, **inference_ms** and **postprocess_ms**. Extra columns are ignored. Split runs before analysis if you need separate distributions.

## Reading the report

The tool sums stages within each frame, then computes the median and nearest-rank p95 across frames. In the example the frame sums are 8, 11 and 10 ms, giving a median of 10 ms and a p95 of 11 ms.

Overlapping stages, I/O and queueing can make measured wall time differ from the sum. Compare device runs only with matched inputs, runtime settings and warm-up rules.

## Two INT8 captures

Each capture contains 538 frames. Cells show median / p95 in milliseconds. The last column uses a per-frame sum before calculating percentiles.

| Capture | Preprocessing | Inference | Postprocessing | Stage sum |
| --- | ---: | ---: | ---: | ---: |
| QCS6490 | 36.238 / 41.218 | 5.516 / 6.201 | 3.013 / 3.493 | 44.685 / 50.175 |
| RK3588S | 9.588 / 18.173 | 28.685 / 38.068 | 11.224 / 14.580 | 50.086 / 68.324 |

The largest median stage differs between the two traces. For a follow-up, time image conversion and resizing separately on QCS6490 and separate runtime submission from completion on RK3588S. Input equivalence, warm-up and synchronization were not recorded here. These captures do not support a device ranking. Only aggregate measurements are included.

## Check the sample output

Running the analyzer on the three synthetic frames in `example.csv` produces the following report. With only three frames, the nearest-rank p95 is the largest observation in each column.

~~~csv
stage,frames,median_ms,p95_ms
preprocess_ms,3,2.000,3.000
inference_ms,3,6.000,7.000
postprocess_ms,3,1.000,2.000
stage_sum_ms,3,10.000,11.000
~~~
