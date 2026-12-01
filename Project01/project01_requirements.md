PROJECT TITLE
=============

Security Incident Reporting System


SCENARIO
========

A small private security company wants a simple system that allows officers to report incidents that occur during their shifts.

The company is currently using paper forms, which makes it difficult to review incidents later. Management wants a Python program that allows officers to enter incident information, store it while the program is running, and generate reports for supervisors.

Your task is to create a command-line application that can be used by a shift supervisor to manage incident reports throughout a shift.


REQUIREMENTS
============

The program must allow a user to:

1. Create a new incident report.
2. View all incident reports.
3. Search for an incident by incident ID.
4. Display the total number of incidents currently stored.
5. Exit the program safely.


Each incident report must contain:

- Incident ID
- Officer Name
- Incident Type
- Location
- Brief Description


Program Requirements:

- The program must use a menu system.
- The menu should continue running until the user chooses to exit.
- Incident IDs should be unique.
- Validate user input where reasonable.
- Store incident information while the program is running.
- The user should never be thrown back to the operating system unexpectedly because of bad input.


SUGGESTED CONCEPTS
==================

These are concepts I expect could reasonably be used.

You MAY use all, some, or none of them.

- Functions
- Parameters
- Return Values
- Lists
- Dictionaries
- Classes
- Methods
- Loops
- Conditionals
- Type Annotations

Remember:

You are free to design the solution however you want.

If you can meet the requirements without using classes, that is acceptable.

If you think classes improve the design, that is also acceptable.


EXPECTED OUTCOME
================

A supervisor should be able to:

- Launch the program.
- Create multiple incident reports.
- Review previously entered reports.
- Search for a specific report.
- Continue working until choosing to exit.


OPTIONAL CHALLENGES
===================

Challenge 1:
Include a timestamp showing when an incident was created.

Challenge 2:
Allow supervisors to display incidents by location.

Challenge 3:
Create a custom decorator that logs when certain functions are called.

Example ideas:

- Log incident creation.
- Log report viewing.
- Log searches.

The decorator should be your own creation.