package Resource;

public class PayrollDemo {
    public static void main(String[] args) {
        Employee[] employees = {
            new Employee("An Nguyen", 1800),
            new Manager("Binh Tran", 2500, 400),
            new Developer("Chi Le", 2200, 12),
            new Executive("Dung Pham", 4000, 1000, 2500),
            new Developer("Giang Vo", 2100, 8)
        };

        for (Employee employee : employees) employee.raiseSalary(10);

        double totalPayroll = 0;
        System.out.println("PAYROLL REPORT");
        for (Employee employee : employees) {
            System.out.printf("%s | Total salary: %.2f%n", employee, employee.getSalary());
            totalPayroll += employee.getSalary();
        }
        System.out.printf("Company payroll: %.2f%n", totalPayroll);
    }
}
