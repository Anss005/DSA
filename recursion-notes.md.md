What is recursion?  
Recursion is a process where a function solves a problem by calling itself until a base condition is satisfied.

#Without a proper stopping point, recursion runs endlessly, fills up the call stack, and crashes the program with a stack overflow (segmentation fault).  
No stopping condition → infinite recursion → stack overflow → segmentation fault.

What is base condition?  
A base condition is a condition in a recursive function that stops further recursive calls. When the base condition is satisfied, the function returns a value instead of calling itself again, preventing infinite recursion and stack overflow.  
Example>

```
 int factorial(int n) {

   if (n == 0)          // base condition

       return 1;

   else

       return n * factorial(n - 1);

}
```

What is a recursion tree?  
A recursion tree is a tree-like diagram that represents how a recursive function breaks a problem into subproblems at each recursive call.

Each node = one function call  
Each level = one step deeper in recursion

Example

```

def fact(n):
    if n == 1:          # base case
        return 1
    return n * fact(n-1)

```

This is how it will look in recursion tree.

```

  fact(4)
 |
fact(3)
 |
fact(2)
 |
fact(1)

```

when base conditon is met it will return
