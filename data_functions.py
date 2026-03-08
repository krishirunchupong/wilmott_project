# data_functions.py
# Author: Krittin Hirunchupong
# Purpose: This file contains the function to parse and clean raw data files. The second function is to download any stock data for any Ticker

#import libraries
import numpy as np
import pandas as pd

def clean_raw_data(filename):
    df_raw = pd.read_csv(filename)

    #these columns are not needed from the raw data files
    cols_to_delete = [
        "symbol",
        "symbol_flag",
        "last_date",
        "cfadj",
        "am_settlement",
        "contract_size",
        "ss_flag",
        "forward_price",
        "expiry_indicator",
        "root",
        "suffix",
        "cusip",
        "sic",
        "index_flag",
        "exchange_d",
        "class",
        "issue_type",
        "industry_group",
        "issuer",
        "div_convention",
        "exercise_style",
        "am_set_flag"
    ]

    #delete columns
    cols_to_delete = [c for c in cols_to_delete if c in df_raw.columns]
    df = df_raw.drop(columns=cols_to_delete).copy()

    #turn date into datetime format
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["exdate"] = pd.to_datetime(df["exdate"], errors="coerce")

    #turn bad strings into NAN
    numeric_cols = [
        "strike_price", "best_bid", "best_offer", "impl_volatility", "delta",
        "volume", "open_interest", "gamma", "vega", "theta"
    ]
    for c in numeric_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    #delete rows that are missing key data
    key_fields = ["date", "exdate", "cp_flag", "strike_price", "best_bid", "best_offer", "impl_volatility", "delta"]
    key_fields = [c for c in key_fields if c in df.columns]
    df = df.dropna(subset=key_fields)

    #adjust strike price as WRDS multiply option price by 1000
    df["K"] = df["strike_price"] / 1000.0

    #find the mid point so we can ignore bid ask spread
    df["option_mid"] = (df["best_bid"] + df["best_offer"]) / 2.0

    #calculate the bid-ask spread
    df["bid_ask_spread"] = df["best_offer"] - df["best_bid"]

    #calculate tau which is days to expiry
    df["days_to_exp"] = (df["exdate"] - df["date"]).dt.days
    df["tau"] = df["days_to_exp"] / 365.0

    #keep only data for Call options
    df = df[df["cp_flag"].astype(str).str.upper() == "C"].copy()

    #remove errors that are not possible
    df = df[df["best_bid"] >= 0].copy()
    df = df[df["best_offer"] >= 0].copy()
    df = df[df["best_offer"] >= df["best_bid"]].copy()

    #remove negative maturities (if any)
    df = df[df["days_to_exp"] > 0].copy()

    #remove negative IV
    df = df[df["impl_volatility"] > 0].copy()

    #check that DELTA is always between 0 and 1
    df = df[(df["delta"] >= -0.01) & (df["delta"] <= 1.01)].copy()

    #check that mid point should never be negative
    df = df[df["option_mid"] >= 0].copy()


    #sort by date of expiry and strike
    df = df.sort_values(["date", "exdate", "K"]).reset_index(drop=True)

    #final columns
    final_cols = [
        "optionid",
        "secid", "ticker", "date", "exdate", "days_to_exp", "tau",
        "cp_flag", "K",
        "best_bid", "best_offer", "option_mid", "bid_ask_spread",
        "impl_volatility", "delta",
        "gamma", "vega", "theta",
        "volume", "open_interest"
    ]
    final_cols = [c for c in final_cols if c in df.columns]
    df_clean = df[final_cols].copy()

    return df_clean


def download_stock_prices(ticker, start_date=None, end_date=None):
    # Stooq CSV URL
    url = f"https://stooq.com/q/d/l/?s={ticker}&i=d"

    # download dataset
    df = pd.read_csv(url)

    # convert date column
    df["Date"] = pd.to_datetime(df["Date"])

    # rename columns
    df = df.rename(columns={
        "Date": "date",
        "Close": "S"
    })

    # keep only necessary columns
    df = df[["date", "S"]]

    # filter date range if provided
    if start_date is not None:
        df = df[df["date"] >= pd.to_datetime(start_date)]

    if end_date is not None:
        df = df[df["date"] <= pd.to_datetime(end_date)]

    # sort by date
    df = df.sort_values("date").reset_index(drop=True)

    return df