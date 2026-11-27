from src.py.bfs import bfs
from src.py.dfs import dfs
from src.py.has_cycle_undirected import has_cycle_undirected
from src.py.count_components import count_components
from src.py.shortest_path_bfs import shortest_path_bfs
from src.py.all_paths import all_paths
from src.py.degree import degree
from src.py.topo_sort import topo_sort

if __name__ == "__main__":
    print("Demo modul Graph")
    print("bfs:", callable(bfs))
    print("dfs:", callable(dfs))
    print("has_cycle_undirected:", callable(has_cycle_undirected))
