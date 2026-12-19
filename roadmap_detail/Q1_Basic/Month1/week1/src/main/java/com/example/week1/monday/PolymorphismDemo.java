package com.example.week1.monday;

public class PolymorphismDemo {
    public static void main(String[] args) {
        BaseEntity[] entities = {
            new Contact(1L, "An Nguyen", "an@example.com", "0901234567"),
            new Note(2L, "Java study", "Review inheritance and dynamic dispatch.")
        };

        for (BaseEntity entity : entities) {
            System.out.println(entity.getDisplaySummary());
        }
    }
}
