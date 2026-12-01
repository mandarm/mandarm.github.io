import time
import timeit

import numpy as np


class QueueInbuilt:
    def __init__(self):
        self.Q = [ ]

    def __repr__(self):
        return f"{self.Q}\n({self.rear} elements)"

    def enqueue(self, x):
        self.Q.append(x)

    def dequeue(self):
        if len(self.Q) == 0:
            return None
        return self.Q.pop(0)


class QueueAlt:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.Q = [ 0 for i in range(capacity) ]
        self.front = 0
        self.rear = 0
        self.length = 0

    def __repr__(self):
        if self.front <= self.rear :
            return f'{self.Q[self.front:self.rear]}\n({self.length} elements)'
        else:
            return f"""{self.Q[self.front:] + self.Q[:self.rear]}
({self.length} elements)"""

    def enqueue(self, x):
        if (self.rear + 1) % self.capacity == self.front : # full
            print("Queue is full")
        else:
            self.Q[self.rear] = x
            self.rear = (self.rear + 1) % self.capacity
            self.length += 1

    def dequeue(self):
        if self.front == self.rear : # empty
            # print("Queue is empty")
            return None
        else:
            x = self.Q[self.front]
            self.front = (self.front + 1) % self.capacity
            self.length -= 1
            return x

    def grow(self, new_capacity): # increase capacity
        pass


def time_inbuilt(Q):
    QI = QueueInbuilt()
    for x in Q:
        QI.enqueue(x)
        # print(QI)
    i = 0
    while x := QI.dequeue():
        assert(x == Q[i])
        i += 1

def time_alt(Q):
    QA = QueueAlt(len(Q)+1)
    for x in Q:
        QA.enqueue(x)
        # print(QA)
    i = 0
    while x := QA.dequeue():
        assert(x == Q[i])
        i += 1


if __name__ == '__main__':
    rng = np.random.default_rng()
    for N in [ 10, 100, 1000, 10000, 100000 ] :
        Q = rng.integers(-1e6, 1e6, size=(N,))
        ti = timeit.timeit(stmt="time_inbuilt(Q)", timer=time.process_time, 
                           number=100, globals=globals())
        ta = timeit.timeit(stmt="time_alt(Q)", timer=time.process_time, 
                           number=100, globals=globals())
        print(f"Inbuilt: {ti:.5f}\nAlt: {ta:.5f}")
