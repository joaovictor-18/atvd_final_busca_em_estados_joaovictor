import heapq
import itertools
from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult

GOAL_POSITIONS = {value: index for index, value in enumerate((1, 2, 3, 4, 5, 6, 7, 8, 0))}


class AStar(BaseSearch):

    def heuristic(self, state: State) -> int:
        """Distância de Manhattan entre cada peça e sua posição objetivo
        (admissível: nunca superestima o custo real até o objetivo)."""
        total = 0
        for index, value in enumerate(state.tiles):
            if value == 0:
                continue
            goal_index = GOAL_POSITIONS[value]
            row, col = divmod(index, 3)
            goal_row, goal_col = divmod(goal_index, 3)
            total += abs(row - goal_row) + abs(col - goal_col)
        return total

    def search(self, initial: State) -> SearchResult:
        nodes_expanded = 0
        nodes_generated = 1
        max_frontier_size = 1
        counter = itertools.count()
        frontier = [(self.heuristic(initial), next(counter), initial)]
        best_cost = {initial.tiles: 0}

        while frontier:
            max_frontier_size = max(max_frontier_size, len(frontier))
            _, _, node = heapq.heappop(frontier)

            if node.cost > best_cost.get(node.tiles, float("inf")):
                continue

            if node.is_goal:
                return SearchResult(
                    solution=node,
                    nodes_expanded=nodes_expanded,
                    nodes_generated=nodes_generated,
                    max_frontier_size=max_frontier_size,
                    depth=node.cost,
                )
            nodes_expanded += 1

            for child in node.neighbors():
                if child.cost < best_cost.get(child.tiles, float("inf")):
                    best_cost[child.tiles] = child.cost
                    nodes_generated += 1
                    priority = child.cost + self.heuristic(child)
                    heapq.heappush(frontier, (priority, next(counter), child))

        return SearchResult(
            solution=None,
            nodes_expanded=nodes_expanded,
            nodes_generated=nodes_generated,
            max_frontier_size=max_frontier_size,
        )
