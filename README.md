# Airport VDM State Machine

A Python implementation of the **Airport2 State Machine** based on VDM concepts for the **SE3104 - Formal Methods in Software Engineering** assignment.

## Overview

This project models an airport aircraft tracking system using Python while preserving the main state variables, invariants, preconditions, and postconditions defined in the VDM specification.

The system keeps track of:

* Aircraft that have permission to use the airport
* Aircraft currently circling and waiting to land
* Aircraft that have already landed

## State Variables

* `permission` — set of aircraft that have landing permission
* `landed` — set of aircraft that have landed
* `circling` — ordered queue of aircraft waiting to land

## Main Operations

* Give permission to an aircraft
* Add an aircraft to the circling queue
* Record the landing of the next aircraft
* Record an aircraft taking off
* Display the number of aircraft waiting
* Display the current airport state

## Invariants

The implementation checks that:

1. Every landed aircraft has permission.
2. Every circling aircraft has permission.
3. No aircraft can be both circling and landed.
4. The circling queue contains no duplicate aircraft.

## Running the Program

Make sure Python 3 is installed.

Run:

```bash
python3 airport_vdm.py
```

The program will display a menu where you can interact with the airport state machine.

## Technologies

* Python 3
* VDM / Formal Methods concepts

## Course

**SE3104 - Formal Methods in Software Engineering**
**Assignment 06 - VDM to Python Implementation**
