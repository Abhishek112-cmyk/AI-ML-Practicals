% ============================================================================
% Unit 1 - Practical 5: Student Performance Analysis (Rule-Based Reasoning)
% Aim: Classify students as topper, average, and fail using rule-based
%      reasoning in SWI-Prolog.
% Run: swipl -q -s practical_05_student_classification.pl -g run_demo -t halt
% ============================================================================

% --- Student Marks Facts: marks(StudentName, PercentageScore) ---
marks(aarav,   91).
marks(diya,    84).
marks(rohan,   68).
marks(sneha,   52).
marks(kabir,   35).
marks(ananya,  28).

% --- Classification Rules ---
% Topper: Score >= 80
% Average: 40 =< Score < 80
% Fail: Score < 40
performance_rule(Score, topper) :-
    Score >= 80, !.
performance_rule(Score, average) :-
    Score >= 40,
    Score < 80, !.
performance_rule(Score, fail) :-
    Score < 40.

classify_student(Student, Score, Category) :-
    marks(Student, Score),
    performance_rule(Score, Category).

category_list(Category, Students) :-
    findall(Student-Score, classify_student(Student, Score, Category), Students).

% ----------------------------------------------------------------------------
% Example Queries & Expected Outputs:
%   ?- classify_student(aarav, Score, Category).
%   Score = 91, Category = topper.
%
%   ?- category_list(topper, Toppers).
%   Toppers = [aarav-91, diya-84].
%
%   ?- category_list(fail, Failed).
%   Failed = [kabir-35, ananya-28].
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 5: Rule-Based Student Classification ==='),
    category_list(topper, Toppers),
    category_list(average, Averages),
    category_list(fail, Failed),
    format('Toppers (>=80):    ~w~n', [Toppers]),
    format('Average (40..79):  ~w~n', [Averages]),
    format('Failed  (<40):     ~w~n', [Failed]).
