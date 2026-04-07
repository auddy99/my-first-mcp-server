package com.uber.pojo;

import java.util.*;

public class Driver {
    private String name;
    private String currentLocation;
    private Vehicle vehicle;
    private String status;
    private final List<Integer> ratings = new ArrayList<>();
    private final List<String> feedbacks = new ArrayList<>();

    public Driver(String name, String currentLocation) {
        this.name = name;
        this.currentLocation = currentLocation;
        this.status = "AVAILABLE";
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getCurrentLocation() {
        return currentLocation;
    }

    public void setCurrentLocation(String location) {
        this.currentLocation = location;
    }

    public void addRating(int rating) {
        ratings.add(rating);
    }

    public List<Integer> getRatings() {
        return ratings;
    }

    public void addFeedback(String feedback) {
        feedbacks.add(feedback);
    }

    public List<String> getFeedbacks() {
        return feedbacks;
    }

    public void assignVehicle(Vehicle vehicle) {
        this.vehicle = vehicle;
    }

    public Vehicle getVehicle() {
        return vehicle;
    }

    public void setStatus(String status) {
        this.status = status;
    }

    public String getStatus() {
        return status;
    }
}