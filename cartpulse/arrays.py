"""CartPulse order buffers: a dynamic array built from scratch, and two order queues."""
from collections import deque


class DynamicArray:
    """Fixed block of slots that doubles when full. `copies` counts elements moved by growth."""

    def __init__(self, grow=lambda capacity: capacity * 2):
        self._grow, self._slots, self.size, self.copies = grow, [None], 0, 0

    @property
    def capacity(self) -> int:
        return len(self._slots)

    def append(self, value) -> None:
        if self.size == self.capacity:
            bigger = [None] * self._grow(self.capacity)
            bigger[: self.size] = self._slots
            self.copies += self.size
            self._slots = bigger
        self._slots[self.size] = value
        self.size += 1

    def __getitem__(self, index: int):
        if not 0 <= index < self.size:
            raise IndexError(index)
        return self._slots[index]


def copies_for(appends: int, grow) -> int:
    array = DynamicArray(grow)
    for i in range(appends):
        array.append(i)
    return array.copies


def drain_list(orders: int) -> int:
    queue, total = list(range(orders)), 0
    while queue:
        total += queue.pop(0)  # shifts every remaining element: O(n) each
    return total


def drain_deque(orders: int) -> int:
    queue, total = deque(range(orders)), 0
    while queue:
        total += queue.popleft()  # O(1)
    return total
