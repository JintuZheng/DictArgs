import sys
import argparse

def init(dict_data, is_blender_env = False):
    parser = argparse.ArgumentParser(description="Dict args converted")
    for k, v in dict_data.items():
        parser.add_argument(f'--{k}', type = type(v), default = v)
    if is_blender_env:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
        args = parser.parse_args(argv)
        if args.__getattribute__('__runtime_root__'):
            sys.path.append(args.__runtime_root__)
        return args
    else:
        args = parser.parse_args()
        return args
