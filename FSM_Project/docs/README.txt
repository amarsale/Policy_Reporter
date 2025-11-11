To run mod3 remainder function with your input:
1) Go to Terminal (on macOS) or Command Prompt (on Windows)
2) Go to the FSM_Project location (For Ex. C:\Documents\FSM_Project) 
3) Run below command to run main.py:
	python3 -m main
4) Provide input binary string (Ex. "1101" (for decimal 13)) whose mod3 remainder you need and press enter to see the output.


To run tests:
1) Go to Terminal (on macOS) or Command Prompt (on Windows)
2) Go to the path where FSM_Project was added (For Ex. C:\Documents) which is parent of FSM_Project
3) Run below command to test generic fsm:
	python3 -m FSM_Project.tests.test_generic_fsm
4) Run below command to test mod3 fsm:
	python3 -m FSM_Project.tests.test_mod3_fsm


To run examples script (which shows mod3 output for a set of binary string values):
1) Go to Terminal (on macOS) or Command Prompt (on Windows)
2) Go to the path where FSM_Project was added (For Ex. C:\Documents) which is parent of FSM_Project
3) Run below command to see output of mod3 for set of binary values:
	python3 -m FSM_Project.examples.example_fsm

