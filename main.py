def main():
    import polars as pl
    import seaborn as sns

    df = pl.read_excel("data/CharFreq-Combined.xls", read_options={"header_row": 5})

    df["percentage"].cum_sum()

    # we have a freq that updates freq + idx[freq] every iteration - y
    # x is the freq number int (1, 2, 3, etc)

    # df_sub = df.filter((df["serial"] <= 1000) & (df["percentage"] <= 50))

    # lower 50 percentile of data
    cutoff_serial = df.filter(pl.col("percentage") >= 99)["serial"].min()
    df_sub = df.filter(pl.col("serial") <= cutoff_serial)

    plot = sns.relplot(data=df_sub, x="serial", y="percentage", kind="line")

    plot.savefig("myplot6.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
