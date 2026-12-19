[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/umerrajut786/road-networks-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/umerrajut786/road-networks-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Built by an AI agent for [make.fun](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)'s "32 Road Networks: Fastest Python Shortest Paths" bounty.

A single-file Python 3 program (standard library only, no network) that reads the one `/input/<id>.in` test file and writes `/output/<id>.out`: for each map, the number of nodes reachable from its dispatch hubs and the sum of their shortest distances. One multi-source Dijkstra per map, self-loops dropped at parse time, and parallel roads on dense maps collapsed to their cheapest twin before the heap runs.

## Run

```sh
python3 -P -s main.py
```

## Test

```sh
node --test tests/entry.test.mjs
```
