namespace Demo

/-- Clamp `x` into the interval between `lo` and `hi`, accepting the bounds in either order. -/
def clamp (lo hi x : Nat) : Nat :=
  max (min lo hi) (min (max lo hi) x)

end Demo
