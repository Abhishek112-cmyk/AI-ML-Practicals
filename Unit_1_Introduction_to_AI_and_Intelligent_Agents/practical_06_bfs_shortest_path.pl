% ============================================================================
% Unit 1 - Practical 6: Breadth-First Search (BFS) for Shortest Path in Graph
% Aim: Implement Breadth-First Search (BFS) in SWI-Prolog to find the shortest
%      path (minimum number of edges) between two nodes in a cyclic graph.
% Run: swipl -q -s practical_06_bfs_shortest_path.pl -g run_demo -t halt
% ============================================================================

% --- Graph Definition (Undirected / Cyclic Graph) ---
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(c, b).   % Cross edge creating a cycle a-b-c-a
edge(d, g).
edge(e, g).
edge(f, g).

connected(U, V) :- edge(U, V).
connected(U, V) :- edge(V, U).

% --- Breadth-First Search ---
% Queue holds reversed partial paths: [[CurrentNode | Ancestors], ...]
% Visited tracks discovered nodes globally for O(V + E) cycle-safe traversal.
% bfs_shortest_path(+Start, +Goal, -Path)
bfs_shortest_path(Start, Goal, Path) :-
    bfs_queue([[Start]], [Start], Goal, RevPath),
    reverse(RevPath, Path).

% Goal reached at the front of the FIFO queue -> guaranteed shortest hop path
bfs_queue([[Goal | Rest] | _], _, Goal, [Goal | Rest]) :- !.

% Expand head path with all unvisited neighbors and enqueue at the tail
bfs_queue([[Current | Rest] | OtherPaths], Visited, Goal, RevSolution) :-
    findall(
        [Next, Current | Rest],
        ( connected(Current, Next),
          \+ memberchk(Next, Visited)
        ),
        NewPaths
    ),
    findall(Next, member([Next | _], NewPaths), NewNodes),
    append(Visited, NewNodes, UpdatedVisited),
    append(OtherPaths, NewPaths, UpdatedQueue),
    bfs_queue(UpdatedQueue, UpdatedVisited, Goal, RevSolution).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- bfs_shortest_path(a, g, Path).
%   Path = [a, b, d, g].
%
%   ?- bfs_shortest_path(d, f, Path).
%   Path = [d, g, f].
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 6: BFS Shortest Path in a Cyclic Graph ==='),
    bfs_shortest_path(a, g, PathAG),
    format('Shortest path from a to g: ~w~n', [PathAG]),
    bfs_shortest_path(d, f, PathDF),
    format('Shortest path from d to f: ~w~n', [PathDF]).
