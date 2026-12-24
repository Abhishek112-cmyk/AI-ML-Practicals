% ============================================================================
% Unit 1 - Practical 4: College Timetable Knowledge Base
% Aim: Represent a College Timetable database and answer queries regarding
%      faculty, subjects, and classrooms.
% Dialect: Standard SWI-Prolog
% Run: swipl -q -s practical_04_timetable_kb.pl -g run_demo -t halt
% ============================================================================

% ----------------------------------------------------------------------------
% Domains
%   day, slot, subject, faculty, room = symbol (atom)
% ----------------------------------------------------------------------------

% ----------------------------------------------------------------------------
% Predicates
%   classroom(Room)
%   schedule(Day, Slot, Subject, Faculty, Room)
%   faculty_schedule(Faculty, Day, Slot, Subject, Room)
%   room_allocation(Room, Day, Slot, Subject)
%   subject_faculty(Subject, Faculty)
%   free_classroom(Day, Slot, Room)
%   run_demo
% ----------------------------------------------------------------------------

% ----------------------------------------------------------------------------
% Clauses (Facts and Rules)
% ----------------------------------------------------------------------------

% --- Available Classrooms & Labs ---
classroom(room_101).
classroom(room_102).
classroom(ai_lab).
classroom(ml_lab).

% --- Timetable Schedule: schedule(Day, Slot, Subject, Faculty, Room) ---
schedule(monday,    slot_09_10, artificial_intelligence, dr_sharma, room_101).
schedule(monday,    slot_10_11, machine_learning,        dr_verma,  room_102).
schedule(monday,    slot_11_13, ai_practical,            dr_sharma, ai_lab).
schedule(tuesday,   slot_09_10, data_science,            prof_rao,  room_101).
schedule(tuesday,   slot_10_11, artificial_intelligence, dr_sharma, room_102).
schedule(tuesday,   slot_11_13, ml_practical,            dr_verma,  ml_lab).
schedule(wednesday, slot_09_10, machine_learning,        dr_verma,  room_101).
schedule(wednesday, slot_10_11, ethics_in_ai,            prof_kulkarni, room_102).

% --- Query Rules ---
faculty_schedule(Faculty, Day, Slot, Subject, Room) :-
    schedule(Day, Slot, Subject, Faculty, Room).

room_allocation(Room, Day, Slot, Subject) :-
    schedule(Day, Slot, Subject, _, Room).

subject_faculty(Subject, Faculty) :-
    schedule(_, _, Subject, Faculty, _).

free_classroom(Day, Slot, Room) :-
    classroom(Room),
    \+ schedule(Day, Slot, _, _, Room).

% ----------------------------------------------------------------------------
% Goals (Sample Queries & Expected Outputs)
%   ?- faculty_schedule(dr_sharma, Day, Slot, Subject, Room).
%   Day = monday, Slot = slot_09_10, Subject = artificial_intelligence, Room = room_101 ; ...
%
%   ?- free_classroom(monday, slot_09_10, Room).
%   Room = room_102 ; Room = ai_lab ; Room = ml_lab.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 4: College Timetable Knowledge Base ==='),
    findall(D-Sl-Sub-R, faculty_schedule(dr_sharma, D, Sl, Sub, R), SharmaSlots),
    format('Dr. Sharma schedule: ~w~n', [SharmaSlots]),
    findall(D-Sl-Sub, room_allocation(room_101, D, Sl, Sub), Room101),
    format('Room 101 allocations: ~w~n', [Room101]),
    findall(F, subject_faculty(machine_learning, F), RawMLFac),
    sort(RawMLFac, MLFac),
    format('Faculty teaching machine_learning: ~w~n', [MLFac]),
    findall(FreeR, free_classroom(monday, slot_09_10, FreeR), FreeRooms),
    format('Free classrooms on Monday 09-10: ~w~n', [FreeRooms]).
