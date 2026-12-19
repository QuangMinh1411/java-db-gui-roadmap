package com.example.week1.monday.GeometryManage;

public class Circle extends TwoDShape {
    public Circle(double diameter) {
        super(diameter, diameter, "Circle");
    }

    @Override
    public void setWidth(double diameter) {
        super.setWidth(diameter);
        super.setHeight(diameter);
    }

    @Override
    public void setHeight(double diameter) {
        super.setWidth(diameter);
        super.setHeight(diameter);
    }

    @Override
    public double area() {
        double diameter = getWidth();
        return Math.PI * diameter * diameter / 4.0;
    }
}
