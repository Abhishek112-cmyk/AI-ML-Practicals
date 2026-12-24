% ============================================================================
% Unit 2 - Practical 12: N-Queens Problem as a CSP using Backtracking
% Aim: Solve the N-Queens problem in SWI-Prolog using backtracking so that no
%      two queens share the same row, column, or diagonal.
% Run: swipl -q -s practical_12_n_queens_csp.pl -g run_demo -t halt
% ============================================================================

% --- N-Queens CSP Solver ---
% Representation: Queens is a permutation of [1..N], where the Ith element gives
% the column (1..N) of the queen placed in row I (satisfying row & column constraints).
n_queens(N, Queens) :-
    N > 0,
    numlist(1, N, Cols),
    permutation(Cols, Queens),
    safe_queens(Queens).

% --- Diagonal Non-Attacking Constraints ---
safe_queens([]).
safe_queens([Q | Others]) :-
    no_attack(Q, Others, 1),
    safe_queens(Others).

no_attack(_, [], _).
no_attack(Q, [Q2 | Rest], RowDist) :-
    abs(Q - Q2) =\= RowDist,
    NextDist is RowDist + 1,
    no_attack(Q, Rest, NextDist).

% --- Board Printer ---
print_board(Queens) :-
    length(Queens, N),
    print_rows(Queens, N).

print_rows([], _).
print_rows([ColPos | Rest], N) :-
    print_single_row(1, N, ColPos),
    nl,
    print_rows(Rest, N).

print_single_row(Curr, N, _) :-
    Curr > N, !.
print_single_row(Curr, N, QueenCol) :-
    ( Curr =:= QueenCol -> write(' Q ') ; write(' . ') ),
    Next is Curr + 1,
    print_single_row(Next, N, QueenCol).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- n_queens(4, Q).
%   Q = [2, 4, 1, 3] ;
%   Q = [3, 1, 4, 2].
%
%   ?- findall(Q, n_queens(8, Q), Sols), length(Sols, Count).
%   Count = 92.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 12: N-Queens CSP via Backtracking ==='),
    findall(Q4, n_queens(4, Q4), Solutions4),
    format('All 4-Queens solutions: ~w~n', [Solutions4]),
    Solutions4 = [First4 | _],
    writeln('4-Queens Board Visualization:'),
    print_board(First4),
    findall(Q8, n_queens(8, Q8), Solutions8),
    length(Solutions8, Count8),
    format('Total 8-Queens valid solutions: ~w~n', [Count8]).
