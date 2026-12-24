% ============================================================================
% Unit 1 - Practical 2: Arithmetic Operations, Factorial, and Fibonacci Series
% Aim: Implement basic arithmetic operations, Factorial of a number, and
%      Fibonacci series using recursion in SWI-Prolog.
% Run: swipl -q -s practical_02_arithmetic_recursion.pl -g run_demo -t halt
% ============================================================================

% --- Basic Arithmetic Operations ---
% calc(+A, +B, -Sum, -Diff, -Prod, -Quot, -Mod)
calc(A, B, Sum, Diff, Prod, Quot, Mod) :-
    B =\= 0,
    Sum is A + B,
    Diff is A - B,
    Prod is A * B,
    Quot is A / B,
    Mod is A mod B.

% --- Factorial using Recursion ---
% factorial(+N, -Result)
factorial(0, 1) :- !.
factorial(N, Result) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, SubResult),
    Result is N * SubResult.

% --- Nth Fibonacci Number using Recursion (0-indexed) ---
% fib(+N, -Val)
fib(0, 0) :- !.
fib(1, 1) :- !.
fib(N, Val) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fib(N1, V1),
    fib(N2, V2),
    Val is V1 + V2.

% --- Generate First Count Terms of the Fibonacci Series ---
% fib_series(+Count, -Series)
fib_series(Count, Series) :-
    Count >= 0,
    fib_range(0, Count, Series).

fib_range( Limit, Limit, []) :- !.
fib_range(Idx, Limit, [Val | Rest]) :-
    Idx < Limit,
    fib(Idx, Val),
    NextIdx is Idx + 1,
    fib_range(NextIdx, Limit, Rest).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- calc(17, 5, Sum, Diff, Prod, Quot, Mod).
%   Sum = 22, Diff = 12, Prod = 85, Quot = 3.4, Mod = 2.
%
%   ?- factorial(6, F).
%   F = 720.
%
%   ?- fib_series(8, S).
%   S = [0, 1, 1, 2, 3, 5, 8, 13].
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 2: Arithmetic, Factorial & Fibonacci ==='),
    calc(17, 5, Sum, Diff, Prod, Quot, Mod),
    format('Arithmetic on (17, 5) -> Sum=~w, Diff=~w, Prod=~w, Quot=~2f, Mod=~w~n',
           [Sum, Diff, Prod, Quot, Mod]),
    factorial(6, Fact6),
    format('Factorial of 6 -> ~w~n', [Fact6]),
    fib_series(8, Series8),
    format('Fibonacci series (first 8 terms) -> ~w~n', [Series8]).
