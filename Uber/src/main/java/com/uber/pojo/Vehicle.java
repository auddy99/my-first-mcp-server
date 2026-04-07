package com.uber.pojo;

public class Vehicle {
    private String make;
    private String model;
    private int year;
    private String licensePlate;
    private String details;
    private Object owner; // can be Rider or Driver

    public Vehicle(String make, String model, int year, String licensePlate) {
        this.make = make;
        this.model = model;
        this.year = year;
        this.licensePlate = licensePlate;
        this.details = "";
    }

    public String getMake() {
        return make;
    }

    public void setMake(String make) {
        this.make = make;
    }

    public String getModel() {
        return model;
    }

    public void setModel(String model) {
        this.model = model;
    }

    public int getYear() {
        return year;
    }

    public void setYear(int year) {
        this.year = year;
    }

    public String getLicensePlate() {
        return licensePlate;
    }

    public void setLicensePlate(String licensePlate) {
        this.licensePlate = licensePlate;
    }

    public String getDetails() {
        return details;
    }

    public void updateDetails(String details) {
        this.details = details;
    }

    public Object getOwner() {
        return owner;
    }

    public void assignOwner(Object owner) {
        this.owner = owner;
    }
}