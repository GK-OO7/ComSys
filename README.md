# ComSys
Assignment in "Computer System " to investigate , explore and invoke curiosity.
# Computing Systems Investigation: Does workload size affect performance?

**Question:** How does the time to build and sort a list of random floats grow as the list grows from 100k to 10M elements?

**Device:** ASUS ROG Zephyrus G16 (Intel Core Ultra 9 185H, 16 GB LPDDR5), Windows 11. All runs were local, not cloud.

## How to run
1. Install Python 3 (my runs used the IDE's Python 3.14).
2. Run: `python workload_test.py`
3. The script prints one CSV-style row per size: build mean, sort mean, sort min and sort max, in seconds, over 5 repeats.

## My results (seconds)

**Run 1: usual apps open** (launched from the IDE; interpreter not confirmed)

| Size | Build mean | Sort mean | Sort min | Sort max |
|---|---|---|---|---|
| 100,000 | 0.0093 | 0.0247 | 0.0234 | 0.0255 |
| 1,000,000 | 0.1191 | 0.3381 | 0.3263 | 0.3471 |
| 10,000,000 | 1.2512 | 4.5769 | 4.3807 | 4.6904 |

**Run 2: heavy apps closed** (IDE Run button, Python 3.14)

| Size | Build mean | Sort mean | Sort min | Sort max |
|---|---|---|---|---|
| 100,000 | 0.0075 | 0.0224 | 0.0216 | 0.0240 |
| 1,000,000 | 0.1011 | 0.3175 | 0.3160 | 0.3209 |
| 10,000,000 | 1.0659 | 4.5275 | 4.2659 | 5.1771 |

## Limitations
- Only two runs, one machine.
- Memory use of the script itself was not measured.
- The cause of the extra growth beyond the n log n prediction was not tested.
