# Uber Controller Methods

## DriverController

- public DriverController()

  ```mermaid
  graph TD
      DriverController --> rideService
      DriverController --> paymentService
      DriverController --> ratingService
      DriverController --> notificationService
      rideService --> [LEAF]
      paymentService --> [LEAF]
      ratingService --> [LEAF]
      notificationService --> [LEAF]
  ```
- public boolean acceptRide(Driver driver, Ride ride)

  ```mermaid
  graph TD
      acceptRide --> rideService.assignDriverToRide
      acceptRide --> notificationService.notifyRiderAccepted

      rideService.assignDriverToRide --> ride.setDriver
      rideService.assignDriverToRide --> driverRides.computeIfAbsent
      rideService.assignDriverToRide --> ride.setStatus

      ride.setDriver --> [LEAF]
      driverRides.computeIfAbsent --> [LEAF]
      ride.setStatus --> [LEAF]
      notificationService.notifyRiderAccepted --> System.out.println
  ```
- public void completeRide(Driver driver, Ride ride)

  ```mermaid
  graph TD
      completeRide --> rideService.completeRide
      completeRide --> paymentService.finalizePayment
      completeRide --> notificationService.notifyRideCompleted

      rideService.completeRide --> ride.setStatus
      rideService.completeRide --> driverRides.getOrDefault
      rideService.completeRide --> driverRides.remove
      rideService.completeRide --> riderRides.getOrDefault
      rideService.completeRide --> riderRides.remove

      paymentService.finalizePayment --> notificationService.notifyPaymentFinalized

      notificationService.notifyRideCompleted --> System.out.println
      notificationService.notifyPaymentFinalized --> System.out.println
      ride.setStatus --> [LEAF]
      driverRides.remove --> [LEAF]
      riderRides.remove --> [LEAF]
  ```
- public boolean cancelRide(Driver driver, Ride ride)

  ```mermaid
  graph TD
      cancelRide --> notificationService.notifyCancellation
      cancelRide --> rideService.cancelRideByDriver

      notificationService.notifyCancellation --> System.out.println

      rideService.cancelRideByDriver --> driverRides.getOrDefault
      rideService.cancelRideByDriver --> driverRides.remove
      rideService.cancelRideByDriver --> ride.setStatus
      rideService.cancelRideByDriver --> [LEAF]
      driverRides.getOrDefault --> [LEAF]
      driverRides.remove --> [LEAF]
      ride.setStatus --> [LEAF]
  ```
- public List<Ride> getMyRides(Driver driver)

  ```mermaid
  graph TD
      getMyRides --> rideService.getRidesByDriver
      rideService.getRidesByDriver --> driverRides.getOrDefault
      driverRides.getOrDefault --> [LEAF]
  ```
- public double getEarnings(Driver driver)

  ```mermaid
  graph TD
      getEarnings --> paymentService.getDriverEarnings
      paymentService.getDriverEarnings --> driverEarnings.getOrDefault
      driverEarnings.getOrDefault --> [LEAF]
  ```
- public boolean updateStatus(Driver driver, String newStatus)

  ```mermaid
  graph TD
      updateStatus --> rideService.updateDriverStatus
      rideService.updateDriverStatus --> driver.setStatus
      driver.setStatus --> [LEAF]
  ```
- public void rateRider(Driver driver, Rider rider, int rating, String feedback)

  ```mermaid
  graph TD
      rateRider --> ratingService.rateRider
      ratingService.rateRider --> riderRatings.computeIfAbsent
      riderRatings.computeIfAbsent --> [LEAF]
  ```
- public boolean updateVehicleInfo(Driver driver, Vehicle vehicle, String details)

  ```mermaid
  graph TD
      updateVehicleInfo --> rideService.updateVehicleInfo
      rideService.updateVehicleInfo --> vehicle.updateDetails
      rideService.updateVehicleInfo --> driver.assignVehicle
      vehicle.updateDetails --> [LEAF]
      driver.assignVehicle --> [LEAF]
  ```
- public void respondToMessage(Ride ride, String message)

  ```mermaid
  graph TD
      respondToMessage --> notificationService.sendMessageToRider
      notificationService.sendMessageToRider --> System.out.println
  ```

## RiderController

- public RiderController()

  ```mermaid
  graph TD
      RiderController --> rideService
      RiderController --> paymentService
      RiderController --> ratingService
      RiderController --> notificationService
      rideService --> [LEAF]
      paymentService --> [LEAF]
      ratingService --> [LEAF]
      notificationService --> [LEAF]
  ```
- public Ride requestRide(Rider rider, String pickup, String dropoff)

  ```mermaid
  graph TD
      requestRide --> rideService.createRide
      requestRide --> notificationService.notifyDriverAvailable

      rideService.createRide --> new Ride
      rideService.createRide --> riderRides.computeIfAbsent

      new Ride --> [LEAF]
      riderRides.computeIfAbsent --> [LEAF]
      notificationService.notifyDriverAvailable --> System.out.println
  ```
- public boolean cancelRide(Rider rider, Ride ride)

  ```mermaid
  graph TD
      cancelRide --> notificationService.notifyCancellation
      cancelRide --> rideService.cancelRide

      notificationService.notifyCancellation --> System.out.println

      rideService.cancelRide --> riderRides.getOrDefault
      rideService.cancelRide --> rides.remove
      riderRides.getOrDefault --> [LEAF]
      rides.remove --> [LEAF]
  ```
- public boolean payForRide(Rider rider, Ride ride, double amount)

  ```mermaid
  graph TD
      payForRide --> paymentService.processPayment

      paymentService.processPayment --> driverEarnings.put
      paymentService.processPayment --> driverEarnings.getOrDefault
      paymentService.processPayment --> ride.getDriver
      paymentService.processPayment --> notificationService.notifyPaymentSuccess

      driverEarnings.put --> [LEAF]
      driverEarnings.getOrDefault --> [LEAF]
      ride.getDriver --> [LEAF]
      notificationService.notifyPaymentSuccess --> System.out.println
  ```
- public void rateDriver(Rider rider, Driver driver, int rating, String feedback)

  ```mermaid
  graph TD
      rateDriver --> ratingService.rateDriver

      ratingService.rateDriver --> driverRatings.computeIfAbsent
      driverRatings.computeIfAbsent --> [LEAF]
  ```
- public List<Ride> getRecentRides(Rider rider)

  ```mermaid
  graph TD
      getRecentRides --> rideService.getRecentRides
      rideService.getRecentRides --> riderRides.getOrDefault
      riderRides.getOrDefault --> [LEAF]
  ```
- public boolean updateProfile(Rider rider, String newDetails)

  ```mermaid
  graph TD
      updateProfile --> rideService.updateRiderProfile
      rideService.updateRiderProfile --> rider.updateProfile
      rider.updateProfile --> [LEAF]
  ```
- public void contactDriver(Ride ride, String message)

  ```mermaid
  graph TD
      contactDriver --> notificationService.sendMessageToDriver
      notificationService.sendMessageToDriver --> System.out.println
  ```
- public String getRideStatus(Ride ride)

  ```mermaid
  graph TD
      getRideStatus --> rideService.getRideStatus
      rideService.getRideStatus --> ride.getStatus
      ride.getStatus --> [LEAF]
  ```
