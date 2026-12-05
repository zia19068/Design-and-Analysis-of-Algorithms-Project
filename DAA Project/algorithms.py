import math



def distance(p, q):
    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def brute_force(points):
    
    best = (float("inf"), None, None)
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = distance(points[i], points[j])
            if d < best[0]:
                best = (d, points[i], points[j])
    return best


def closest_pair(points, steps):
    pts = sorted(points)             
    return _closest(pts, steps)


def _closest(pts, steps):
    n = len(pts)
    
    if n <= 3:
        best = brute_force(pts)
        steps.append(("base", pts, best))
        return best

    
    mid = n // 2
    mid_x = pts[mid][0]
    steps.append(("split", mid_x, n))

    
    left_best = _closest(pts[:mid], steps)
    right_best = _closest(pts[mid:], steps)
    best = left_best if left_best[0] <= right_best[0] else right_best

    
    strip = [p for p in pts if abs(p[0] - mid_x) < best[0]]
    strip.sort(key=lambda p: p[1])    
    for i in range(len(strip)):
        j = i + 1
        while j < len(strip) and strip[j][1] - strip[i][1] < best[0]:
            d = distance(strip[i], strip[j])
            if d < best[0]:
                best = (d, strip[i], strip[j])
            j += 1
    steps.append(("merge", mid_x, best, len(strip)))
    return best



def karatsuba(x, y, steps, depth=0):
   
    if x < 10 or y < 10:
        return x * y

    n = max(len(str(x)), len(str(y)))
    m = n // 2
    p = 10 ** m

    a, b = divmod(x, p)
    c, d = divmod(y, p)
    steps.append((depth, "Split %d-digit numbers at %d digits" % (n, m)))

   
    ac = karatsuba(a, c, steps, depth + 1)
    bd = karatsuba(b, d, steps, depth + 1)
    abcd = karatsuba(a + b, c + d, steps, depth + 1)

   
    middle = abcd - ac - bd
    result = ac * p * p + middle * p + bd
    steps.append((depth, "Combine %d-digit sub results" % n))
    return result
