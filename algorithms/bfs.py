from collections import deque
from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult


class BFS(BaseSearch):
    """Busca em Largura (Breadth-First Search).

    Explora os estados nível a nível, garantindo encontrar
    a solução de menor custo (caminho mais curto).
    """

    def search(self, initial: State) -> SearchResult:
        if initial.is_goal:
            return SearchResult(
                solution=initial,
                nodes_expanded=0,
                nodes_generated=1,
                max_frontier_size=1,
                depth=0,
            )

        fronteira: deque[State] = deque([initial])
        visitados = {initial.tiles}
        nos_expandidos = 0
        nos_gerados = 1
        tamanho_max_fronteira = 1

        while fronteira:
            tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira))
            no_atual = fronteira.popleft()
            nos_expandidos += 1

            for filho in no_atual.neighbors():
                if filho.tiles not in visitados:
                    nos_gerados += 1
                    visitados.add(filho.tiles)
                    if filho.is_goal:
                        tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira) + 1)
                        return SearchResult(
                            solution=filho,
                            nodes_expanded=nos_expandidos,
                            nodes_generated=nos_gerados,
                            max_frontier_size=tamanho_max_fronteira,
                            depth=filho.cost,
                        )
                    fronteira.append(filho)

        return SearchResult(
            solution=None,
            nodes_expanded=nos_expandidos,
            nodes_generated=nos_gerados,
            max_frontier_size=tamanho_max_fronteira,
        )
