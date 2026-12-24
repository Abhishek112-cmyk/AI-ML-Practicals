% ============================================================================
% Unit 2 - Practical 7: Greedy Best-First Search
% Aim: Implement Greedy Best-First Search in SWI-Prolog using a heuristic
%      function h(Node, H) to guide node expansion toward the goal.
% Run: swipl -q -s practical_07_greedy_best_first_search.pl -g run_demo -t halt
% ============================================================================

% --- Weighted Graph with a Cycle (edge(From, To, StepCost)) ---
edge(s, a, 2).
edge(s, b, 3).
edge(a, c, 3).
edge(a, d, 4).
edge(b, a, 1).   % Directed link creating potential cycle with undirected traversal
edge(b, f, 5).
edge(c, b, 2).   % Cycle a -> c -> b -> a
edge(d, g, 3).
edge(f, g, 4).

% --- Heuristic Estimates h(Node, EstimatedDistanceToGoal_g) ---
% Note: Node b/f look closer heuristically (H=4, H=2) than a/d (H=6, H=3),
% so Greedy Best-First Search greedily picks s -> b -> f -> g (cost 12).
h(s, 7).
h(a, 6).
h(b, 4).
h(c, 5).
h(d, 3).
h(f, 2).
h(g, 0).

% --- Path Cost Helper ---
path_cost([_], 0).
path_cost([U, V | Rest], Total) :-
    edge(U, V, C),
    path_cost([V | Rest], Sub),
    Total is C + Sub.

% --- Greedy Best-First Search ---
% Frontier stores entries of the form: H-[CurrentNode | Ancestors]
% Ordered strictly by heuristic value H using keysort/2.
greedy_bfs(Start, Goal, Path) :-
    h(Start, H0),
    greedy_search([H0-[Start]], [], Goal, RevPath),
    reverse(RevPath, Path).

greedy_search([_-[Goal | Rest] | _], _, Goal, [Goal | Rest]) :- !.

% Skip duplicate frontier entries whose head node was already expanded
greedy_search([_-[Current | _] | OpenRest], Closed, Goal, RevSolution) :-
    memberchk(Current, Closed), !,
    greedy_search(OpenRest, Closed, Goal, RevSolution).

greedy_search([_-[Current | Rest] | OpenRest], Closed, Goal, RevSolution) :-
    findall(
        HN-[Next, Current | Rest],
        ( edge(Current, Next, _),
          \+ memberchk(Next, [Current | Rest]),
          \+ memberchk(Next, Closed),
          h(Next, HN)
        ),
        Children
    ),
    append(OpenRest, Children, Combined),
    keysort(Combined, SortedOpen),
    greedy_search(SortedOpen, [Current | Closed], Goal, RevSolution).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- greedy_bfs(s, g, Path), path_cost(Path, Cost).
%   Path = [s, b, f, g],
%   Cost = 12.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 7: Greedy Best-First Search ==='),
    greedy_bfs(s, g, Path),
    path_cost(Path, Cost),
    format('Greedy Best-First path from s to g: ~w (Total Cost = ~w)~n', [Path, Cost]).
