"""Script de demonstração — útil para depurar manualmente."""

from puzzle.state import State
from algorithms.bfs import BFS
from algorithms.dfs import DFS
from algorithms.a_star import AStar


def exibir_resultado(nome: str, resultado):
    print(f"\n{'='*40}")
    print(f"Algoritmo : {nome}")
    if resultado.found:
        print(f"Solução   : {' → '.join(resultado.actions)}")
        print(f"Custo     : {resultado.path_cost}")
        print(f"Profund.  : {resultado.depth}")
    else:
        print("Solução   : NÃO ENCONTRADA")
    print(f"Expandidos: {resultado.nodes_expanded}")
    print(f"Gerados   : {resultado.nodes_generated}")
    print(f"Fronteira : {resultado.max_frontier_size} (máx)")


if __name__ == "__main__":
    # Estado objetivo: (0, 1, 2, 3, 4, 5, 6, 7, 8) — espaço vazio no canto superior esquerdo
    inicial = State((3, 1, 2, 4, 0, 5, 6, 7, 8))

    print("Estado inicial:")
    print(inicial)

    exibir_resultado("BFS",  BFS().search(inicial))
    exibir_resultado("DFS",  DFS().search(inicial))
    exibir_resultado("A*",   AStar().search(inicial))
