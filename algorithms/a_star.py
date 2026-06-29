import heapq
import itertools
from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult
from puzzle.state import GOAL_STATE


class AStar(BaseSearch):
    """Busca A* com heurística de peças fora do lugar (misplaced tiles).

    Conta quantas peças (exceto o espaço vazio) estão em posição
    diferente da posição objetivo. Essa heurística é admissível porque
    cada peça fora do lugar exige pelo menos 1 movimento para ser corrigida.
    """

    def heuristic(self, state: State) -> int:
        """Número de peças fora do lugar em relação ao estado objetivo."""
        return sum(
            1
            for indice, valor in enumerate(state.tiles)
            if valor != 0 and valor != GOAL_STATE[indice]
        )

    def search(self, initial: State) -> SearchResult:
        nos_expandidos = 0
        nos_gerados = 1
        tamanho_max_fronteira = 1

        contador = itertools.count()
        # fila de prioridade: (f = g + h, contador de desempate, estado)
        fronteira = [(self.heuristic(initial), next(contador), initial)]
        melhor_custo = {initial.tiles: 0}

        while fronteira:
            tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira))
            _, _, no_atual = heapq.heappop(fronteira)

            # ignora entradas desatualizadas na heap
            if no_atual.cost > melhor_custo.get(no_atual.tiles, float("inf")):
                continue

            if no_atual.is_goal:
                return SearchResult(
                    solution=no_atual,
                    nodes_expanded=nos_expandidos,
                    nodes_generated=nos_gerados,
                    max_frontier_size=tamanho_max_fronteira,
                    depth=no_atual.cost,
                )

            nos_expandidos += 1

            for filho in no_atual.neighbors():
                if filho.cost < melhor_custo.get(filho.tiles, float("inf")):
                    melhor_custo[filho.tiles] = filho.cost
                    nos_gerados += 1
                    prioridade = filho.cost + self.heuristic(filho)
                    heapq.heappush(fronteira, (prioridade, next(contador), filho))

        return SearchResult(
            solution=None,
            nodes_expanded=nos_expandidos,
            nodes_generated=nos_gerados,
            max_frontier_size=tamanho_max_fronteira,
        )
