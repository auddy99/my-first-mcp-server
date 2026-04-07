package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Driver;
import com.uber.pojo.Ride;

public class NotificationService {
    public void notifyDriverAvailable(Driver driver, Ride ride) {
        System.out.println("Notified driver " + driver.getName() + " for ride " + ride.getId());
    }

    public void notifyCancellation(Driver driver, Ride ride) {
        System.out.println("Notified driver " + driver.getName() + " of cancellation for ride " + ride.getId());
    }

    public void notifyCancellation(Rider rider, Ride ride) {
        System.out.println("Notified rider " + rider.getName() + " of cancellation for ride " + ride.getId());
    }

    public void notifyPaymentSuccess(Rider rider, Ride ride) {
        System.out.println("Payment successful for " + rider.getName() + " for ride " + ride.getId());
    }

    public void notifyPaymentFinalized(Rider rider, Ride ride) {
        System.out.println("Payment finalized for " + rider.getName() + " for ride " + ride.getId());
    }

    public void sendMessageToDriver(Driver driver, String message) {
        System.out.println("To driver " + driver.getName() + ": " + message);
    }

    public void sendMessageToRider(Rider rider, String message) {
        System.out.println("To rider " + rider.getName() + ": " + message);
    }

    public void notifyRefund(Rider rider, Ride ride, double amount) {
        System.out.println("Refunded " + amount + " to " + rider.getName() + " for ride " + ride.getId());
    }

    public void notifySplitPayment(Rider rider, Ride ride, double split) {
        System.out.println("Rider " + rider.getName() + " split payment on ride " + ride.getId() + ", amount: " + split);
    }

    public void notifyRiderAccepted(Rider rider, Ride ride) {
        System.out.println("Rider " + rider.getName() + " has been accepted by driver for ride " + ride.getId());
    }

    public void notifyRideCompleted(Rider rider, Ride ride) {
        System.out.println("Ride completed for rider " + rider.getName() + " on ride " + ride.getId());
    }
}