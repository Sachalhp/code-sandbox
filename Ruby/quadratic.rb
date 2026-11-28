def quadratic(a, b, c)
  if a == 0
    puts "a must not be equal to zero"
  else
    delta = b**2 - 4*a*c

    if delta < 0
      puts "imaginary solutions aren't supported yet"
    elsif delta == 0
      x = -b / (2*a)
      puts x
    else
      x1 = (-b - Math.sqrt(delta)) / (2*a)
      x2 = (-b + Math.sqrt(delta)) / (2*a)
      puts x1
      puts x2
    end
  end
end
