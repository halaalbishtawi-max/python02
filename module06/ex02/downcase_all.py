#!/usr/bin/env python3

import sys

def downcase_it(text):
    return text.lower()

if len(sys.argv) > 1:
    for parameter in sys.argv[1:]:
        print(downcase_it(parameter))
else:
    print("none")
