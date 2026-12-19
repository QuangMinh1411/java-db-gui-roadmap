package Resource;

public class Developer extends Employee {
    public static final double OT_RATE = 50.0;
    private int overtimeHours;

    public Developer(String name, double salary, int overtimeHours) {
        super(name, salary);
        setOvertimeHours(overtimeHours);
    }

    public void setOvertimeHours(int hours) {
        if (hours < 0) throw new IllegalArgumentException("overtimeHours must be non-negative");
        overtimeHours = hours;
    }

    public int getOvertimeHours() { return overtimeHours; }

    @Override
    public double getSalary() { return super.getSalary() + overtimeHours * OT_RATE; }

    @Override
    public String toString() {
        return "Developer{" + super.toString() + ", overtimeHours=" + overtimeHours + '}';
    }
}
