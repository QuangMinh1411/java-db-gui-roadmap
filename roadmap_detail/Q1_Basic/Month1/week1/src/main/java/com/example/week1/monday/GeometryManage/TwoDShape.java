package com.example.week1.monday.GeometryManage;

public class TwoDShape {
    private double width;
    private double height;
    private String name;

    public TwoDShape() {
        this(0.0, 0.0, "Shape");
    }

    public TwoDShape(double width, double height, String name) {
        this.width = requireValidDimension(width, "width");
        this.height = requireValidDimension(height, "height");
        this.name = requireValidName(name);
    }

    public double getWidth() {
        return width;
    }

    public void setWidth(double width) {
        this.width = requireValidDimension(width, "width");
    }

    public double getHeight() {
        return height;
    }

    public void setHeight(double height) {
        this.height = requireValidDimension(height, "height");
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = requireValidName(name);
    }

    public double area() {
        return width * height;
    }

    public void showDim() {
        System.out.printf("%s (width: %.2f, height: %.2f)%n", name, width, height);
    }

    private static double requireValidDimension(double dimension, String fieldName) {
        if (!Double.isFinite(dimension) || dimension < 0.0) {
            throw new IllegalArgumentException(fieldName + " must be finite and non-negative");
        }
        return dimension;
    }

    private static String requireValidName(String name) {
        if (name == null || name.isBlank()) {
            throw new IllegalArgumentException("name must not be null or blank");
        }
        return name;
    }
}
