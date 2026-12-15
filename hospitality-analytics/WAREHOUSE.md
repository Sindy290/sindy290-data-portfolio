# Analytical warehouse

Run `python pipeline.py` then `python warehouse.py` in this directory. Query `SELECT * FROM reporting_summary;` in warehouse.db.

Fact: fact_room_nights, 21900 expected rows. Dimensions: dim_date, dim_room, dim_guest, dim_channel. The loader stages source facts and refreshes the warehouse transactionally, preserving audit history. It is a full refresh, not CDC or incremental loading. All data is synthetic. Grain is available room-night; unbooked rooms have null guest and channel.
