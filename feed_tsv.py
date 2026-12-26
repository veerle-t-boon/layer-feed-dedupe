import sqlite3, sys
conn = sqlite3.connect(sys.argv[1])
cur = conn.execute("SELECT DISTINCT guid, layer_hash, title FROM feed_layers ORDER BY guid")
for guid, lhash, title in cur:
    sys.stdout.write(f"{guid}\t{lhash}\t{title}\n")
    sys.stdout.flush()
conn.close()