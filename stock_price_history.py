import finpy_tse as fpy
import pandas as pd

# لیست نمادها؛ هر تعداد سهم که خواستید اینجا اضافه کنید
stocks = ["سامان", "وپارس", "وبملت"]

start_date = "1404-08-05"
end_date = "1405-09-27"

all_data = []

for stock in stocks:
    df = fpy.Get_Price_History(
        stock=stock,
        start_date=start_date,
        end_date=end_date,
        ignore_date=False,
        adjust_price=False,
        show_weekday=False,
        double_date=False,
    )

    if df is not None and not df.empty:
        # J-Date در finpy_tse ایندکس است؛ آن را به ستون تبدیل می‌کنیم
        df = df.reset_index()
        all_data.append(df)
        print(f"Data for '{stock}' retrieved successfully ({len(df)} rows)")
    else:
        print(f"No data was retrieved for '{stock}'. Please check the stock symbol and date range.")

if all_data:
    result = pd.concat(all_data, ignore_index=True)
    file_name = "selected_price_history.csv"
    result.to_csv(file_name, index=False, encoding="utf-8-sig")
    print(f"\nData for {len(all_data)} stocks saved successfully to {file_name}")
    print(result.head())
else:
    print("No data was retrieved for any stock.")
