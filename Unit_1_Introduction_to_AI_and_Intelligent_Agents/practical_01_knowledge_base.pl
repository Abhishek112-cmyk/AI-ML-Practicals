% ============================================================================
% Unit 1 - Practical 1: Simple Knowledge Base (Student-Course & Likes Database)
% Aim: Define a simple Knowledge Base using facts, predicates, clauses, and
%      goals to understand Domains, Predicates, Clauses, and Goals in Prolog.
% Dialect: Standard SWI-Prolog (compatible with swipl and SWISH)
% Run: swipl -q -s practical_01_knowledge_base.pl -g run_demo -t halt
% ============================================================================

% ----------------------------------------------------------------------------
% Domains (Conceptual data types used in this Knowledge Base)
%   person, student_name, faculty_name = symbol (atom)
%   course_code, course_title, topic   = symbol (atom)
% ----------------------------------------------------------------------------

% ----------------------------------------------------------------------------
% Predicates (Declarations & signatures)
%   student(StudentName)
%   course(CourseCode, CourseTitle)
%   teaches(FacultyName, CourseCode)
%   enrolled(StudentName, CourseCode)
%   likes(Person, Topic)
%   classmates(Student1, Student2)
%   student_instructor(StudentName, FacultyName)
%   recommends_topic(StudentName, CourseCode)
%   run_demo
% ----------------------------------------------------------------------------

% ----------------------------------------------------------------------------
% Clauses (Facts and Rules)
% ----------------------------------------------------------------------------

% --- Facts: Students ---
student(aarav).
student(diya).
student(rohan).
student(sneha).

% --- Facts: Courses ---
course(cs101, artificial_intelligence).
course(cs102, machine_learning).
course(cs103, data_structures).

% --- Facts: Faculty teaching courses ---
teaches(dr_sharma, cs101).
teaches(dr_verma, cs102).
teaches(prof_iyer, cs103).

% --- Facts: Student-Course Enrollment ---
enrolled(aarav, cs101).
enrolled(aarav, cs102).
enrolled(diya, cs101).
enrolled(rohan, cs102).
enrolled(rohan, cs103).
enrolled(sneha, cs103).

% --- Facts: Likes Relationship ---
likes(aarav, logic_programming).
likes(diya, search_algorithms).
likes(rohan, neural_networks).
likes(sneha, algorithms).
likes(dr_sharma, logic_programming).

% --- Rules ---
% Two distinct students are classmates if enrolled in the same course.
classmates(S1, S2) :-
    enrolled(S1, Code),
    enrolled(S2, Code),
    S1 \= S2.

% A faculty member instructs a student if they teach a course the student takes.
student_instructor(Student, Faculty) :-
    enrolled(Student, Code),
    teaches(Faculty, Code).

% Two people share an interest if they like the same topic.
shared_interest(P1, P2, Topic) :-
    likes(P1, Topic),
    likes(P2, Topic),
    P1 \= P2.

% ----------------------------------------------------------------------------
% Goals (Demonstration & Sample Queries)
% Example Interactive Queries:
%   ?- enrolled(aarav, Course).
%   Course = cs101 ;
%   Course = cs102.
%
%   ?- classmates(aarav, Who).
%   Who = diya ;
%   Who = rohan.
%
%   ?- student_instructor(rohan, Faculty).
%   Faculty = dr_verma ;
%   Faculty = prof_iyer.
% ----------------------------------------------------------------------------

run_demo :-
    writeln('=== Practical 1: Student-Course & Likes Knowledge Base ==='),
    findall(C, enrolled(aarav, C), AaravCourses),
    format('Courses enrolled by aarav: ~w~n', [AaravCourses]),
    findall(Mate, classmates(aarav, Mate), RawMates),
    sort(RawMates, Mates),
    format('Classmates of aarav: ~w~n', [Mates]),
    findall(F, student_instructor(rohan, F), Instructors),
    format('Instructors of rohan: ~w~n', [Instructors]),
    findall(P-T, shared_interest(aarav, P, T), Shared),
    format('Shared interests with aarav: ~w~n', [Shared]).
