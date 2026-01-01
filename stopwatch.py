import time

input("press ENTER to start stopwatch")
start = time.time()

input("press ENTER to stop")
stop = time.time()

elapsed_time = stop - start

print(f"elapsed time: {elapsed_time:.2f} seconds")
