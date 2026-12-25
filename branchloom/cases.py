"""Original, finite educational programs. The generator receives only a Probe."""

import math
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class Case:
    category: str
    source: str
    old: str
    new: str
    oracle: Callable

    @property
    def changed(self):
        assert self.source.count(self.old) == 1
        return self.source.replace(self.old, self.new)

    def manifest(self):
        return dict(
            category=self.category,
            **{
                k: sha256(v.encode()).hexdigest()
                for k, v in [("control", self.source), ("revision", self.changed)]
            },
        )


def wallet(xs):
    balance = 0
    for x in xs:
        balance = max(0, balance + x)
    return balance


def counter(xs):
    last = max((i for i, v in enumerate(xs) if v < 0), default=-1)
    return sum(xs[last + 1 :])


CASES = {
    "gate": Case(
        "boundary",
        """def gate(x:int):
 if x>=42:
  return True
 return False""",
        ">=",
        ">",
        lambda x: x > 41,
    ),
    "compare": Case(
        "comparison",
        """def compare(x:int,y:int):
 if x<y:
  return -1
 if x==y:
  return 0
 return 1""",
        "<",
        "<=",
        lambda x, y: (x > y) - (x < y),
    ),
    "reset": Case(
        "state",
        """def reset(xs:list[int]):
 total=0
 for x in xs:
  if x<0:
   total=0
  else:
   total+=x
 return total""",
        "total=0\n  else",
        "total+=0\n  else",
        counter,
    ),
    "digits": Case(
        "parsing",
        """def digits(s:str):
 if not s.isdigit():
  return -1
 if len(s)>1 and s[0]=='0':
  return -1
 return int(s)""",
        "len(s)>1",
        "len(s)>2",
        lambda s: int(s) if s.isdigit() and str(int(s)) == s else -1,
    ),
    "divide": Case(
        "exception",
        """def divide(x:int,y:int):
 try:
  return x//y
 except ZeroDivisionError:
  return 0""",
        "return 0",
        "return 1",
        lambda x, y: x // y if y else 0,
    ),
    "unique": Case(
        "ordering",
        """def unique(xs:list[int]):
 out=[]
 for x in sorted(xs):
  if not out or out[-1]!=x:
   out.append(x)
 return out""",
        "out[-1]!=x",
        "out[-1]<=x",
        lambda xs: sorted(set(xs)),
    ),
    "ceil": Case(
        "arithmetic",
        """def ceil(x:int):
 if x<0:
  return -((-x)//4)
 return (x+3)//4""",
        "-((-x)//4)",
        "x//4",
        lambda x: math.ceil(x / 4),
    ),
    "field": Case(
        "parsing",
        """def field(s:str):
 for i in range(len(s)):
  if s[i]==':':
   return s[:i]
 return s""",
        "s[:i]",
        "s[:i+1]",
        lambda s: s.partition(":")[0],
    ),
    "wallet": Case(
        "state",
        """def wallet(xs:list[int]):
 v=0
 for x in xs:
  v+=x
  if v<0:
   v=0
 return v""",
        "v=0\n return",
        "v=1\n return",
        wallet,
    ),
    "wrap": Case(
        "arithmetic",
        """def wrap(x:int,y:int):
 if y<=0:
  return 0
 if x<0:
  return (y-((-x)%y))%y
 return x%y""",
        "(y-((-x)%y))%y",
        "(-x)%y",
        lambda x, y: x % y if y > 0 else 0,
    ),
}
