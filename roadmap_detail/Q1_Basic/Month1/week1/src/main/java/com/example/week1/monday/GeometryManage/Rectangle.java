package com.example.week1.monday.GeometryManage;

public class Rectangle extends TwoDShape {
    public Rectangle(double width, double height) {
        super(width, height, "Rectangle");
    }

    @Override
    public double area() {
        return getWidth() * getHeight();
    }
}
