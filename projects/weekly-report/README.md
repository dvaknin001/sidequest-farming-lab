# Build a Friday sales update

[Try the sliders in the Lab](https://lab.sidequestfarming.com/#demo) · [Sample CSV](https://raw.githubusercontent.com/dvaknin001/sidequest-farming-lab/main/projects/weekly-report/sample.csv) · [Python code](https://raw.githubusercontent.com/dvaknin001/sidequest-farming-lab/main/projects/weekly-report/report.py)

## Try it in chat

> Turn these two weeks into a short Friday update. Last week we took 75 orders worth $10,000. This week we took 80 orders worth $12,400. Show the change in sales, the change in orders and the average value per order for both weeks. Show your math, then give me a two-sentence draft. If a comparison would divide by zero, say it’s unavailable. Don’t send anything.

## Check the numbers

| Metric | Last week | This week |
| --- | ---: | ---: |
| Sales | $10,000 | $12,400 |
| Orders | 75 | 80 |
| Average per order | $133.33 | $155.00 |

Sales rose by $2,400. Divide that by last week’s $10,000 to get **24%**. There were **5 more orders**. Dividing $12,400 by 80 gives **$155 per order**.

Change this week’s order count to 70 and keep the sales total. Now there are five fewer orders, even though sales went up. The new average is $177.14.

## Run the same check locally

With Python 3.9 or later, open this folder and run the following command. The program reads the CSV and prints the update. It makes no network requests.

```sh
python report.py sample.csv
```

Use `python3` if that is your Python command. To try your own totals, copy the CSV to `local.csv` on your machine and use `python report.py local.csv`. Keep the two rows in order. Use nonnegative dollar amounts without commas or currency symbols, and whole numbers for orders. Use the same definition of sales for both weeks.

[Run the checks](test_report.py) with `python -m unittest -v` from this folder.
