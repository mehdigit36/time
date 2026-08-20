import datetime
import time
def speedte(fun) :
    def tradd():
        start= time.time()
        fun()
        end = time.time()
        print(f"function running time is :{end - start}")
    return tradd
@speedte
def bigloop():
    for number in range(1,1000):
        print(number)
bigloop()
