% ============================================================================
% Unit 2 - Practical 9: Hill Climbing for Numerical Optimization
% Aim: Implement the Steepest-Ascent Hill Climbing algorithm in SWI-Prolog to
%      find the maximum of a numerical objective function.
% Run: swipl -q -s practical_09_hill_climbing.pl -g run_demo -t halt
% ============================================================================

% --- Objective Function: f(x) = -(x - 5)^2 + 25 (Global Maximum = 25 at x = 5) ---
objective(X, Value) :-
    Value is -((X - 5.0) ** 2) + 25.0.

% --- Hill Climbing Search ---
% hill_climb(+CurrentX, +StepSize, -BestX, -BestVal)
hill_climb(CurrentX, StepSize, BestX, BestVal) :-
    objective(CurrentX, CurrentVal),
    hill_climb_loop(CurrentX, CurrentVal, StepSize, BestX, BestVal).

hill_climb_loop(X, Val, Step, BestX, BestVal) :-
    LeftX is X - Step,
    RightX is X + Step,
    objective(LeftX, LeftVal),
    objective(RightX, RightVal),
    best_neighbor(LeftX, LeftVal, RightX, RightVal, NextX, NextVal),
    Improvement is NextVal - Val,
    ( Improvement > 1.0e-9 ->
        hill_climb_loop(NextX, NextVal, Step, BestX, BestVal)
    ; BestX = X,
      BestVal = Val
    ).

best_neighbor(X1, V1, _, V2, X1, V1) :-
    V1 >= V2, !.
best_neighbor(_, _, X2, V2, X2, V2).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- hill_climb(0.0, 0.25, BestX, BestVal).
%   BestX = 5.0,
%   BestVal = 25.0.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 9: Hill Climbing Optimization ==='),
    hill_climb(-2.0, 0.25, BestX, BestVal),
    format('Start X = -2.0, Step = 0.25 -> Optimum X = ~2f, f(X) = ~2f~n',
           [BestX, BestVal]).
