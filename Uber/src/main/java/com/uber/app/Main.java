package com.uber.app;

import com.uber.controller.RiderController;
import com.uber.controller.DriverController;
import com.uber.pojo.Rider;
import com.uber.pojo.Driver;
import com.uber.pojo.Vehicle;
import com.uber.pojo.Ride;

public class Main {
    public static void main(String[] args) {
        Rider rider = new Rider("Alice", "Central Park");
        Driver driver = new Driver("Bob", "Downtown");
        Vehicle v = new Vehicle("Toyota", "Camry", 2017, "AB123CD");
        driver.assignVehicle(v);

        RiderController riderController = new RiderController();
        DriverController driverController = new DriverController();

        Ride ride = riderController.requestRide(rider, "Central Park", "Museum");
        driverController.acceptRide(driver, ride);

        riderController.payForRide(rider, ride, 22.5);
        riderController.contactDriver(ride, "I'll be waiting by the south gate.");

        driverController.completeRide(driver, ride);

        riderController.rateDriver(rider, driver, 5, "Great driver!");
        driverController.rateRider(driver, rider, 5, "Friendly passenger!");

        System.out.println("Ride status: " + riderController.getRideStatus(ride));
        System.out.println("Driver earnings: " + driverController.getEarnings(driver));
        System.out.println("Rider feedback: " + rider.getFeedbacks());
        System.out.println("Driver rating: " + driver.getRatings());
    }
}