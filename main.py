import math,random,statistics
def price(s,k,r,sigma,t,n=20000,seed=42):
    rng=random.Random(seed); values=[math.exp(-r*t)*max(0,s*math.exp((r-sigma**2/2)*t+sigma*math.sqrt(t)*rng.gauss(0,1))-k) for _ in range(n)]
    return statistics.mean(values),statistics.stdev(values)/math.sqrt(n)
def demo():
    p,se=price(100,100,.05,.2,1); assert abs(p-10.45)<.5; print(f'Price {p:.3f}; standard error {se:.3f}')

if __name__ == "__main__":
    demo()
