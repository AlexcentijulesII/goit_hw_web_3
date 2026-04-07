from multiprocessing import Pool, cpu_count

def find_factors(number):
    factors = []
    for i in range(1, number + 1):
        if number % i == 0:
            factors.append(i)
    return factors

def factorize(*nuumbers):
    with Pool(cpu_count()) as pool:
        result = pool.map(find_factors, nuumbers)
    return result

if __name__ == '__main__':
    a, b, c, d = factorize(142, 6423, 84345, 199965)
    print(a)
    print(b)
    print(c)
    print(d)