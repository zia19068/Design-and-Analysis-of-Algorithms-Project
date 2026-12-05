#
import time
from algorithms import closest_pair, brute_force, karatsuba


def read_file(path):
    
    lines = [l.strip() for l in open(path) if l.strip() and not l.startswith("#")]
    kind = lines[0]
    if kind == "POINTS":
        pts = []
        for l in lines[2:]:
            x, y = l.split()
            pts.append((int(x), int(y)))
        return kind, pts
    return kind, (int(lines[1]), int(lines[2]))


if __name__ == "__main__":
    out = []
    out.append("CLOSEST PAIR OF POINTS")
    out.append("%-15s %6s %12s %10s %10s %8s" % ("File", "n", "Min dist", "D&C (ms)", "Brute(ms)", "Correct"))
    for i in range(1, 11):
        _, pts = read_file("data/points_%d.txt" % i)
        t = time.perf_counter(); res = closest_pair(pts, []); t1 = (time.perf_counter() - t) * 1000
        t = time.perf_counter(); ref = brute_force(pts); t2 = (time.perf_counter() - t) * 1000
        ok = abs(res[0] - ref[0]) < 1e-9
        out.append("%-15s %6d %12.4f %10.3f %10.3f %8s" % ("points_%d.txt" % i, len(pts), res[0], t1, t2, ok))

    out.append("")
    out.append("INTEGER MULTIPLICATION (Karatsuba)")
    out.append("%-15s %7s %12s %12s %8s" % ("File", "Digits", "Karatsuba(ms)", "Built-in(ms)", "Correct"))
    for i in range(1, 11):
        _, (a, b) = read_file("data/numbers_%d.txt" % i)
        t = time.perf_counter(); res = karatsuba(a, b, []); t1 = (time.perf_counter() - t) * 1000
        t = time.perf_counter(); ref = a * b; t2 = (time.perf_counter() - t) * 1000
        out.append("%-15s %7d %12.3f %12.4f %8s" % ("numbers_%d.txt" % i, len(str(a)), t1, t2, res == ref))

    text = "\n".join(out)
    print(text)
    open("results.txt", "w").write(text + "\n")
