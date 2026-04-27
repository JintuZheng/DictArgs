# DictArgs: Simple Args Wrapper for Any Python Scripts

Only a dict to wrap your script args\.

Additionally, it supports Blender-Python runtime and `blender-factory-engine` \(a batch Blender Python scripts launcher\)\.

## A\. Install

```Plain Text
# Or `pip install dictargs`
python setup.py install
```

## B\. Usages

Basic usage:

```python
import dictargs

args = dictargs.init(
    your_args: dict
)
```

Note, default values cannot be `None`; please use a specific data type\.

In common script:

```python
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

For scripts running in Blender:

```python
import dictargs

args = dictargs.init(
    dict(
        __runtime_root__ = '', # Leave it blank.
        my_arg_name1 = '',
        my_arg_name2 = 0.,
        my_arg_name3 = 0,
    ),
    is_blender_env = True
)

print(args.my_arg_name1, type(args.my_arg_name1))
print(args.my_arg_name2, type(args.my_arg_name2))
```

After this change, the script will be supported in `blender-factory-engine`\.

You can also launch it with the following format:

```Plain Text
{BLENDER_ROOT}/{BLENDER_VER}/python/bin/python.exe -q --background --python -- --my_arg_name1 xxx --my_arg_name2 xxx --my_arg_name3 xxx
```

`-- ` acts as a separator between Blender arguments and Python arguments, and is supported by dictargs\.
