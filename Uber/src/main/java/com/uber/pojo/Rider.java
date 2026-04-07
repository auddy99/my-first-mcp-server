package com.uber.pojo;

import java.util.*;

public class Rider {
    private String name;
    private String currentLocation;
    private Vehicle vehicle;
    private final List<Integer> ratings = new ArrayList<>();
    private final List<String> feedbacks = new ArrayList<>();
    private String profile;

    public Rider(String name, String currentLocation) {
        this.name = name;
        this.currentLocation = currentLocation;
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

    public void updateProfile(String newProfile) {
        this.profile = newProfile;
    }

    public String getProfile() {
        return profile;
    }

    public void assignVehicle(Vehicle vehicle) {
        this.vehicle = vehicle;
    }

    public Vehicle getVehicle() {
        return vehicle;
    }
}