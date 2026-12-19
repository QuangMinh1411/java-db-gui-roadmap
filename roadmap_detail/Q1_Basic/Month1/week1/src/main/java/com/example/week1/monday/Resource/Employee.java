package Resource;

import java.time.LocalDate;
import java.util.Objects;

public class Employee {
    private static int nextId;

    static {
        nextId = 1000;
    }

    private int id;
    private String name;
    private double salary;
    private LocalDate hireDay;

    {
        id = nextId++;
    }

    public Employee(String name, double salary, LocalDate hireDay) {
        this.name = requireName(name);
        this.salary = requireAmount(salary, "salary");
        this.hireDay = Objects.requireNonNull(hireDay, "hireDay cannot be null");
    }

    public Employee(String name, double salary) {
        this(name, salary, LocalDate.now());
    }

    public int getId() { return id; }
    public String getName() { return name; }
    public double getSalary() { return salary; }
    public LocalDate getHireDay() { return hireDay; }

    public void raiseSalary(double percent) {
        if (!Double.isFinite(percent) || percent < 0) {
            throw new IllegalArgumentException("percent must be finite and non-negative");
        }
        double adjustedSalary = salary * (1.0 + percent / 100.0);
        if (!Double.isFinite(adjustedSalary)) {
            throw new IllegalArgumentException("salary increase is too large");
        }
        salary = adjustedSalary;
    }

    protected static String requireName(String name) {
        if (name == null || name.isBlank()) {
            throw new IllegalArgumentException("name must not be null or blank");
        }
        return name;
    }

    protected static double requireAmount(double amount, String field) {
        if (!Double.isFinite(amount) || amount < 0) {
            throw new IllegalArgumentException(field + " must be finite and non-negative");
        }
        return amount;
    }

    @Override
    public String toString() {
        return "Employee{id=" + id + ", name='" + name + "', salary=" + getSalary()
                + ", hireDay=" + hireDay + '}';
    }
}
