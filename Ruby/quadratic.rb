def quadratic(a, b, c)
  raise ArgumentError, 'a must not be equal to 0' if a.zero?

  delta = b**2 - 4 * a * c
  raise ArgumentError, "imaginary solutions aren't implemented yet" if delta.negative?

  if delta.zero?
    x = -b / (2.0 * a)
    [x]
  else
    x1 = (- b - Math.sqrt(delta)) / (2.0 * a)
    x2 = (- b + Math.sqrt(delta)) / (2.0 * a)
    [x1, x2]
  end
end
