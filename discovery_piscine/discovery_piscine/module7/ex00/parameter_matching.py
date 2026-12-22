#!/usr/bin/env python3
import sys
if len(sys.argv) != 2:
    print("none")
else:
    ward = input("what was the parameter? ")
    if ward == sys.argv[1]:
        print("Good job!")
    else:
        print("Nope, sorry...")