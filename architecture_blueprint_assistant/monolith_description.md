# Monolithic Architecture

- **Frontend App**: Mobile (iOS/Android) and web interface for drivers, passengers, organizations and admins.
- **Backend Monolith**: Single deployable application that hosts all modules below.
- **Authentication Module**: Manages login, sessions, and identity and driver's license verification.
- **Ride Matching Module**: Core logic for pairing drivers and passengers by route, schedule and maximum detour, including recurring rides and backup matching.
- **Payments Module**: Splits trip costs and pays drivers through a third-party payment provider.
- **Notification Service**: Sends live ride updates, arrival estimates and cancellation alerts.
- **Ratings and Reviews Module**: Handles post-ride ratings between drivers and passengers.
- **Eco-Impact Module**: Calculates money and CO2 saved per ride and over time, and produces employer reports.
- **Admin and Organization Module**: Manages organization networks, disputes and platform oversight.
- **Database**: Stores all data centrally.
