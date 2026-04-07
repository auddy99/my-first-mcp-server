package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Driver;
import com.uber.pojo.Ride;

import java.util.*;

public class LocationService {
    public double calculateDistance(String from, String to) {
        // Dummy implementation
        return Math.abs(from.hashCode() - to.hashCode()) % 50 + 1;
    }

    public String fetchCurrentLocation(Rider rider) {
        return rider.getCurrentLocation();
    }

    public String fetchCurrentLocation(Driver driver) {
        return driver.getCurrentLocation();
    }

    public void updateLocation(Rider rider, String newLocation) {
        rider.setCurrentLocation(newLocation);
    }

    public void updateLocation(Driver driver, String newLocation) {
        driver.setCurrentLocation(newLocation);
    }

    public List<Driver> findNearbyDrivers(String location) {
        // Mock: returns empty list for now
        return new ArrayList<>();
    }

    public String getRoute(String from, String to) {
        return "Route from " + from + " to " + to;
    }

    public int estimateETA(String from, String to) {
        return (int) calculateDistance(from, to) * 2;
    }

    public String geocodeAddress(String address) {
        return "Geo:" + address.hashCode();
    }

    public String reverseGeocode(String geocode) {
        return "Address for geo " + geocode;
    }

    public void trackRide(Ride ride) {
        // Dummy implementation
        System.out.println("Tracking ride " + ride.getId());
    }
}