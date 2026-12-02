import time, random, statistics

random.seed(42)                      # same data each run -> fair comparison
SIZES = [100_000, 1_000_000, 10_000_000]
REPEATS = 5

def run(n):
    t0 = time.perf_counter()
    data = [random.random() for _ in range(n)] 
    t1 = time.perf_counter()
    data.sort()                                  
    t2 = time.perf_counter()
    return t1 - t0, t2 - t1

print("size, build_mean_s, sort_mean_s, sort_min_s, sort_max_s")
for n in SIZES:
    builds, sorts = [], []
    for _ in range(REPEATS):
        b, s = run(n)
        builds.append(b)
        sorts.append(s)
    print(f"{n}, {statistics.mean(builds):.4f}, {statistics.mean(sorts):.4f}, "
          f"{min(sorts):.4f}, {max(sorts):.4f}")

          