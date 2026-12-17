function [fib] = fibonacci(n)
  % Returns the first n numbers of the Fibonacci series
  fib = ones(1, n);
  for k = 3:n
    fib(k) = fib(k-1) + fib(k-2);
  end
end
