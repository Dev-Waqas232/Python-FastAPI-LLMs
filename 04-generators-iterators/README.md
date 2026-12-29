## Generators and Iterators

### Iterators

- **Iterable**: Anything that can be iterated on (e.g lists)
- **Finite vs Infinite Iterations**: Iterations using for is usually finite ( since it has an ending range ) while iteration using the while loop are usually inifinite.
- **Iterator**: Object that allows iteration over collection of data such as lists, tuples, dictionary and sets. It takes care of two things automatically i.e:
  1. Returning data from the container, one item at a time
  2. Keeping track of the current and visited items

- **Python Iterator Protocol**: Iterators must have these two methods:
  1. **iter**(): Initializes an iterator and return the iterator object ( self )
  2. **next**(): Iterate over the iterator, returns next value in data container
  - To stop an iterator, StopIteration exception is required to be raised, it acts like a break in a loop but in this case, it has to be in the end of the data container

### Generators

- Yields one value at a time from a large dataset, hence making it memory efficient
- At the end of the iterations, it raises StopIteration exception if it is being called manually using next(), and if its being used with the for loop, for loop takes the exception as a signal to break the loop
