package com.uber.service;

import com.uber.pojo.Rider;
import com.uber.pojo.Driver;
import com.uber.pojo.Ride;
import com.uber.service.NotificationService;

import java.util.*;

public class PaymentService {
    private final Map<Driver, Double> driverEarnings = new HashMap<>();
    private final Map<Rider, List<String>> riderPaymentMethods = new HashMap<>();
    private final NotificationService notificationService = new NotificationService();

    public boolean processPayment(Rider rider, Ride ride, double amount) {
        // Assume payment succeeds for this mockup
        driverEarnings.put(ride.getDriver(), driverEarnings.getOrDefault(ride.getDriver(), 0.0) + amount);
        notificationService.notifyPaymentSuccess(rider, ride);
        return true;
    }

    public void finalizePayment(Ride ride) {
        notificationService.notifyPaymentFinalized(ride.getRider(), ride);
    }

    public double getDriverEarnings(Driver driver) {
        return driverEarnings.getOrDefault(driver, 0.0);
    }

    public boolean issueRefund(Rider rider, Ride ride, double amount) {
        // For mock purposes, always succeed
        notificationService.notifyRefund(rider, ride, amount);
        return true;
    }

    public boolean splitPayment(Rider rider, Ride ride, List<Rider> coRiders, double totalAmount) {
        double split = totalAmount / (1 + coRiders.size());
        notificationService.notifySplitPayment(rider, ride, split);
        for (Rider coRider : coRiders) {
            notificationService.notifySplitPayment(coRider, ride, split);
        }
        return true;
    }

    public boolean addPaymentMethod(Rider rider, String method) {
        riderPaymentMethods.computeIfAbsent(rider, r -> new ArrayList<>()).add(method);
        return true;
    }

    public boolean removePaymentMethod(Rider rider, String method) {
        List<String> methods = riderPaymentMethods.get(rider);
        if (methods != null) {
            return methods.remove(method);
        }
        return false;
    }

    public List<String> getPaymentHistory(Rider rider) {
        // Mock: returns payment methods as dummy history
        return riderPaymentMethods.getOrDefault(rider, Collections.emptyList());
    }

    public boolean verifyPayment(Rider rider, Ride ride) {
        // Dummy verification
        return true;
    }
}