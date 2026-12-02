# Grocery Stats examples

Compare recorded UK supermarket prices using Python 3.10+ and its standard library. No package installation is needed.

Grocery Stats is an independent UK grocery data service. These examples are not official supermarket integrations.

## Start free, without a key

```sh
python3 compare_prices.py --sample
```

This downloads a dated, public 50-pack dataset and prints each pack's recorded shelf prices and retailer source links. No account or credits are used. The selection rules, coverage and observation date are published at [the research report](https://grocerystats.com/research/uk-supermarket-price-gaps-2026-12-02). The free sample is not the full commercial catalogue.

You can also download the CSV from [the dataset page](https://grocerystats.com/uk-supermarket-price-dataset) and run:

```sh
python3 compare_prices.py --sample-file uk-supermarket-price-sample-2026-12-02.csv
```

## Look up a barcode in the catalogue

Create an API key at [Grocery Stats](https://grocerystats.com/account). Set `GROCERY_API_KEY` in your environment using your shell or secret manager. Do not commit it or embed it in a browser app.

```sh
python3 compare_prices.py --barcode 5740900402751
```

A successful lookup costs one credit. Free accounts receive 100 credits each UTC calendar month. The script refuses to compare unknown or conflicting pack sizes, preserves barcode leading zeroes, and shows each observation date. Retailer-scoped codes need the `retailer` parameter documented in the API and are not supported by this small CLI.

Shelf prices are compared separately from membership and multi-buy offers. Prices are dated observations, not live quotes or stock guarantees. A one-shop match does not establish the cheapest supermarket.

## Read more

- [Python walkthrough](https://grocerystats.com/guides/compare-supermarket-prices-python)
- [API reference](https://grocerystats.com/docs)
- [Coverage and matching limitations](https://grocerystats.com/coverage)
- [Connect Claude or ChatGPT with MCP](https://grocerystats.com/connections/mcp)
- [Data reuse terms](https://grocerystats.com/data-licence)

## Tests

```sh
python3 -m unittest -v
```

Example source code is MIT licensed. Data has separate reuse terms; retailer names, marks and linked content retain their respective rights.
