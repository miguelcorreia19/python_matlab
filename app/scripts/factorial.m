function [fact] = factorial(n)
  % Returns n! (n factorial)
  fact = 1;
  for i = 1:n
    fact = fact * i;
  end
end
