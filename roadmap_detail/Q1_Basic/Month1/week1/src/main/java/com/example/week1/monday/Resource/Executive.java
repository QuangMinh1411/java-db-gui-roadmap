package Resource;

public final class Executive extends Manager {
    private double stockOptions;

    public Executive(String name, double salary, double bonus, double stockOptions) {
        super(name, salary, bonus);
        setStockOptions(stockOptions);
    }

    public void setStockOptions(double stockOptions) {
        this.stockOptions = requireAmount(stockOptions, "stockOptions");
    }

    public double getStockOptions() { return stockOptions; }

    @Override
    public String toString() {
        return "Executive{" + super.toString() + ", stockOptions=" + stockOptions + '}';
    }
}
