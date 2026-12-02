# -*- coding: utf-8 -*-
"""Entry point for all release checks: python verification/run_checks.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import checks  # noqa: E402

if __name__ == '__main__':
    res = checks.run()
    sys.exit(0 if res.get('overall') == 'PASS' else 1)
