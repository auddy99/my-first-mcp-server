package com.uber.controller;

import com.uber.service.RideService;
import com.uber.service.PaymentService;
import com.uber.service.RatingService;
import com.uber.service.NotificationService;
import com.uber.pojo.Rider;
import com.uber.pojo.Ride;
import com.uber.pojo.Driver;
import com.uber.pojo.Vehicle;

import java.util.List;

public class DriverController {
    private final RideService rideService;
    private final PaymentService paymentService;
    private final RatingService ratingService;
    private final NotificationService notificationService;

    public DriverController() {
        this.rideService = new RideService();
        this.paymentService = new PaymentService();
        this.ratingService = new RatingService();
        this.notificationService = new NotificationService();
    }

    public boolean acceptRide(Driver driver, Ride ride) {
        boolean accepted = rideService.assignDriverToRide(driver, ride);
        if (accepted) {
            notificationService.notifyRiderAccepted(ride.getRider(), ride);
        }
        return accepted;
    }

    public void completeRide(Driver driver, Ride ride) {
        rideService.completeRide(driver, ride);
        paymentService.finalizePayment(ride);
        notificationService.notifyRideCompleted(ride.getRider(), ride);
    }

    public boolean cancelRide(Driver driver, Ride ride) {
        notificationService.notifyCancellation(ride.getRider(), ride);
        return rideService.cancelRideByDriver(driver, ride);
    }

    public List<Ride> getMyRides(Driver driver) {
        return rideService.getRidesByDriver(driver);
    }

    public double getEarnings(Driver driver) {
        return paymentService.getDriverEarnings(driver);
    }

    public boolean updateStatus(Driver driver, String newStatus) {
        return rideService.updateDriverStatus(driver, newStatus);
    }

    public void rateRider(Driver driver, Rider rider, int rating, String feedback) {
        ratingService.rateRider(driver, rider, rating, feedback);
    }

    public boolean updateVehicleInfo(Driver driver, Vehicle vehicle, String details) {
        return rideService.updateVehicleInfo(driver, vehicle, details);
    }

    public void respondToMessage(Ride ride, String message) {
        notificationService.sendMessageToRider(ride.getRider(), message);
    }
}