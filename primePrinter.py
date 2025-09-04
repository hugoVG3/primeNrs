import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def main():
    output_file = 'primes.txt'
    n = 2  # Start from the first prime number

    try:
        with open(output_file, 'a') as f:
            while True:
                if is_prime(n):
                    print(n)
                    f.write(f"{n}\n")
                    f.flush()  # Ensure it writes to disk immediately
                n += 1
    except KeyboardInterrupt:
        print("\nStopped by user. All primes saved in 'primes.txt'.")

if __name__ == "__main__":
    main()
