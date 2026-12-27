---
title: "LogiTrack Fleet IoT"
client: "Swift Haulage"
service: software-web-development
year: 2024
order: 10
accent: "#6D4BC3"
art: route
summary: "A live fleet tracking dashboard that shows the location, routes and fuel use of 50 trucks for a haulage company operating between Nairobi, Mombasa and western Kenya."
specs:
  Fleet size: "50 trucks"
  Data connection: "MQTT and WebSockets"
  Frontend: "React"
  Database: "TimescaleDB"
  Tracking units: "Teltonika GPS with fuel sensors"
outcomes:
  - figure: "20%"
    text: "Reported fuel losses fell by 20% in the first month after the alerts and weekly reports were introduced."
---

## Challenge

Swift Haulage runs a fleet of 50 trucks carrying goods on long-distance routes. Dispatchers relied on phone calls to drivers to know where vehicles were, and fuel records were kept on paper at each refuelling stop. The operations manager suspected fuel losses on some routes but had no reliable data to compare fuel purchased with distance travelled. Off-the-shelf tracking services charged a monthly fee for every vehicle and did not produce the route and fuel reports the company wanted.

## Solution

We fitted the trucks with GPS tracking units that also read fuel levels, and connected them to a server that receives position and fuel data over MQTT. A dashboard built with React shows every vehicle on a live map, with its current trip, speed and fuel level. Django Channels sends updates to the dashboard in real time, and historical readings are stored in TimescaleDB so that past trips can be reviewed. The system raises an alert when fuel drops sharply while a vehicle is stationary, and it produces weekly reports comparing fuel use with distance for each truck and driver.

## Result

Reported fuel losses fell by 20% in the first month after the alerts and weekly reports were introduced. Dispatchers can see the position of every truck without calling drivers, and customers asking about a delivery can be given an estimated arrival time based on the vehicle location.
