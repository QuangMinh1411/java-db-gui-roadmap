package com.example.week1.monday;

public class Contact extends BaseEntity {
    private String email;
    private String phoneNumber;

    public Contact(long id, String name, String email, String phoneNumber) {
        super(id, name);
        this.email = email;
        this.phoneNumber = phoneNumber;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getPhoneNumber() {
        return phoneNumber;
    }

    public void setPhoneNumber(String phoneNumber) {
        this.phoneNumber = phoneNumber;
    }

    @Override
    public String getDisplaySummary() {
        return "Contact: " + getName() + " | Email: " + email + " | Phone: " + phoneNumber;
    }
}
