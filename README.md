# NR grid budget

Count resource elements in a rectangular allocation of physical resource blocks (PRBs) and OFDM symbols. Supply the reservation patterns yourself. The counter works for uniform allocations where every PRB uses the same pattern in a given symbol.

## Run

Requires Python 3.10 or newer and uses only the standard library.

```sh
python3 grid_budget.py --prbs 10 --symbols 14 --reserve 2:0x555 --reserve 2:0x003
```

```text
total=1680 reserved=70 available=1610
```

Each PRB has 12 subcarriers. Symbol indices start at zero within the allocation. A set bit in the 12-bit mask reserves the corresponding subcarrier, starting with bit zero. Repeat `--reserve` to add masks. In this example, the masks reserve six and two subcarriers in symbol 2, with one in common. Their union occupies seven subcarriers in each of ten PRBs.

The output counts grid positions. To model pilot or control overhead, supply the masks that apply to your allocation. Transport-block sizing and code rates are outside the scope of this tool.

## License

MIT. See [LICENSE](LICENSE).
