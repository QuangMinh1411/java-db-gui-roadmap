package com.example.week1.monday.GeometryManage;

public class Triangle extends TwoDShape {
    public Triangle(double base, double height) {
        super(base, height, "Triangle");
    }

    @Override
    public double area() {
        return getWidth() * getHeight() / 2.0;
    }
}
