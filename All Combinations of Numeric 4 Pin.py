from string  import digits
import time

start = time.perf_counter()
for i in digits:
    for j in digits:
        for k in digits:
            for l in digits:
                print(i,j,k,l)

end = time.perf_counter()
print("Time Taken: ", end-start)
