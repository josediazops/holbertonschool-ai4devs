# Microservices Architecture

In this design, EcoRide is split into small independent services. Each service owns one business capability, has its own database, and can be built, deployed, and scaled on its own. Clients reach the services through one API Gateway. Services talk to each other through direct calls (when an answer is needed right away) and through a message broker (for events).

## Entry Point

- **API Gateway**: Single entry point for the rider app, driver app, and web dashboard. Routes requests, checks tokens, applies rate limits, and balances load.

## Services (9 independent services)

- **Auth and Verification Service**: Manages sign-up, login, sessions, authorization, and driver identity verification. Database: users and credentials.
- **Ride Matching Service**: Core logic that pairs riders with drivers by location, destination, route efficiency, and EV preference. Calls the Mapping Provider and the Driver and Vehicle Service. Publishes ride events. Database: ride requests and trips.
- **Carbon Footprint Service**: Calculates estimated emissions and savings for each completed ride. Listens for ride-completed events. Database: emission records and reference data.
- **Payment Service**: Handles pricing, transactions, and incentives through an external payment gateway. Keeps card data with the gateway to support PCI DSS. Database: payments and receipts.
- **Ratings and Rewards Service**: Stores passenger feedback and awards environmental rewards for shared and low-emission rides. Listens for ride and carbon events. Database: ratings and reward balances.
- **Group Commute Service**: Schedules shared and recurring commutes for users and organizations. Publishes events when scheduled rides are created. Database: groups and schedules.
- **Driver and Vehicle Service**: Stores driver profiles, vehicle details, emissions data, and EV status. Gets charging station information from the EV Charging Network API. Database: drivers and vehicles.
- **Analytics and Reporting Service**: Builds sustainability reports for corporate clients and monitoring data for administrators. Consumes events from the broker. Database: aggregated metrics.
- **Notification Service**: Sends push, email, and SMS messages such as ride status and receipts. Triggered by broker events. It stores no business data.

## Interactions

- **Direct calls (synchronous)**: Ride Matching calls Driver and Vehicle to find eligible drivers, and the Payment Service calls the external Payment Gateway.
- **Events (asynchronous)**: When a ride is completed, the broker notifies the Carbon Footprint, Ratings and Rewards, Analytics, and Notification services. The ride flow does not wait for them.
- **Database per service**: No service reads another service's database. Data is shared only through APIs and events.

## External Services

- **Payment Gateway**: Processes card payments.
- **Mapping Provider**: Supplies maps, routes, and distances.
- **EV Charging Network API**: Provides charging station information.
- **Push, Email and SMS Providers**: Deliver notifications.

## Strengths

- Each service scales on its own, so Ride Matching can grow for peak demand without scaling everything. This supports the 50,000 concurrent user target.
- A failure in one service, such as Notifications, does not take down the whole system, which helps the 99.9% availability goal.
- Teams can deploy and update services independently, and each can use the best technology for its job.

## Weaknesses

- More complexity: many services, a gateway, and a broker to run and monitor.
- Network calls add latency, which matters for the 2-second matching target.
- Data is spread across databases, so keeping it consistent (for example, a payment and its ride) needs extra design work.
- Testing and debugging across services is harder than in a monolith.
