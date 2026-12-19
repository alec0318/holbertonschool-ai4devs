# Microservices Architecture

- **API Gateway**: Single entry point for the mobile and web apps; routes requests to services.
- **Auth Service**: Manages login, sessions, and identity and driver's license verification.
- **Ride Matching Service**: Handles ride creation, route and schedule matching, recurring rides, booking and backup matching. Calls Auth to verify users, Payment to charge confirmed rides, and Notification on cancellations.
- **Payment Service**: Splits trip costs, charges passengers and pays drivers through a third-party provider.
- **Notification Service**: Sends push, email and SMS messages (ride updates, cancellation alerts, receipts) when other services publish events.
- **Tracking Service**: Receives live driver locations and computes arrival estimates; emits delay events to Notification.
- **Ratings Service**: Stores post-ride ratings and reviews and feeds scores back to Ride Matching.
- **Analytics Service**: Collects ride, payment and trip events to compute eco-impact (money and CO2 saved) and employer reports.
- **Database per Service**: Each service owns its own data store (Auth DB, Ride DB, Payment DB, Location Store, Ratings DB, Analytics DB); no service reads another's data directly.
