% ============================================================================
% Unit 2 - Practical 8: A* Search Algorithm
% Aim: Implement the A* Search algorithm in SWI-Prolog combining path cost (g)
%      and heuristic estimate (h) via f(n) = g(n) + h(n) to find optimal path.
% Run: swipl -q -s practical_08_a_star_search.pl -g run_demo -t halt
% ============================================================================

% --- Weighted Graph (same graph as Practical 7 to highlight optimality) ---
edge(s, a, 2).
edge(s, b, 3).
edge(a, c, 3).
edge(a, d, 4).
edge(b, a, 1).
edge(b, f, 5).
edge(c, b, 2).   % Cycle a -> c -> b -> a
edge(d, g, 3).
edge(f, g, 4).

% --- Admissible Heuristic h(Node, H) (never overestimates true cost to g) ---
h(s, 7).
h(a, 6).
h(b, 4).
h(c, 5).
h(d, 3).
h(f, 2).
h(g, 0).

% --- A* Search ---
% Open list entries: F-(G-[CurrentNode | Ancestors]), ordered strictly by F = G + H.
% Closed list stores Node-BestG pairs to prune redundant/suboptimal re-expansions.
% a_star(+Start, +Goal, -Path, -TotalCost)
a_star(Start, Goal, Path, TotalCost) :-
    h(Start, H0),
    a_star_search([H0-(0-[Start])], [], Goal, RevPath, TotalCost),
    reverse(RevPath, Path).

a_star_search([_-(Cost-[Goal | Rest]) | _], _, Goal, [Goal | Rest], Cost) :- !.

a_star_search([_-(G-[Current | _]) | OpenRest], Closed, Goal, RevSolution, TotalCost) :-
    member(Current-PrevG, Closed),
    PrevG =< G, !,
    a_star_search(OpenRest, Closed, Goal, RevSolution, TotalCost).

a_star_search([_-(G-[Current | Rest]) | OpenRest], Closed, Goal, RevSolution, TotalCost) :-
    findall(
        F-(NewG-[Next, Current | Rest]),
        ( edge(Current, Next, StepCost),
          \+ memberchk(Next, [Current | Rest]),
          NewG is G + StepCost,
          \+ (member(Next-OldG, Closed), OldG =< NewG),
          h(Next, H),
          F is NewG + H
        ),
        Children
    ),
    append(OpenRest, Children, Combined),
    keysort(Combined, SortedOpen),
    a_star_search(SortedOpen, [Current-G | Closed], Goal, RevSolution, TotalCost).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- a_star(s, g, Path, Cost).
%   Path = [s, a, d, g],
%   Cost = 9.
% (Compare with Practical 7 where Greedy BFS found [s, b, f, g] with Cost = 12.)
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 8: A* Optimal Search ==='),
    a_star(s, g, Path, Cost),
    format('A* optimal path from s to g: ~w (Optimal Cost = ~w)~n', [Path, Cost]).
