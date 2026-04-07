package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Driver;

import java.util.*;

public class RatingService {
    private final Map<Driver, List<Integer>> driverRatings = new HashMap<>();
    private final Map<Rider, List<Integer>> riderRatings = new HashMap<>();
    private final Map<Driver, List<String>> driverFeedbacks = new HashMap<>();
    private final Map<Rider, List<String>> riderFeedbacks = new HashMap<>();

    public void rateDriver(Rider rider, Driver driver, int rating, String feedback) {
        driverRatings.computeIfAbsent(driver, d -> new ArrayList<>()).add(rating);
        driverFeedbacks.computeIfAbsent(driver, d -> new ArrayList<>()).add(feedback);
        driver.addRating(rating);
        driver.addFeedback(feedback);
    }

    public void rateRider(Driver driver, Rider rider, int rating, String feedback) {
        riderRatings.computeIfAbsent(rider, r -> new ArrayList<>()).add(rating);
        riderFeedbacks.computeIfAbsent(rider, r -> new ArrayList<>()).add(feedback);
        rider.addRating(rating);
        rider.addFeedback(feedback);
    }

    public double getDriverRating(Driver driver) {
        List<Integer> ratings = driverRatings.getOrDefault(driver, Collections.emptyList());
        return ratings.stream().mapToInt(Integer::intValue).average().orElse(0.0);
    }

    public double getRiderRating(Rider rider) {
        List<Integer> ratings = riderRatings.getOrDefault(rider, Collections.emptyList());
        return ratings.stream().mapToInt(Integer::intValue).average().orElse(0.0);
    }

    public void addDriverFeedback(Driver driver, String feedback) {
        driverFeedbacks.computeIfAbsent(driver, d -> new ArrayList<>()).add(feedback);
        driver.addFeedback(feedback);
    }

    public void addRiderFeedback(Rider rider, String feedback) {
        riderFeedbacks.computeIfAbsent(rider, r -> new ArrayList<>()).add(feedback);
        rider.addFeedback(feedback);
    }

    public List<String> getDriverFeedbacks(Driver driver) {
        return driverFeedbacks.getOrDefault(driver, Collections.emptyList());
    }

    public List<String> getRiderFeedbacks(Rider rider) {
        return riderFeedbacks.getOrDefault(rider, Collections.emptyList());
    }
}