import dictargs

args = dictargs.init(
    dict(
        abc = "x"
    ),
)

print(args.abc)