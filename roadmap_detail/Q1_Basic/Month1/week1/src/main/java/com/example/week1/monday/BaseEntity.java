package com.example.week1.monday;

/**
 * Base class for entities with an identifier and a display name.
 */
public class BaseEntity {
    private long id;
    private String name;

    public BaseEntity() {
        this(0L, "");
    }

    public BaseEntity(long id) {
        this(id, "");
    }

    public BaseEntity(long id, String name) {
        this.id = id;
        this.name = name;
    }

    public long getId() {
        return id;
    }

    public void setId(long id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getDisplaySummary() {
        return "Entity #" + id + ": " + name;
    }
}
