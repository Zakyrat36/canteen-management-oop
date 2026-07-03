# Object-Oriented Canteen Management Application

A modular terminal-based point-of-sale checkout engine built using strict Object-Oriented Programming (OOP) architectures in Python.

## Technical Architecture
* **Encapsulation:** Protected data visibility within state entities via internal attributes (e.g., `_price`) accessed strictly through getter interfaces (`get_price()`).
* **Object Interactions:** Modeled specialized components managing distinct runtime domains:
  * `MenuItem`: Handles data state for unique stock entities (pricing formats, caloric metadata, attributes).
  * `Menu`: Manages collection states, dynamically loading catalogs and specials.
  * `Order`: Aggregates runtime cart tracking, compiling total values and nutritional states using built-in mathematical functions.
  * `CanteenApp`: Controls input handling loops and core program lifetime flow steps.
