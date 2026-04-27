# DictArgs: Simple Args Wrapper for Any Python Scripts
Only a dict to wrap your script args.

Additionally, it support blender-python runtime and `blender-factory-engine` (a batch blender python scripts lanucher)

## A. Install
```
python setup.py install
```

## B. Usages

Basic usage:
```
import dictargs

args = dictargs.init(
    your_args: dict
)
```

Note, default values can not be `None`, please give the specific data type.

In common script:
```
import dictargs

args = dictargs.init(
    dict(
        my_arg_name1 = '',
        my_arg_name2 = 0.,
        my_arg_name3 = 0,
    )
)

print(args.my_arg_name1, type(args.my_arg_name1))
print(args.my_arg_name2, type(args.my_arg_name2))
```

and for script run in blender:
```
import dictargs

args = dictargs.init(
    dict(
        __runtime_root__ = '', # leave it blankly.
        my_arg_name1 = '',
        my_arg_name2 = 0.,
        my_arg_name3 = 0,
    )
    is_blender_env = True
)

print(args.my_arg_name1, type(args.my_arg_name1))
print(args.my_arg_name2, type(args.my_arg_name2))
```

After, this script can be supported in `blender-factory-engine`.

Also you can lanuch it formatted like:
```
{BLENDER_ROOT}/{BLENDER_VER}/python/bin/python.exe -q --background --python -- --my_arg_name1 xxx --my_arg_name2 xxx my_arg_name3 xxx
```

`-- ` is a split line for blender args domain and python args domain, supported by dictargs.
