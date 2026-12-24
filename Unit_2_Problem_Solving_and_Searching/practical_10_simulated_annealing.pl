% ============================================================================
% Unit 2 - Practical 10: Simulated Annealing vs. Hill Climbing
% Aim: Solve a multi-modal optimization problem using Simulated Annealing in
%      SWI-Prolog to escape local optima and compare against plain Hill Climbing.
% Run: swipl -q -s practical_10_simulated_annealing.pl -g run_demo -t halt
% ============================================================================

% --- Multi-Modal Objective Function ---
% Local peak near x = 1.0 (f(1) ~= 10.0) and global peak near x = 6.0 (f(6) ~= 20.0)
objective(X, Value) :-
    Value is 10.0 * exp(-((X - 1.0) ** 2)) + 20.0 * exp(-((X - 6.0) ** 2)).

% --- Plain Hill Climbing (gets trapped in nearest local peak) ---
plain_hill_climb(StartX, Step, BestX, BestVal) :-
    objective(StartX, StartVal),
    hc_step(StartX, StartVal, Step, BestX, BestVal).

hc_step(X, Val, Step, BestX, BestVal) :-
    LX is X - Step,
    RX is X + Step,
    objective(LX, LV),
    objective(RX, RV),
    ( LV >= RV -> NX = LX, NV = LV ; NX = RX, NV = RV ),
    ( NV - Val > 1.0e-9 ->
        hc_step(NX, NV, Step, BestX, BestVal)
    ; BestX = X,
      BestVal = Val
    ).

% --- Simulated Annealing (escapes local peak via Boltzmann acceptance) ---
% simulated_annealing(+StartX, +Temp, +CoolingRate, +MinTemp, -BestX, -BestVal)
simulated_annealing(StartX, Temp, CoolingRate, MinTemp, BestX, BestVal) :-
    objective(StartX, StartVal),
    sa_cool(StartX, StartVal, Temp, CoolingRate, MinTemp, StartX, StartVal, BestX, BestVal).

sa_cool(_, _, Temp, _, MinTemp, BestX, BestVal, BestX, BestVal) :-
    Temp < MinTemp, !.

sa_cool(CurrX, CurrVal, Temp, Alpha, MinTemp, BestSoFarX, BestSoFarVal, BestX, BestVal) :-
    sa_inner(5, CurrX, CurrVal, Temp, BestSoFarX, BestSoFarVal, NextX, NextVal, NewBestX, NewBestVal),
    NextTemp is Temp * Alpha,
    sa_cool(NextX, NextVal, NextTemp, Alpha, MinTemp, NewBestX, NewBestVal, BestX, BestVal).

sa_inner(0, X, V, _, BX, BV, X, V, BX, BV) :- !.
sa_inner(K, CurrX, CurrVal, Temp, BX, BV, OutX, OutVal, OutBX, OutBV) :-
    StepDelta is (random_float * 5.0) - 2.5,
    RawCand is CurrX + StepDelta,
    clamp(RawCand, -1.0, 9.0, CandX),
    objective(CandX, CandVal),
    Delta is CandVal - CurrVal,
    ( accept_move(Delta, Temp) ->
        AccX = CandX, AccVal = CandVal
    ; AccX = CurrX, AccVal = CurrVal
    ),
    ( CandVal > BV ->
        NBX = CandX, NBV = CandVal
    ; NBX = BX, NBV = BV
    ),
    K1 is K - 1,
    sa_inner(K1, AccX, AccVal, Temp, NBX, NBV, OutX, OutVal, OutBX, OutBV).

accept_move(Delta, _) :-
    Delta >= 0.0, !.
accept_move(Delta, Temp) :-
    Prob is exp(Delta / Temp),
    U is random_float,
    U < Prob.

clamp(X, Low, _, Low) :- X < Low, !.
clamp(X, _, High, High) :- X > High, !.
clamp(X, _, _, X).

% ----------------------------------------------------------------------------
% Example Query & Expected Output (starting at X = 0.0 near the local peak):
%   ?- plain_hill_climb(0.0, 0.05, HCX, HCV),
%      simulated_annealing(0.0, 15.0, 0.97, 0.01, SAX, SAV).
%   HCX ~= 1.00, HCV ~= 10.00 (trapped at local optimum)
%   SAX ~= 6.00, SAV ~= 20.00 (escaped to global optimum)
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 10: Simulated Annealing vs Hill Climbing ==='),
    plain_hill_climb(0.0, 0.05, HCX, HCV),
    format('Plain Hill Climbing (from X=0.0) -> X = ~2f, f(X) = ~2f (Local Optimum)~n',
           [HCX, HCV]),
    simulated_annealing(0.0, 15.0, 0.97, 0.01, SAX, SAV),
    format('Simulated Annealing (from X=0.0) -> X = ~2f, f(X) = ~2f (Global Optimum)~n',
           [SAX, SAV]).
