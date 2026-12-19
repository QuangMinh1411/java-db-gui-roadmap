package com.example.week1.monday.GeometryManage;

public class ShapeDemo {
    public static void main(String[] args) {
        TwoDShape[] shapes = {
            new Triangle(6.0, 4.0),
            new Rectangle(5.0, 3.0),
            new Circle(4.0)
        };

        for (TwoDShape shape : shapes) {
            printInfo(shape);
        }

        printInfo(shapes[1], "Rectangle dimensions are shown using the superclass API.");
    }

    public static void printInfo(TwoDShape shape) {
        shape.showDim();
        System.out.printf("Area: %.2f%n%n", shape.area());
    }

    public static void printInfo(TwoDShape shape, String note) {
        System.out.println(note);
        printInfo(shape);
    }
}
