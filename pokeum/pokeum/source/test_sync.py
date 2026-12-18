import sys
sys.path.insert(0, '.')
from app.cli import cmd_sync
import argparse
args = argparse.Namespace(data_dir=None, set=None, no_details=False, full=True)
result = cmd_sync(args)
print('Result:', result)