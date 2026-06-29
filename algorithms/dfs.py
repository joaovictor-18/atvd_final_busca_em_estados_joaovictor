from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult

LIMITE_PADRAO = 50


class DFS(BaseSearch):
    """Busca em Profundidade (Depth-First Search) — implementação recursiva.

    Explora cada ramo até o limite de profundidade antes de retroceder.
    Não garante solução ótima, mas usa pouca memória na fronteira.
    """

    def __init__(self, depth_limit: int = LIMITE_PADRAO):
        self.depth_limit = depth_limit
        # contadores compartilhados durante a recursão
        self._nos_expandidos = 0
        self._nos_gerados = 0
        self._tamanho_max_fronteira = 0

    def search(self, initial: State) -> SearchResult:
        self._nos_expandidos = 0
        self._nos_gerados = 1
        self._tamanho_max_fronteira = 1

        visitados = {initial.tiles}
        solucao = self._dfs_recursivo(initial, visitados, profundidade_atual=1)

        return SearchResult(
            solution=solucao,
            nodes_expanded=self._nos_expandidos,
            nodes_generated=self._nos_gerados,
            max_frontier_size=self._tamanho_max_fronteira,
            depth=solucao.cost if solucao else 0,
        )

    def _dfs_recursivo(self, no: State, visitados: set, profundidade_atual: int) -> State | None:
        """Explora recursivamente a partir de `no`, respeitando o limite de profundidade."""
        self._tamanho_max_fronteira = max(self._tamanho_max_fronteira, profundidade_atual)

        if no.is_goal:
            return no

        if no.cost >= self.depth_limit:
            return None

        self._nos_expandidos += 1

        for filho in no.neighbors():
            if filho.tiles not in visitados:
                self._nos_gerados += 1
                visitados.add(filho.tiles)
                resultado = self._dfs_recursivo(filho, visitados, profundidade_atual + 1)
                if resultado is not None:
                    return resultado

        return None
