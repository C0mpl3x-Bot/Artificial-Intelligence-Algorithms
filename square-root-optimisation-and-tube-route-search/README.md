# Square Root Optimisation and Tube Route Search

- [Assignment brief](square-root-optimisation-and-tube-route-search-brief.pdf)
- [Python implementation](code/)
- [Written coursework answers](square-root-optimisation-and-tube-route-search-report.pdf)

## Overview

This coursework contains two independent exercises.

- **Square-root estimation.** In `sqrt_agent.py`, I derived and implemented iterative updates to approximate the square root of a positive number.
- **Tube route search.** In `search.py`, I implemented graph search algorithms to find a route between two London Underground stations.

The brief sets the two problems. The written answers show the square-root derivations and compare the routes, travel costs and nodes visited by the search algorithms.

## Square Root Agent

In [sqrt_agent.py](code/sqrt_agent.py), I implemented two agents which iteratively update an initial estimate using an absolute error or squared error cost function. I then tested the agents using different input values and compared how the two functions converged towards the square root.

## London Underground Route Finder

Within [search.py](code/search.py), the station and connection data is processed into graph structures. The following search algorithms were implemented and compared:

- Breadth-first search (BFS).
- Depth-first search (DFS).
- Uniform-cost search (UCS).
- Uniform-cost search with an additional cost for changing lines.
- Heuristic search ordered by the distance between station zones, called Heuristic BFS in the assignment.

For each route I compared the total travel cost, the route returned and the number of nodes visited. In the four route examples, standard UCS found or tied for the lowest reported travel cost. The modified UCS adds 10 when the next line differs from the stored line. This also charges the first boarding because the initial line is unset. It marks stations as visited by name, so it can miss a cheaper route that reaches the same station on a different line.

## Running the Code

Start from this project folder and use the commands for the exercise you want to run.

### Square-root estimation

The script uses Python’s standard library.

~~~bash
cd code
python sqrt_agent.py
~~~

### Tube route search

Install the [module requirements](../requirements.txt). The route finder reads the supplied `tubedata.csv` beside `search.py`.

~~~bash
cd code
python search.py
~~~

## Folder structure

~~~text
square-root-optimisation-and-tube-route-search/
├── README.md
├── square-root-optimisation-and-tube-route-search-brief.pdf
├── square-root-optimisation-and-tube-route-search-report.pdf
└── code/
    ├── .gitignore
    ├── search.py
    ├── sqrt_agent.py
    └── tubedata.csv
~~~
