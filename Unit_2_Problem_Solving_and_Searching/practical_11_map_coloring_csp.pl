% ============================================================================
% Unit 2 - Practical 11: Map-Coloring Problem as a CSP
% Aim: Represent the Australia Map-Coloring problem as a Constraint Satisfaction
%      Problem (CSP) in SWI-Prolog and solve it using backtracking search.
% Run: swipl -q -s practical_11_map_coloring_csp.pl -g run_demo -t halt
% ============================================================================

% --- CSP Domain: Available Colors ---
color(red).
color(green).
color(blue).

% --- Binary Inequality Constraint between Adjacent Regions ---
different(C1, C2) :-
    color(C1),
    color(C2),
    C1 \= C2.

% --- CSP Formulation for Australia's 7 States/Territories ---
% Variables: WA, NT, SA, Q, NSW, V, T
% Adjacency Constraints:
%   SA borders WA, NT, Q, NSW, V
%   WA borders NT; NT borders Q; Q borders NSW; NSW borders V
%   Tasmania (T) has no land borders (any valid domain color satisfies it)
color_australia([wa-WA, nt-NT, sa-SA, q-Q, nsw-NSW, v-V, t-T]) :-
    different(WA, NT),
    different(WA, SA),
    different(NT, SA),
    different(NT, Q),
    different(SA, Q),
    different(SA, NSW),
    different(SA, V),
    different(Q, NSW),
    different(NSW, V),
    color(T).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- color_australia(Solution).
%   Solution = [wa-red, nt-green, sa-blue, q-red, nsw-green, v-red, t-red] ; ...
%
%   ?- findall(S, color_australia(S), All), length(All, Count).
%   Count = 18.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 11: Australia Map-Coloring CSP ==='),
    once(color_australia(FirstSolution)),
    format('Sample valid coloring: ~w~n', [FirstSolution]),
    findall(Sol, color_australia(Sol), AllSolutions),
    length(AllSolutions, TotalCount),
    format('Total valid 3-colorings found via backtracking: ~w~n', [TotalCount]).
