package com.example.week1.monday;

public class Note extends BaseEntity {
    private String content;

    public Note(long id, String title, String content) {
        super(id, title);
        this.content = content;
    }

    public String getContent() {
        return content;
    }

    public void setContent(String content) {
        this.content = content;
    }

    @Override
    public String getDisplaySummary() {
        return "Note: " + getName() + " | " + content;
    }
}
