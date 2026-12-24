% ============================================================================
% Unit 1 - Practical 3: List Manipulation Operations
% Aim: Perform list append, reverse, member search, and list length operations
%      in SWI-Prolog (prefixed with my_ to avoid ISO static built-in clashes).
% Run: swipl -q -s practical_03_list_operations.pl -g run_demo -t halt
% ============================================================================

% --- 1. Append Two Lists ---
% my_append(?List1, ?List2, ?Result)
my_append([], L, L).
my_append([H | T], L2, [H | ResultTail]) :-
    my_append(T, L2, ResultTail).

% --- 2. Reverse a List (Accumulator Pattern, O(N)) ---
% my_reverse(+List, -Reversed)
my_reverse(List, Reversed) :-
    my_reverse_acc(List, [], Reversed).

my_reverse_acc([], Acc, Acc).
my_reverse_acc([H | T], Acc, Reversed) :-
    my_reverse_acc(T, [H | Acc], Reversed).

% --- 3. Member Search in a List ---
% my_member(?Element, +List)
my_member(X, [X | _]).
my_member(X, [_ | T]) :-
    my_member(X, T).

% --- 4. Length of a List ---
% my_length(+List, -Len)
my_length([], 0).
my_length([_ | T], Len) :-
    my_length(T, SubLen),
    Len is SubLen + 1.

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- my_append([a, b], [c, d], R).
%   R = [a, b, c, d].
%
%   ?- my_reverse([1, 2, 3, 4], R).
%   R = [4, 3, 2, 1].
%
%   ?- my_member(3, [1, 2, 3, 4]).
%   true.
%
%   ?- my_length([ai, ml, nlp, cv], N).
%   N = 4.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 3: List Operations ==='),
    my_append([a, b], [c, d], Appended),
    format('my_append([a,b], [c,d]) -> ~w~n', [Appended]),
    my_reverse([1, 2, 3, 4], Reversed),
    format('my_reverse([1,2,3,4])   -> ~w~n', [Reversed]),
    ( my_member(ml, [ai, ml, dl]) -> Found = true ; Found = false ),
    format('my_member(ml, [ai,ml,dl]) -> ~w~n', [Found]),
    my_length([ai, ml, nlp, cv], Len),
    format('my_length([ai,ml,nlp,cv]) -> ~w~n', [Len]).
