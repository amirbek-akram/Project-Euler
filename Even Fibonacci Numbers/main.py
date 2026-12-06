import time

start_time = time.perf_counter()

previous = 2
current = 8
total = current+previous

while 4*current+previous <= 4_000_000:
    current = (4*current) + previous
    previous = (current - previous)//4
    total += current
    print(current)


print("Total: ", total)

end_time = time.perf_counter()

print(f"Execution time: {end_time - start_time:.8f} seconds")