# tally command line

```
usage: tally [-h] [--file FILE] {add,list} ...

A tiny expense tracker.

positional arguments:
  {add,list}
    add        add an expense
    list       list every expense

options:
  -h, --help   show this help message and exit
  --file FILE  expenses file
```

## add

```
usage: tally add [-h] --date DATE --amount AMOUNT --description DESCRIPTION

options:
  -h, --help            show this help message and exit
  --date DATE
  --amount AMOUNT
  --description DESCRIPTION
```

## list

```
usage: tally list [-h]

options:
  -h, --help  show this help message and exit
```
