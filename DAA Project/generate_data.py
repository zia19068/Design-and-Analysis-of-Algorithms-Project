
import os
import random

POINT_SIZES = [110, 150, 200, 250, 300, 350, 400, 450, 500, 600]
DIGIT_SIZES = [110, 150, 200, 300, 400, 500, 600, 700, 850, 1000]
COORD_MAX = 10000

os.makedirs("data", exist_ok=True)
summary = []

for i in range(10):
    
    seed = 1000 + i
    random.seed(seed)
    n = POINT_SIZES[i]
    with open("data/points_%d.txt" % (i + 1), "w") as f:
        f.write("POINTS\n")
        f.write("# n=%d seed=%d coordinates in 0..%d\n" % (n, seed, COORD_MAX))
        f.write("%d\n" % n)
        for _ in range(n):
            f.write("%d %d\n" % (random.randint(0, COORD_MAX), random.randint(0, COORD_MAX)))
    summary.append("points_%d.txt  n=%d points  seed=%d  range=0..%d" % (i + 1, n, seed, COORD_MAX))


    seed = 2000 + i
    random.seed(seed)
    digits = DIGIT_SIZES[i]
    a = random.randint(10 ** (digits - 1), 10 ** digits - 1)
    b = random.randint(10 ** (digits - 1), 10 ** digits - 1)
    with open("data/numbers_%d.txt" % (i + 1), "w") as f:
        f.write("MULTIPLY\n")
        f.write("# digits=%d seed=%d\n" % (digits, seed))
        f.write("%d\n%d\n" % (a, b))
    summary.append("numbers_%d.txt  %d-digit x %d-digit  seed=%d" % (i + 1, digits, digits, seed))

with open("data/dataset_summary.txt", "w") as f:
    f.write("\n".join(summary) + "\n")
print("Created 20 files in ./data")
