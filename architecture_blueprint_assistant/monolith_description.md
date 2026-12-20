# Monolithic Architecture

In this design, EcoRide is built as a single deployable application. All business logic lives in one backend, and all modules share one central database.

## Components

- **Rider Mobile App**: iOS and Android app where riders request rides, see their carbon savings, and pay.
- **Driver Mobile App**: iOS and Android app where drivers accept rides and view earnings and ratings.
- **Corporate and Admin Web Dashboard**: Web interface for corporate clients (group commutes, sustainability reports) and administrators (user management, verification, monitoring).
- **API Gateway / Load Balancer**: Single entry point that routes requests and spreads traffic across copies of the monolith, which helps handle peak load.
- **EcoRide Backend Monolith**: The one application that contains all the modules below.
- **Authentication and Verification Module**: Manages login, sessions, authorization, and driver identity verification.
- **Ride Matching Module**: Core logic that pairs riders with drivers using location, destination, route efficiency, and EV preference.
- **Carbon Footprint Module**: Calculates estimated emissions and savings for each ride.
- **Payments Module**: Handles pricing, transactions, and incentives through an external payment gateway.
- **Ratings and Rewards Module**: Stores passenger feedback and awards environmental rewards for shared and low-emission rides.
- **Group Commute Module**: Schedules shared and recurring commutes for users and organizations.
- **Notification Module**: Sends push, email, and SMS messages such as ride status and receipts.
- **Central Database**: Stores all data in one place: users, rides, payments, ratings, and emissions.

## External Services

- **Payment Gateway**: Processes card payments (supports PCI DSS compliance).
- **Mapping Provider**: Supplies maps, routes, and distances.
- **EV Charging Network API**: Provides charging station information.

## Strengths

- Simple to build, test, and deploy at first, since there is only one application.
- Modules call each other directly, so there is no network overhead between them.
- One database makes data consistent and easy to query.

## Weaknesses

- The whole application must scale together, even if only ride matching is under heavy load.
- A bug or crash in one module can bring down the entire system.
- As the code grows, changes become riskier and deployments slower.
- Meeting the 99.9% availability and 50,000 concurrent user targets is harder with a single deployable unit.
