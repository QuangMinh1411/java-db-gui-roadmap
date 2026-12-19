# HR & Payroll System

Plain Java console project for item 10 of `Fundamental Programming.md`. This package has no Maven or Gradle configuration and depends only on the Java standard library.

## Specifications

- `Employee` has a unique ID, name, base salary, and hire date. A static initializer sets the first ID to `1000`; an instance initializer assigns and advances the ID.
- `Employee` provides overloaded constructors, `raiseSalary`, getters, and a readable `toString`.
- `Manager` adds a bonus and overrides `getSalary()` to return base salary plus bonus.
- `Developer` adds overtime hours and overrides `getSalary()` to include overtime pay. `OT_RATE` is set to `50.0` per hour because the exercise does not specify a rate.
- `Executive` is `final`, extends `Manager`, and stores stock options.
- `PayrollDemo` creates five employees covering all four classes, raises each salary by 10%, prints a detailed report, and totals the payroll using polymorphic calls through `Employee[]`.

## Business rules

1. Names and hire dates are required; names cannot be blank.
2. Base salary, manager bonus, and stock options must be finite and non-negative. Zero is allowed.
3. A raise percentage must be finite and non-negative. An increase that overflows to infinity is rejected without changing base salary.
4. Developer overtime hours must be non-negative. Overtime pay equals `hours * OT_RATE`.
5. Reported salary for a manager or executive is base salary plus bonus. Developer salary is base salary plus overtime pay. Stock options are informational and are not included in payroll salary.
6. IDs are unique within one running JVM and begin at 1000; they reset when the application starts again.

## Compile and run

From this `Resource` directory, use the JDK directly:

```sh
javac -d out *.java
java -cp out Resource.PayrollDemo
```
