# Application Concept — Carpool Connect

## Application Overview
Carpooling app for people who make the same trip on a regular schedule (commutes to work or campus). Drivers share a trip they were already making, and the fare only covers costs, so it is not an on-demand taxi service. Goal: lower commuting cost, traffic and emissions.

## Core Features
- Route and schedule matching, with a driver-defined maximum detour
- Recurring rides: book a weekly commute once
- Real-time updates: live location, arrival estimates, cancellation alerts
- Payment integration: automatic cost splitting and in-app driver payout
- Ratings and reviews after each ride
- Verified profiles: identity and driver's license checks, trip sharing with a trusted contact
- Backup matching when a driver cancels
- Organization networks: limit matches to verified coworkers or classmates
- Eco-impact tracking: money and CO2 saved per ride and over time

## User Types
- **Drivers:** fill empty seats and share fuel, toll and parking costs without big detours or waiting on late passengers
- **Passengers:** want affordable, reliable rides, know who they ride with, and have a backup if a driver cancels
- **Employers and universities:** reduce parking demand and report emissions saved by their commuters
- **Admins:** verify identities, handle disputes and oversee the platform

## Constraints
- **Scalability:** support 100K concurrent users, with peaks at commute hours (morning and evening); real-time location updates must stay low latency
- **Compliance:** GDPR for personal and location data; PCI-DSS handled through a third-party payment provider; driver and rider identity verification; local ride-sharing and insurance regulations
- **Platforms:** mobile-first (iOS and Android), plus a web dashboard for organizations and admins
