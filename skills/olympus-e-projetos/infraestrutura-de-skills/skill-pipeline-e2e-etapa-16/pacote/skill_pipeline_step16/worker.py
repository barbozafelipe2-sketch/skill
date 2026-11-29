"""Only import trusted bundled modules, never a user-supplied filesystem path."""
import importlib, json, sys

def main():
    name = sys.argv[1]
    if not name.isidentifier() or not name.startswith('skill_'):
        raise ValueError('invalid module')
    # Isolated mode (-I) excludes CWD and PYTHONPATH: load only bundled code beside worker.
    import pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    module = importlib.import_module(name)
    result = module.run(json.load(sys.stdin))
    print(json.dumps(result, allow_nan=False, separators=(',', ':')))
if __name__ == '__main__': main()
