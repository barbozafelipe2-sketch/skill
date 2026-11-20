"""Allowlisted TEST FIXTURE only; never activate for customers."""
import sys

def run(data):
    sys.stdout.write('Z' * 250000)
    sys.stdout.flush()
    return {'ok': True}
