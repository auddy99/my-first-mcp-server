package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Ride;
import com.uber.pojo.Driver;
import com.uber.pojo.Vehicle;

import java.util.*;

public class RideService {
    private final Map<Rider, List<Ride>> riderRides = new HashMap<>();
    private final Map<Driver, List<Ride>> driverRides = new HashMap<>();

    public Ride createRide(Rider rider, String pickup, String dropoff) {
        Ride ride = new Ride(rider, pickup, dropoff);
        riderRides.computeIfAbsent(rider, k -> new ArrayList<>()).add(ride);
        return ride;
    }

    public boolean cancelRide(Rider rider, Ride ride) {
        List<Ride> rides = riderRides.getOrDefault(rider, Collections.emptyList());
        return rides.remove(ride);
    }

    public List<Ride> getRecentRides(Rider rider) {
        return riderRides.getOrDefault(rider, Collections.emptyList());
    }

    public String getRideStatus(Ride ride) {
        return ride.getStatus();
    }

    public boolean assignDriverToRide(Driver driver, Ride ride) {
        ride.setDriver(driver);
        driverRides.computeIfAbsent(driver, k -> new ArrayList<>()).add(ride);
        ride.setStatus("ASSIGNED");
        return true;
    }

    public void completeRide(Driver driver, Ride ride) {
        ride.setStatus("COMPLETED");
        driverRides.getOrDefault(driver, new ArrayList<>()).remove(ride);
        riderRides.getOrDefault(ride.getRider(), new ArrayList<>()).remove(ride);
    }

    public boolean updateRiderProfile(Rider rider, String newDetails) {
        rider.updateProfile(newDetails);
        return true;
    }

    public List<Ride> getRidesByDriver(Driver driver) {
        return driverRides.getOrDefault(driver, Collections.emptyList());
    }

    public boolean cancelRideByDriver(Driver driver, Ride ride) {
        List<Ride> rides = driverRides.getOrDefault(driver, Collections.emptyList());
        if (rides.remove(ride)) {
            ride.setStatus("CANCELLED_BY_DRIVER");
            return true;
        }
        return false;
    }

    public boolean updateDriverStatus(Driver driver, String status) {
        driver.setStatus(status);
        return true;
    }

    public boolean updateVehicleInfo(Driver driver, Vehicle vehicle, String details) {
        vehicle.updateDetails(details);
        driver.assignVehicle(vehicle);
        return true;
    }
}