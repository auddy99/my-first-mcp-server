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

public class RiderController {
    private final RideService rideService;
    private final PaymentService paymentService;
    private final RatingService ratingService;
    private final NotificationService notificationService;

    public RiderController() {
        this.rideService = new RideService();
        this.paymentService = new PaymentService();
        this.ratingService = new RatingService();
        this.notificationService = new NotificationService();
    }

    public Ride requestRide(Rider rider, String pickup, String dropoff) {
        Ride ride = rideService.createRide(rider, pickup, dropoff);
        notificationService.notifyDriverAvailable(ride.getDriver(), ride);
        return ride;
    }

    public boolean cancelRide(Rider rider, Ride ride) {
        notificationService.notifyCancellation(ride.getDriver(), ride);
        return rideService.cancelRide(rider, ride);
    }

    public boolean payForRide(Rider rider, Ride ride, double amount) {
        boolean paid = paymentService.processPayment(rider, ride, amount);
        if (paid) {
            notificationService.notifyPaymentSuccess(rider, ride);
        }
        return paid;
    }

    public void rateDriver(Rider rider, Driver driver, int rating, String feedback) {
        ratingService.rateDriver(rider, driver, rating, feedback);
    }

    public List<Ride> getRecentRides(Rider rider) {
        return rideService.getRecentRides(rider);
    }

    public boolean updateProfile(Rider rider, String newDetails) {
        return rideService.updateRiderProfile(rider, newDetails);
    }

    public void contactDriver(Ride ride, String message) {
        notificationService.sendMessageToDriver(ride.getDriver(), message);
    }

    public String getRideStatus(Ride ride) {
        return rideService.getRideStatus(ride);
    }
}