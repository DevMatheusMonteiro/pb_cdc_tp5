from typing import Callable
from collections import defaultdict
import heapq

class Graph:
    def __init__(self, directed: bool = True):
        self.__directed: bool = directed
        self.__adj: defaultdict[list[tuple[object, float]]] = defaultdict(list)
        self.__nodes: set[object] = set()
        self.__edges: list[tuple[object, object, float]] = []

    def add_node(self, node: object):
        self.__nodes.add(node)
        _ = self.__adj[node]

    def add_edge(self, u: object, v: object, weight: float = 1):
        self.add_node(u)
        self.add_node(v)
        self.__edges.append((u, v, weight))
        self.__adj[u].append((v, weight))
        if not self.__directed:
            self.__adj[v].append((u, weight))

    @property
    def nodes(self) -> set:
        return self.__nodes

    @property
    def edges(self) -> list[tuple[object, object, float]]:
        return self.__edges

    def adj(self, node: object) -> list[tuple[object, float]]:
        return self.__adj[node]

    def __contains__(self, node: object) -> bool:
        return node in self.__nodes

    def __len__(self) -> int:
        return len(self.__nodes)

    def __iter__(self):
        return iter(self.__nodes)

    def __repr__(self) -> str:
        _type = "Directed" if self.__directed else "Undirected"
        return f"Graph(directed={_type}, nodes={len(self.__nodes)}, edges={len(self.__edges)})"

class Wrapper:
    def __init__(self, value: object, comparator: Callable[[object, object], bool]):
        self.value = value
        self.compare = comparator

    def __lt__(self, other: object) -> bool:
        if isinstance(other, Wrapper):
            return self.compare(self.value, other.value)
        return NotImplemented

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Wrapper):
            return self.value == other.value
        return False

class Heap:
    def __init__(self, mode: str = "min"):
        if mode not in ("min", "max"):
            raise ValueError("mode must be 'min' or 'max'")
        self.mode: str = mode
        self.__data: list[tuple[float, object]] = []
        self.__comparator: Callable[[object, object], bool] = (
            (lambda x, y: x < y)
            if mode == "min"
            else (lambda x, y: x > y)
        )

    def push(self, value: object):
        heapq.heappush(self.__data, (Wrapper(value, self.__comparator)))

    def pop(self) -> object:
        if not self.__data:
            raise IndexError("pop from empty heap")
        return heapq.heappop(self.__data).value

    def __len__(self) -> int:
        return len(self.__data)

    def __bool__(self) -> bool:
        return bool(self.__data)

    def __repr__(self) -> str:
        return f"Heap(mode={self.mode}, size={len(self.__data)})"
