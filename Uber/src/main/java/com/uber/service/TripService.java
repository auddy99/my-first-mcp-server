package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Driver;
import com.uber.pojo.Ride;

import java.util.*;

public class TripService {
    private final Map<Rider, Ride> activeTrips = new HashMap<>();
    private final Map<Rider, List<Ride>> tripHistory = new HashMap<>();
    private final Map<Ride, List<String>> tripLogs = new HashMap<>();

    public void startTrip(Rider rider, Driver driver, Ride ride) {
        activeTrips.put(rider, ride);
        ride.setDriver(driver);
        ride.setStatus("ONGOING");
        logTripEvent(ride, "Trip started");
    }

    public void endTrip(Rider rider, Ride ride) {
        activeTrips.remove(rider);
        tripHistory.computeIfAbsent(rider, r -> new ArrayList<>()).add(ride);
        ride.setStatus("COMPLETED");
        logTripEvent(ride, "Trip ended");
    }

    public Ride getActiveTrip(Rider rider) {
        return activeTrips.get(rider);
    }

    public List<Ride> getTripHistory(Rider rider) {
        return tripHistory.getOrDefault(rider, Collections.emptyList());
    }

    public void assignTrip(Driver driver, Ride ride) {
        ride.setDriver(driver);
        logTripEvent(ride, "Driver assigned");
    }

    public void unassignTrip(Driver driver, Ride ride) {
        if (ride.getDriver() == driver) {
            ride.setDriver(null);
            logTripEvent(ride, "Driver unassigned");
        }
    }

    public void updateTripStatus(Ride ride, String status) {
        ride.setStatus(status);
        logTripEvent(ride, "Status updated to: " + status);
    }

    public void logTripEvent(Ride ride, String event) {
        tripLogs.computeIfAbsent(ride, r -> new ArrayList<>()).add(event);
    }

    public void cancelTrip(Rider rider, Ride ride) {
        activeTrips.remove(rider);
        ride.setStatus("CANCELLED");
        logTripEvent(ride, "Trip cancelled");
    }
}