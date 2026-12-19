package Resource;

public class Manager extends Employee {
    private double bonus;

    public Manager(String name, double salary, double bonus) {
        super(name, salary);
        setBonus(bonus);
    }

    public void setBonus(double bonus) { this.bonus = requireAmount(bonus, "bonus"); }
    public double getBonus() { return bonus; }

    @Override
    public double getSalary() { return super.getSalary() + bonus; }

    @Override
    public String toString() { return "Manager{" + super.toString() + ", bonus=" + bonus + '}'; }
}
