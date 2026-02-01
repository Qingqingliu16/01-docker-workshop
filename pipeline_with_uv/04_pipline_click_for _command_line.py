import click

@click.command()
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--target-table', default='yellow_taxi_data', help='Target table name')

def run(pg_user, pg_pass, pg_host, pg_port, pg_db, target_table):
    # Ingestion logic here
    print("user:", pg_user)
    print("password:", pg_pass)
    print("host:", pg_host)
    print("port:", pg_port)
    print("database:", pg_db)
    print("target table:", target_table)


if __name__ == "__main__":
    run()


# emample command to run the script from the command line:

# uv run python ingest_data.py \
#   --pg-user=root \
#   --pg-pass=root \
#   --pg-host=localhost \
#   --pg-port=5432 \
#   --pg-db=ny_taxi \
#   --target-table=yellow_taxi_trips