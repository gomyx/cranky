# cranky

Clock page CLK2612251830A, published 2026-12-25 18:30 UTC.

Gear numbers printed on a shifter say little until they are turned into ground covered.

`cranky` is a tiny tool that reports the metres a bicycle travels per turn of the pedals and then exits.

## Behaviour

`cranky` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

## Table

These figures came out of `cranky.py` itself, holding wheel_mm at 670.

| chainring | cog | cranky says |
|---|---|---|
| 30 | 11 | 5.74 metres per turn |
| 30 | 14 | 4.51 metres per turn |
| 30 | 17 | 3.71 metres per turn |
| 30 | 21 | 3.01 metres per turn |
| 30 | 28 | 2.26 metres per turn |
| 34 | 11 | 6.51 metres per turn |
| 34 | 14 | 5.11 metres per turn |
| 34 | 17 | 4.21 metres per turn |
| 34 | 21 | 3.41 metres per turn |
| 34 | 28 | 2.56 metres per turn |
| 39 | 11 | 7.46 metres per turn |
| 39 | 14 | 5.86 metres per turn |
| 39 | 17 | 4.83 metres per turn |
| 39 | 21 | 3.91 metres per turn |
| 39 | 28 | 2.93 metres per turn |
| 46 | 11 | 8.8 metres per turn |
| 46 | 14 | 6.92 metres per turn |
| 46 | 17 | 5.7 metres per turn |
| 46 | 21 | 4.61 metres per turn |
| 46 | 28 | 3.46 metres per turn |
| 52 | 11 | 9.95 metres per turn |
| 52 | 14 | 7.82 metres per turn |
| 52 | 17 | 6.44 metres per turn |
| 52 | 21 | 5.21 metres per turn |
| 52 | 28 | 3.91 metres per turn |

## From Python

Inside a program, `cranky.calc` hands back a value without the label:

```python
>>> from cranky import calc
>>> calc(39.0, 17.0, 670.0)
4.83
```

## Notes

The wheel size is the outside diameter with the tyre on. Soft tyres roll a touch shorter than the figure shown.

## Usage

One call of `cranky` looks like this:

```sh
python3 cranky.py 39 17 670
```

You should see this from `cranky`:

```
4.83 metres per turn
```

Pass chainring, cog, wheel_mm, in that sequence, each as a number.

## Code

The listing for `cranky.py` in full:

```python
#!/usr/bin/env python3
"""cranky: metres a bicycle travels per turn of the pedals."""
import sys
from math import pi


def calc(chainring, cog, wheel_mm):
    """cranky takes chainring, cog, wheel_mm."""
    return round(chainring/cog*wheel_mm*pi/1000, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: cranky.py chainring cog wheel_mm")
    cranky_in = [float(x) for x in sys.argv[1:]]
    print(calc(*cranky_in), "metres per turn")
```
## Sample calls

Here is `cranky` at a shell prompt, one call per grid row.

```console
$ python3 cranky.py 30 11 670
5.74 metres per turn
$ python3 cranky.py 30 14 670
4.51 metres per turn
$ python3 cranky.py 30 17 670
3.71 metres per turn
$ python3 cranky.py 30 21 670
3.01 metres per turn
$ python3 cranky.py 30 28 670
2.26 metres per turn
$ python3 cranky.py 34 11 670
6.51 metres per turn
$ python3 cranky.py 34 14 670
5.11 metres per turn
$ python3 cranky.py 34 17 670
4.21 metres per turn
$ python3 cranky.py 34 21 670
3.41 metres per turn
$ python3 cranky.py 34 28 670
2.56 metres per turn
$ python3 cranky.py 39 11 670
7.46 metres per turn
$ python3 cranky.py 39 14 670
5.86 metres per turn
$ python3 cranky.py 39 17 670
4.83 metres per turn
$ python3 cranky.py 39 21 670
3.91 metres per turn
$ python3 cranky.py 39 28 670
2.93 metres per turn
$ python3 cranky.py 46 11 670
8.8 metres per turn
$ python3 cranky.py 46 14 670
6.92 metres per turn
$ python3 cranky.py 46 17 670
5.7 metres per turn
$ python3 cranky.py 46 21 670
4.61 metres per turn
$ python3 cranky.py 46 28 670
3.46 metres per turn
$ python3 cranky.py 52 11 670
9.95 metres per turn
$ python3 cranky.py 52 14 670
7.82 metres per turn
$ python3 cranky.py 52 17 670
6.44 metres per turn
$ python3 cranky.py 52 21 670
5.21 metres per turn
$ python3 cranky.py 52 28 670
3.91 metres per turn
```

